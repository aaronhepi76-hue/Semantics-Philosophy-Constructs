from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
import itertools
from typing import Any, Literal
PortSymbol = Literal[0, 1, "?", "!"]


@dataclass(frozen=True)
class E1PairRecord:
    sensor_id: str
    tick: int
    port_bits: tuple[PortSymbol, PortSymbol]
    same_diff: Literal["same", "diff", "?", "!"]
    net_change: Literal["steady", "changed", "init", "?", "!"]
    contact_status: Literal[
        "ok", "partial_loss", "wall_gap", "depleted", "no_contact", "ooc_anomaly"
    ]


@dataclass(frozen=True)
class E1SlowRecord:
    channel_id: str
    reads: tuple[int, ...]


@dataclass(frozen=True)
class E2GluedOutput:
    """Strictly pre-explanatory solution presheaf output (ZERO occluded_cells)."""
    tick: int
    regime: Literal[
        "UNIQUE",
        "PHASE_SHIFT_RECOVERED",
        "AMBIGUOUS",
        "NO_CONTACT",
        "GLUING_OBSTRUCTION",
        "OUT_OF_CLASS",
    ]
    sections: tuple[tuple[int, ...], ...]
    frame_activity: Literal["init", "steady", "changed", "unknown", "anomaly"]
    recovered_phases: tuple[int, ...] = ()
    origin_sections: tuple[str, ...] = ()
    distal_sections: tuple[tuple[int, int], ...] = ()


def _assert_e1_records(records: list[E1PairRecord]) -> None:
    if not isinstance(records, list) or not all(isinstance(r, E1PairRecord) for r in records):
        raise TypeError("UnifiedE2Presheaf accepts ONLY list[E1PairRecord] (strict stage isolation).")


def _assert_e1_slow(slow: E1SlowRecord | None) -> None:
    if slow is not None and not isinstance(slow, E1SlowRecord):
        raise TypeError("UnifiedE2Presheaf slow channel accepts ONLY E1SlowRecord.")


class UnifiedE2Presheaf:
    """Unified pre-explanatory solution presheaf (O) gluer (R2 -> R3).

    Recovers scrambled sensor overlap topology and per-sensor wire orientation
    from unlabeled warmup E1PairRecord frames (no footprints subsidy at S2).
    """

    def __init__(
        self,
        n_cells: int | None = None,
        footprints: list[tuple[int, int]] | None = None,
    ) -> None:
        self.n_cells: int | None = n_cells
        self.footprints: list[tuple[int, int]] | None = list(footprints) if footprints is not None else None
        self.presheaf_steps = 0

    def warmup_discover_topology(
        self,
        warmup_e1_frames: list[list[E1PairRecord]],
    ) -> list[tuple[int, int]]:
        """Recover scrambled overlap graph & port orientation strictly from E1PairRecords."""
        if not warmup_e1_frames:
            raise ValueError("Empty warmup frames.")
        for frame in warmup_e1_frames:
            _assert_e1_records(frame)

        k = len(warmup_e1_frames[0])
        if k == 1:
            self.n_cells = 2
            self.footprints = [(0, 1)]
            return list(self.footprints)

        n_cells = k + 1
        # Collect binary traces per port (sensor_idx, port_idx)
        traces: dict[tuple[int, int], list[PortSymbol]] = {
            (i, p): [frame[i].port_bits[p] for frame in warmup_e1_frames]
            for i in range(k)
            for p in (0, 1)
        }

        # Identify matched pairs across distinct sensors with 0 disagreements
        # and at least one 0 and one 1 (or unique always-0 pair for a permanently occluded cell)
        matched_adj: dict[tuple[int, int], list[tuple[int, int]]] = {
            (i, p): [] for i in range(k) for p in (0, 1)
        }
        always_zero: list[tuple[int, int]] = []
        for node, tr in traces.items():
            valid = [v for v in tr if v in (0, 1)]
            if valid and all(v == 0 for v in valid):
                always_zero.append(node)

        nodes = sorted(traces.keys())
        for idx_a, na in enumerate(nodes):
            ta = traces[na]
            for nb in nodes[idx_a + 1:]:
                if na[0] == nb[0]:
                    continue
                tb = traces[nb]
                shared = [(a, b) for a, b in zip(ta, tb) if a in (0, 1) and b in (0, 1)]
                if len(shared) < 2:
                    continue
                if all(a == b for a, b in shared):
                    vals = {a for a, _ in shared}
                    if vals == {0, 1}:
                        matched_adj[na].append(nb)
                        matched_adj[nb].append(na)

        # If exactly two ports from distinct sensors were always 0 (permanently occluded cell), pair them
        if len(always_zero) == 2 and always_zero[0][0] != always_zero[1][0]:
            a, b = always_zero
            matched_adj[a].append(b)
            matched_adj[b].append(a)

        # Find the two unmatched boundary ports (degree 0 in matched_adj)
        endpoints = [node for node in nodes if len(matched_adj[node]) == 0]
        if len(endpoints) != 2:
            # Fallback: try to resolve rare accidental equality by preferring unique degree-1 matches
            raise ValueError(f"Topology warmup ambiguous: found {len(endpoints)} boundary ports, expected 2.")

        # Orient endpoint 0 vs endpoint 1 by earliest activation tick during warmup
        def first_one_tick(node: tuple[int, int]) -> int:
            for t, v in enumerate(traces[node]):
                if v == 1:
                    return t
            return len(warmup_e1_frames) + 1

        e_left, e_right = endpoints[0], endpoints[1]
        if first_one_tick(e_right) < first_one_tick(e_left):
            e_left, e_right = e_right, e_left

        # Walk the chain from e_left across sensors to e_right
        port_to_cell: dict[tuple[int, int], int] = {}
        cur_port = e_left
        cur_cell = 0
        visited_sensors: set[int] = set()

        while True:
            s_idx, p_idx = cur_port
            if s_idx in visited_sensors:
                raise ValueError("Cycle encountered during topology chain recovery.")
            visited_sensors.add(s_idx)
            port_to_cell[(s_idx, p_idx)] = cur_cell
            other_port = (s_idx, 1 - p_idx)
            cur_cell += 1
            port_to_cell[other_port] = cur_cell

            neighbors = [nb for nb in matched_adj[other_port] if nb[0] not in visited_sensors]
            if not neighbors:
                break
            cur_port = neighbors[0]

        if len(visited_sensors) != k or cur_cell != n_cells - 1:
            raise ValueError(
                f"Incomplete chain recovery: visited {len(visited_sensors)}/{k} sensors, reached cell {cur_cell}."
            )

        self.n_cells = n_cells
        self.footprints = [(port_to_cell[(i, 0)], port_to_cell[(i, 1)]) for i in range(k)]
        return list(self.footprints)

    def glue_step(
        self,
        records: list[E1PairRecord],
        tick: int,
        explicit_footprints: list[tuple[int, int]] | None = None,
        explicit_n_cells: int | None = None,
    ) -> E2GluedOutput:
        """Compute spatial/relational Sol_D strictly from E1PairRecord outputs.

        Consumes contact_status, port_bits, same_diff, and net_change.
        """
        _assert_e1_records(records)
        self.presheaf_steps += 1

        fps = explicit_footprints if explicit_footprints is not None else self.footprints
        n_cells = explicit_n_cells if explicit_n_cells is not None else self.n_cells
        if fps is None or n_cells is None:
            raise ValueError("UnifiedE2Presheaf has no recovered topology (run warmup_discover_topology first).")
        if len(records) != len(fps):
            raise ValueError("Record count must match footprint count.")

        # Aggregate E1 net_change into frame_activity (actually consumes net_change!)
        changes = [r.net_change for r in records]
        if any(c == "!" for c in changes):
            frame_activity: Literal["init", "steady", "changed", "unknown", "anomaly"] = "anomaly"
        elif any(c == "changed" for c in changes):
            frame_activity = "changed"
        elif any(c == "?" for c in changes):
            frame_activity = "unknown"
        elif all(c == "init" for c in changes):
            frame_activity = "init"
        else:
            frame_activity = "steady"

        # Consume contact_status: any upstream OOC anomaly -> OUT_OF_CLASS
        if any(r.contact_status == "ooc_anomaly" or "!" in r.port_bits for r in records):
            return E2GluedOutput(
                tick=tick,
                regime="OUT_OF_CLASS",
                sections=(),
                frame_activity="anomaly",
            )

        # Full blackout check (zero usable port or relational information)
        if all(r.port_bits == ("?", "?") and r.same_diff == "?" for r in records):
            all_secs = tuple(itertools.product((0, 1), repeat=n_cells))
            return E2GluedOutput(
                tick=tick,
                regime="NO_CONTACT",
                sections=all_secs,
                frame_activity=frame_activity,
            )

        # Exact presheaf intersection Sol_D over unary port_bits AND binary same_diff constraints
        cell_vals: dict[int, set[int]] = {i: {0, 1} for i in range(n_cells)}
        rel_edges: list[tuple[int, int, str]] = []
        for rec, (u, v) in zip(records, fps):
            b0, b1 = rec.port_bits
            if b0 in (0, 1):
                cell_vals[u] &= {int(b0)}
            if b1 in (0, 1):
                cell_vals[v] &= {int(b1)}
            if rec.same_diff in ("same", "diff"):
                rel_edges.append((u, v, rec.same_diff))

        if any(len(cell_vals[i]) == 0 for i in range(n_cells)):
            return E2GluedOutput(
                tick=tick,
                regime="GLUING_OBSTRUCTION",
                sections=(),
                frame_activity=frame_activity,
            )

        # Enumerate sections respecting both unary domains and binary same/diff edges
        # (Use backtracking so n_cells up to 16 with localized ambiguities stays instant)
        adj_rel: dict[int, list[tuple[int, str]]] = {i: [] for i in range(n_cells)}
        for u, v, kind in rel_edges:
            adj_rel[u].append((v, kind))
            adj_rel[v].append((u, kind))

        ordered_domains = [tuple(sorted(cell_vals[i])) for i in range(n_cells)]
        assign = [-1] * n_cells
        found: list[tuple[int, ...]] = []

        def backtrack(pos: int) -> None:
            if pos == n_cells:
                found.append(tuple(assign))
                return
            for val in ordered_domains[pos]:
                ok = True
                for nb, kind in adj_rel[pos]:
                    if nb < pos:
                        if kind == "same" and assign[nb] != val:
                            ok = False
                            break
                        if kind == "diff" and assign[nb] == val:
                            ok = False
                            break
                if ok:
                    assign[pos] = val
                    backtrack(pos + 1)
            assign[pos] = -1

        backtrack(0)

        if not found:
            return E2GluedOutput(
                tick=tick,
                regime="GLUING_OBSTRUCTION",
                sections=(),
                frame_activity=frame_activity,
            )

        regime: Literal[
            "UNIQUE",
            "PHASE_SHIFT_RECOVERED",
            "AMBIGUOUS",
            "NO_CONTACT",
            "GLUING_OBSTRUCTION",
            "OUT_OF_CLASS",
        ] = "UNIQUE" if len(found) == 1 else "AMBIGUOUS"

        return E2GluedOutput(
            tick=tick,
            regime=regime,
            sections=tuple(found),
            frame_activity=frame_activity,
        )

