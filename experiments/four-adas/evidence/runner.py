"""Run the survey. An interrupted batch never advances the durable position."""
from gpu import *  # standalone
from time import perf_counter


def duration_limit(hours, interval):
    need(type(hours) in (int,float) and math.isfinite(hours) and 0 <= hours <= 100000,
         "Use nonnegative session hours. Zero runs until interruption.")
    need(type(interval) in (int,float) and math.isfinite(interval) and 10 <= interval <= 3600,
         "Choose a checkpoint target between 10 and 3600 seconds")


def step_count(row):
    # Logical site-state updates in the six founders and sixteen lines of 64 generations.
    # Includes the separate, smaller equivalent controls. No profiler estimate.
    return 64*(6+16*64)*sum((GROUPS[int(i)][0]+
                         ((1<<GROUPS[int(i)][1]) if duplicate(GROUPS[int(i)]) else 0))*v[0]
                            for i,v in row.items())


def collect_run(writer, device, hours, interval, *, end=LIMIT, clock=perf_counter, print_fn=print):
    duration_limit(hours, interval)
    device.seed = writer.spec["seed"]
    initial_count = writer.state["hi"]
    need(initial_count <= end <= LIMIT, "End precedes recovery point")
    start = clock()
    deadline = start + hours*3600 if hours else float("inf")
    position = initial_count
    next_save = start+min(interval,10)
    kernel_seconds = 0.0
    prior_write = 0.0
    batch = Interval(position)
    active = False
    def stats(status):
        elapsed = max(1.e-6,clock()-start)
        qty = batch.hi - initial_count
        return dict(mode=status, device=device.info, session_start=initial_count,
                    hours=hours, checkpoint_target_s=interval,
                    elapsed_before_current_write_s=round(elapsed,3),
                    previous_write_s=round(prior_write,3), cases_this_session=qty,
                    cases_per_s=round(qty/elapsed,3),
                    timed_kernel_s=round(kernel_seconds,4),
                    kernel_elapsed_fraction=round(kernel_seconds/elapsed,4),
                    interval_site_updates=step_count(batch.rows))

    def save(status):
        nonlocal batch, prior_write, next_save, active
        active = True
        t = clock()
        if batch.lo < batch.hi:
            state = writer.commit(batch,stats(status))
        else:
            state = writer.publish(stats(status))
        prior_write = clock()-t
        a = state["cumulative"]
        both = a["both_split_g64"]
        print_fn(f"{state['utc']}  saved #{state['checkpoint']:,}   {state['end']:,} comparisons   "
                 f"{both:,} original lines split at 64 with both changes   "
                 f"{state['status']['cases_per_s']:,.1f} cases/s   save {prior_write:.2f}s   "
                 f"kernel time {100*state['status']['kernel_elapsed_fraction']:.1f}%   {status}",
                 flush=True)
        batch = Interval(batch.hi)
        next_save = max(t+interval, clock()+.1)
        active = False

    def consume(job):
        nonlocal kernel_seconds
        offset, collect = job
        data, control, elapsed = collect()
        batch.add(offset,data,control)
        kernel_seconds += elapsed

    pending = None
    try:
        writer.publish(stats("running"))
        slot = 0
        while position < end and clock() < deadline:
            # Queue the next device work while the CPU checks the preceding buffer.
            qty,finish = device.submit(position,slot,end-position)
            need(0 < qty <= end-position, "Failed to advance")
            if pending is not None:
                consume(pending)
            pending = (position,finish)
            slot ^= 1
            position += qty
            if (writer.state["seq"]==0 or clock()>=next_save) and position<end:
                consume(pending)
                pending = None
                save("running")
        if pending is not None:
            consume(pending)
        device.sync()
        save("complete" if position==end else "session limit")
    except KeyboardInterrupt:
        # A ready archive block has priority over a stale view. Rerun to inspect it.
        if active:
            print_fn("Interrupted while saving. Rerun the same cell to recover.",flush=True)
            return
        device.sync()
        if batch.hi > batch.lo:
            # A signal may have interrupted a statistics merge. Check it before committing.
            check_rows(batch.rows,batch.lo,batch.hi)
            check_samples(batch.samples,batch.lo,batch.hi)
        save("stopped")
        print_fn("Stopped. Work beyond that verified boundary will be repeated.",flush=True)


def run_colab(source, fixtures, code_id, seed, label, hours, interval, full_recovery):
    duration_limit(hours, interval)
    need(type(label) is str and re.fullmatch(r"[A-Za-z0-9_-]{1,40}", label),
         "Use letters, digits, underscores or hyphens in the run label.")
    spec = signature(code_id, seed)
    print("Runs until interrupted or disconnected." if not hours else f"Session target {hours:g} hours.",
          "The survey uses your selected Colab GPU. Run only one writer per folder.",flush=True)
    cp = load_cupy()
    device = Device(cp, source)
    from google.colab import drive
    drive.mount("/content/drive")
    folder = Path("/content/drive/MyDrive/Fable-Emergence") / f"{label}-{seed}-{code_id[:10]}"
    writer = Writer(folder, spec, full=full_recovery)
    print(f"Share the run folder read-only or send {folder}/Ada-live.json",flush=True)
    print("Verified through",writer.state['hi'],"comparisons in",writer.state['seq'],
          "checkpoints. Next group and key",locate(writer.state['hi'])[:2],flush=True)
    print("Drive and device calls can extend the target interval.",flush=True)
    writer.publish(dict(mode="checking", device=device.info))
    try:
        device.preflight(fixtures,seed)
        device.tune(seed)
    except Exception:
        writer.publish(dict(mode="preflight failed", device=device.info))
        raise
    collect_run(writer,device,hours,interval)
