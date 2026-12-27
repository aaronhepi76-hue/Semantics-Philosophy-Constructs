from __future__ import annotations

import itertools
from typing import Any

# ---------------------------------------------------------------------------
# Experiment 1 — Joint 1: Sensing vs. Observing
# ---------------------------------------------------------------------------

def world_states_exp1() -> list[dict[str, int]]:
    return [
        {"lamp": lamp, "ambient": amb, "band2": b2}
        for lamp, amb, b2 in itertools.product((0, 1), (0, 1, 2), (0, 1))
    ]


def sense_exp1(state: dict[str, int], polarity: int, offset: int, gain_fault: int) -> dict[str, Any]:
    r1 = offset + polarity * (2 * state["lamp"] + state["ambient"] + gain_fault)
    r2 = offset + polarity * state["ambient"]
    s_bin = int(r1 >= 2)
    raw_pair = (r1, r2)
    uncalibrated_diff = int((r1 - r2) >= 1)
    return {
        "r1": r1,
        "r2": r2,
        "s_bin": s_bin,
        "raw_pair": list(raw_pair),
        "uncalibrated_diff": uncalibrated_diff,
    }


def calibrate_exp1(polarity: int, offset: int, gain_fault: int) -> dict[str, int]:
    """Commissioning pair: probe (lamp=0, ambient=0) and (lamp=1, ambient=0) under known wiring."""
    s0 = sense_exp1({"lamp": 0, "ambient": 0, "band2": 0}, polarity, offset, gain_fault)
    s1 = sense_exp1({"lamp": 1, "ambient": 0, "band2": 0}, polarity, offset, gain_fault)
    diff0 = s0["r1"] - s0["r2"]
    diff1 = s1["r1"] - s1["r2"]
    inferred_polarity = 1 if (diff1 - diff0) > 0 else -1
    inferred_offset = s0["r2"]
    return {
        "inferred_polarity": inferred_polarity,
        "inferred_offset": inferred_offset,
        "inferred_gain_fault_term": inferred_polarity * diff0,
        "commissioning_diff0": diff0,
        "commissioning_diff1": diff1,
    }


def observe_exp1(
    raw: dict[str, Any],
    cal: dict[str, int],
    key: str,
) -> dict[str, Any]:
    """Emit an indexed, calibrated commitment to predicate 'lamp_on'."""
    recovered_diff = cal["inferred_polarity"] * (raw["r1"] - raw["r2"])
    # Compare against baseline midpoint threshold >= 1 using only commissioned polarity/offset.
    val = int(recovered_diff >= 1)
    return {"key": key, "predicate": "lamp_on", "value": val}


def fibres_of(states: list[dict[str, int]], g_fn, f_fn) -> dict[str, Any]:
    groups: dict[Any, list[dict[str, int]]] = {}
    for st in states:
        y = g_fn(st)
        groups.setdefault(y, []).append(st)
    ambiguous = {}
    for y, zs in sorted(groups.items(), key=lambda kv: str(kv[0])):
        fvals = sorted({f_fn(z) for z in zs})
        if len(fvals) > 1:
            ambiguous[str(y)] = {"states": zs, "feature_values": fvals}
    return {
        "num_readings": len(groups),
        "all_identified": len(ambiguous) == 0,
        "ambiguous_fibres": ambiguous,
        "fibre_sizes": {str(y): len(zs) for y, zs in sorted(groups.items(), key=lambda kv: str(kv[0]))},
    }


def run_exp1() -> dict[str, Any]:
    states = world_states_exp1()
    base = {"polarity": 1, "offset": 0, "gain_fault": 0}
    cal_base = calibrate_exp1(**base)

    # 1. Part II edit-signature check (forward_effect, reverse_effect, reporting_edit_effect)
    # Fixed reference ambient=0, band2=0; compare lamp=0 vs lamp=1.
    def eval_port(port: str, lamp: int, polarity: int, offset: int, gain_fault: int, cal: dict[str, int]):
        st = {"lamp": lamp, "ambient": 0, "band2": 0}
        s = sense_exp1(st, polarity, offset, gain_fault)
        if port == "r1":
            return s["r1"]
        if port == "s_bin":
            return s["s_bin"]
        if port == "uncalibrated_diff":
            return s["uncalibrated_diff"]
        if port == "calibrated_obs":
            return observe_exp1(s, cal, key="sig_check")["value"]
        raise ValueError(port)

    part_ii_signatures: dict[str, dict[str, Any]] = {}
    for port in ("r1", "s_bin", "uncalibrated_diff", "calibrated_obs"):
        v_l0 = eval_port(port, 0, **base, cal=cal_base)
        v_l1 = eval_port(port, 1, **base, cal=cal_base)
        forward_effect = (v_l0 != v_l1)
        # Setting port alone replaces the reporting component; lamp stays at its intervened value.
        reverse_effect = False
        # Reporting edit: change gain_fault (0->1) or polarity (+1->-1) leaving lamp=0 fixed.
        v_gf = eval_port(port, 0, polarity=1, offset=0, gain_fault=1, cal=cal_base)
        v_pol = eval_port(port, 0, polarity=-1, offset=0, gain_fault=0, cal=cal_base)
        v_pol_l1 = eval_port(port, 1, polarity=-1, offset=0, gain_fault=0, cal=cal_base)
        reporting_edit_effect = (v_gf != v_l0) or (v_pol != v_l0) or (v_pol_l1 != v_l1)
        part_ii_signatures[port] = {
            "baseline_lamp0": v_l0,
            "baseline_lamp1": v_l1,
            "under_gain_fault_lamp0": v_gf,
            "under_polarity_flip_lamp0": v_pol,
            "under_polarity_flip_lamp1": v_pol_l1,
            "forward_effect": forward_effect,
            "reverse_effect": reverse_effect,
            "reporting_edit_effect": reporting_edit_effect,
            "qualifies_as_part_ii_observation": forward_effect and (not reverse_effect) and reporting_edit_effect,
        }

    # 2. Part VII Identification (I1)-(I4)
    f_lamp = lambda st: st["lamp"]
    ident_r1 = fibres_of(states, lambda st: sense_exp1(st, **base)["r1"], f_lamp)
    ident_sbin = fibres_of(states, lambda st: sense_exp1(st, **base)["s_bin"], f_lamp)
    ident_raw_pair_base = fibres_of(states, lambda st: tuple(sense_exp1(st, **base)["raw_pair"]), f_lamp)
    ident_raw_pair_inv = fibres_of(
        states,
        lambda st: tuple(sense_exp1(st, polarity=-1, offset=10, gain_fault=0)["raw_pair"]),
        f_lamp,
    )
    ident_raw_pair_fault = fibres_of(
        states,
        lambda st: tuple(sense_exp1(st, polarity=1, offset=0, gain_fault=1)["raw_pair"]),
        f_lamp,
    )
    ident_uncal_diff_base = fibres_of(states, lambda st: sense_exp1(st, **base)["uncalibrated_diff"], f_lamp)
    ident_uncal_diff_inv = fibres_of(
        states,
        lambda st: sense_exp1(st, polarity=-1, offset=10, gain_fault=0)["uncalibrated_diff"],
        f_lamp,
    )
    # (I4): g and (g, h o g) have identical fibres; verify for h = uncalibrated_diff on raw_pair.
    g_pair = lambda st: tuple(sense_exp1(st, **base)["raw_pair"])
    g_plus_h = lambda st: (tuple(sense_exp1(st, **base)["raw_pair"]), sense_exp1(st, **base)["uncalibrated_diff"])
    i4_partition_base = sorted(sorted((s["lamp"], s["ambient"], s["band2"]) for s in zs) for zs in _group_list(states, g_pair))
    i4_partition_aug = sorted(sorted((s["lamp"], s["ambient"], s["band2"]) for s in zs) for zs in _group_list(states, g_plus_h))
    i4_holds = (i4_partition_base == i4_partition_aug)

    # 3. Part IV (R) minimal representation check under baseline selection history H
    # Both a direct sensor-coupled regulator (reading raw_pair) and calibrated_obs succeed iff output == lamp.
    def reg_from_raw(raw_pair: tuple[int, int]) -> int:
        return int((raw_pair[0] - raw_pair[1]) >= 1)

    def reg_from_obs(obs: dict[str, Any]) -> int:
        return obs["value"]

    history_rows = []
    raw_reg_correct = 0
    obs_reg_correct = 0
    for st in states:
        s = sense_exp1(st, **base)
        obs = observe_exp1(s, cal_base, key=f"H_{st['lamp']}_{st['ambient']}_{st['band2']}")
        a_raw = reg_from_raw(tuple(s["raw_pair"]))
        a_obs = reg_from_obs(obs)
        # Swap control: negate output (fails retention rho).
        raw_ok = (a_raw == st["lamp"])
        obs_ok = (a_obs == st["lamp"])
        raw_reg_correct += int(raw_ok)
        obs_reg_correct += int(obs_ok)
        history_rows.append({"state": st, "raw_out": a_raw, "obs_out": a_obs, "raw_ok": raw_ok, "obs_ok": obs_ok})

    # Verify Dir pairing sensitivity: swapping the output of either regulator drops tracking from 12/12 to 0/12.
    raw_swapped_ok = sum(int((1 - reg_from_raw(tuple(sense_exp1(st, **base)["raw_pair"]))) == st["lamp"]) for st in states)
    obs_swapped_ok = sum(int((1 - observe_exp1(sense_exp1(st, **base), cal_base, "swap")["value"]) == st["lamp"]) for st in states)

    part_iv_r_check = {
        "history_size": len(states),
        "raw_pair_regulator": {
            "prod": "selected_on_H",
            "faithful_on_H": raw_reg_correct == len(states),
            "correct_count": raw_reg_correct,
            "swapped_pairing_correct_count": raw_swapped_ok,
            "dir_tracking_sensitive": raw_reg_correct > raw_swapped_ok,
            "satisfies_R": (raw_reg_correct == len(states)) and (raw_reg_correct > raw_swapped_ok),
        },
        "calibrated_obs_regulator": {
            "prod": "selected_on_H",
            "faithful_on_H": obs_reg_correct == len(states),
            "correct_count": obs_reg_correct,
            "swapped_pairing_correct_count": obs_swapped_ok,
            "dir_tracking_sensitive": obs_reg_correct > obs_swapped_ok,
            "satisfies_R": (obs_reg_correct == len(states)) and (obs_reg_correct > obs_swapped_ok),
        },
    }

    # 4. Recoding invariance & decoupled-error check
    recoded = {"polarity": -1, "offset": 10, "gain_fault": 0}
    cal_recoded = calibrate_exp1(**recoded)
    raw_changed_on_recode = 0
    obs_invariant_on_recode = 0
    uncal_diff_invariant_on_recode = 0
    action_rule_same = 0
    recode_rows = []
    for st in states:
        s0 = sense_exp1(st, **base)
        s1 = sense_exp1(st, **recoded)
        o0 = observe_exp1(s0, cal_base, key="base")
        o1 = observe_exp1(s1, cal_recoded, key="recoded")
        # Fixed downstream action rule: ring_bell(pred) == pred["value"]
        raw_diff = s0["raw_pair"] != s1["raw_pair"]
        obs_same = o0["value"] == o1["value"]
        raw_changed_on_recode += int(raw_diff)
        obs_invariant_on_recode += int(obs_same)
        uncal_diff_invariant_on_recode += int(s0["uncalibrated_diff"] == s1["uncalibrated_diff"])
        action_rule_same += int(o0["value"] == o1["value"] == st["lamp"])
        recode_rows.append({
            "state": st,
            "raw_base": s0["raw_pair"],
            "raw_recoded": s1["raw_pair"],
            "uncal_diff_base": s0["uncalibrated_diff"],
            "uncal_diff_recoded": s1["uncalibrated_diff"],
            "obs_base": o0["value"],
            "obs_recoded": o1["value"],
        })

    # Decoupled error: gain_fault=1 with stale calibration cal_base (no recalibration)
    # Second witness directly reports lamp truth (independent check).
    fault_params = {"polarity": 1, "offset": 0, "gain_fault": 1}
    fault_rows = []
    false_positives_lamp0 = 0
    lamp0_total = 0
    lamp1_correct = 0
    lamp1_total = 0
    for st in states:
        sf = sense_exp1(st, **fault_params)
        of = observe_exp1(sf, cal_base, key="stale_fault")
        second_witness = st["lamp"]
        violation = (of["value"] != second_witness)
        if st["lamp"] == 0:
            lamp0_total += 1
            false_positives_lamp0 += int(of["value"] == 1)
        else:
            lamp1_total += 1
            lamp1_correct += int(of["value"] == 1)
        fault_rows.append({
            "state": st,
            "raw_fault": sf["raw_pair"],
            "obs_stale": of["value"],
            "second_witness": second_witness,
            "violation": violation,
        })

    # Uncalibrated symmetry limit:
    # Under no commissioning and no feedback, compare (polarity=+1, offset=0, lamp=l)
    # against (polarity=-1, offset=0, lamp=1-l) with ambient shifted? Specifically, check exact distribution
    # of raw_diff = r1 - r2 under lamp in {0,1} and gain_fault in {0,1} or offset/polarity symmetry.
    # For polarity=+1, raw_diff in {0, 2}; for polarity=-1, raw_diff in {0, -2}.
    # With offset=2 for polarity=-1, raw_diff_shifted = (r1-r2)+2 takes {2, 0} on lamp=(0,1): exact swap!
    sym_pos = sorted((st["lamp"], sense_exp1(st, polarity=1, offset=0, gain_fault=0)["r1"] - sense_exp1(st, polarity=1, offset=0, gain_fault=0)["r2"]) for st in states)
    sym_neg_swapped = sorted((1 - st["lamp"], (sense_exp1(st, polarity=-1, offset=0, gain_fault=0)["r1"] - sense_exp1(st, polarity=-1, offset=0, gain_fault=0)["r2"]) + 2) for st in states)
    symmetry_indistinguishable = (sym_pos == sym_neg_swapped)

    return {
        "experiment": "exp1_sensing_vs_observing",
        "num_states": len(states),
        "calibration_base": cal_base,
        "calibration_recoded": cal_recoded,
        "part_ii_signatures": part_ii_signatures,
        "break_1_part_ii_collapses_all_four": all(v["qualifies_as_part_ii_observation"] for v in part_ii_signatures.values()),
        "part_vii_identification": {
            "r1": ident_r1,
            "s_bin": ident_sbin,
            "raw_pair_base": ident_raw_pair_base,
            "raw_pair_inverted_offset": ident_raw_pair_inv,
            "raw_pair_gain_fault": ident_raw_pair_fault,
            "uncalibrated_diff_base": ident_uncal_diff_base,
            "uncalibrated_diff_inverted_offset": ident_uncal_diff_inv,
            "i4_holds_for_raw_pair_and_uncal_diff": i4_holds,
        },
        "part_iv_r_check": part_iv_r_check,
        "break_2_r_collapses_raw_and_obs": (
            part_iv_r_check["raw_pair_regulator"]["satisfies_R"]
            and part_iv_r_check["calibrated_obs_regulator"]["satisfies_R"]
        ),
        "recoding_invariance": {
            "raw_pair_changed_count": raw_changed_on_recode,
            "calibrated_obs_invariant_count": obs_invariant_on_recode,
            "uncalibrated_diff_invariant_count": uncal_diff_invariant_on_recode,
            "downstream_action_accurate_without_edit_count": action_rule_same,
            "rows": recode_rows,
        },
        "decoupled_error_gain_fault": {
            "raw_pair_still_identifies_lamp": ident_raw_pair_fault["all_identified"],
            "lamp0_false_positives": false_positives_lamp0,
            "lamp0_total": lamp0_total,
            "lamp1_correct": lamp1_correct,
            "lamp1_total": lamp1_total,
            "rows": fault_rows,
        },
        "uncalibrated_symmetry_limit": {
            "raw_diff_plus_lamp_vs_neg_swapped_lamp_plus_2_identical": symmetry_indistinguishable,
            "pos_distribution": sorted({d for _, d in sym_pos}),
            "neg_raw_distribution": sorted({sense_exp1(st, polarity=-1, offset=0, gain_fault=0)["r1"] - sense_exp1(st, polarity=-1, offset=0, gain_fault=0)["r2"] for st in states}),
        },
    }


def _group_list(items, key_fn):
    g: dict[Any, list[Any]] = {}
    for x in items:
        g.setdefault(key_fn(x), []).append(x)
    return list(g.values())


# The two nested readers of lines 173 to 177, also exposed for tests.
def reg_from_raw(raw_pair: tuple[int, int]) -> int:
    return int((raw_pair[0] - raw_pair[1]) >= 1)

def reg_from_obs(obs: dict[str, Any]) -> int:
    return obs["value"]
