"""One controlled panel through the serial per-pixel engine.
Use a disposable output directory. No GPU or Drive needed."""
from host import DetailHost
from check_device import *


def run_local(directory, pairs):
    out=Path(directory)
    out.mkdir(parents=True,exist_ok=True)
    device=DetailHost()
    for size,k in pairs:
        h,w={"hd":(1080,1920),"uhd":(2160,3840)}[size]
        d=detail_cases("First look",w)[k]
        stem=out/f'{size}-{k:02}'
        start=time.monotonic()
        run=DetailRun(device,h,w)
        rows=run.run(d)
        # Keep every row count, the neighbourhood of a central strip,
        # and a sparse, whole-frame set of response masks for display.
        y=slice(h//2-72,h//2+72)
        x=slice(w//2-160,w//2+160)
        sample=(slice(None),y,x)
        data=dict(rows=rows, flags=run.flags[sample], patterns=run.pattern[sample],
                  hist=run.hist[sample], weights=run.weights[(slice(4),slice(None),y,x)],
                  probes=run.probes[(slice(4),y,x)], last=run.old[(slice(4),y,x)],
                  scene=run.image[0,y,x], shape=np.array([h,w]), desc=np.array(json.dumps(d)),
                  thumb=run.flags[0,::w//480,::w//480])
        np.savez_compressed(stem,**data)
        print(size,k,d['kind'],d['ticks'],rows[0,:7].sum(1).tolist(),
              rows[0,1,:h//2-d['s']].sum(),round(time.monotonic()-start,2),flush=True)
        del run,data


if __name__=='__main__':
    run_local(sys.argv[1],[(item.split('-')[0],int(item.split('-')[1])) for item in sys.argv[2:]])
