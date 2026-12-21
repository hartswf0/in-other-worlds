"""The referee's verdict: FITNESS.md gates G1-G10, per stage, plus the lexicographic rank key and the Pareto front.

    /home/user/s3dvenv/bin/python contract.py REPORT.json                 # per-gate PASS/FAIL table
    /home/user/s3dvenv/bin/python contract.py rank R1.json R2.json ...    # ranking + Pareto front (items 2-6)

REPORT.json is written by evaluate_v2.py (runs/<stem>_v2/report.json). This module is pure: it reads the
logged run metrics and applies the contract; it never runs physics. Status values:
  PASS         the gate's condition holds with the evidence the contract demands (S3 for G1-G6; any stage
               for the static gates G7, G8; S2 for G9, G10)
  PROVISIONAL  the condition holds on this stage's data, but the stage is below the one the contract demands
  FAIL         the condition is violated (or, at the demanding stage, the evidence is insufficient)
  NOT_RUN      no data for this gate
"""
import hashlib
import json
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
FITNESS = os.path.join(os.path.dirname(HERE), "FITNESS.md")
LOADS = os.path.join(os.path.dirname(HERE), "forage", "loads.md")

STAGES = ["S1", "S2", "S3"]
STAGE_SPEC = {   # FITNESS.md "Staged evaluation"
    "S1": {"balls": 80, "commands": 60, "seeds": 2, "kind": "screen"},
    "S2": {"balls": "full fill (>= 150)", "commands": "until empty or 300", "seeds": 5, "kind": "empty", "cap": 300},
    "S3": {"balls": "full fill", "commands": "until empty", "seeds": 10, "kind": "empty", "cap": 400},
}

LIMITS = {
    "stall_Ncm": (18.0, "FITNESS.md: 45603 stall 18 N cm (search snippet, ASSUMED)"),
    "peak_frac": (0.50, "FITNESS.md G4"),
    "rms_frac": (0.25, "FITNESS.md G4"),
    # advisory (reported, not gated): loads.md M5 -- Pybricks-model shaft stall 13.8 N cm (DERIVED from opened data)
    "stall_strict_Ncm": (13.8, "forage/loads.md M5 (DERIVED from the opened Pybricks motor model)"),
    "radial_N": (14.0, "forage/loads.md 'Flat radial cap (if the referee cannot compute overhang) <= 14 N' "
                       "(DERIVED from a SNIPPET ABS strength; 1-stud overhang ASSUMED); FITNESS default was 20 N ASSUMED"),
    "radial_fallback_N": (20.0, "FITNESS.md G5 (ASSUMED) -- used only if forage/loads.md is missing"),
    "tooth_N": (10.0, "forage/loads.md G5 table: 8t safe point 4 N cm / 4 mm (SNIPPET G3 + DERIVED)"),
    "bending_Nmm_advisory": (110.0, "forage/loads.md: M <= 110 N mm (half of DERIVED 227 N mm yield); advisory: "
                                    "the moment here is about the sand3d joint origin, not the real bearing face"),
    "pen_mm": (0.5, "FITNESS.md G6"),
    "legality": (0.95, "FITNESS.md G7"),
    "fill_min": (150, "FITNESS.md G3"),
    "stranded_max": (2, "FITNESS.md G3"),
    "g1_min_dispenses": (1500, "FITNESS.md G1"),
    "g1_ub": (0.002, "FITNESS.md G1 (3/1500)"),
    "g2_lb": (0.99, "FITNESS.md G2"),
}
Z95 = 1.959963984540054
PAYLOAD_CLASSES = ["P1", "P2", "P3", "P4", "P5", "P6", "P7"]


def radial_limit():
    if os.path.exists(LOADS):
        return LIMITS["radial_N"]
    return LIMITS["radial_fallback_N"]


def contract_sha():
    try:
        return hashlib.sha256(open(FITNESS, "rb").read()).hexdigest()[:16]
    except OSError:
        return None


# ------------------------------------------------------------------ statistics
def wilson_lb(k, n, z=Z95):
    """Wilson score interval, lower end (two-sided 95 % z = 1.96, as FITNESS.md says 'Wilson 95% lower bound')."""
    if n <= 0:
        return 0.0
    k = min(max(k, 0), n)
    p = k / n
    den = 1 + z * z / n
    c = p + z * z / (2 * n)
    r = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n))
    return max(0.0, (c - r) / den)


def jam_upper(x, n):
    """95 % upper bound on a per-dispense probability: rule of three (3/n) when x = 0 (FITNESS.md),
    else the exact one-sided Clopper-Pearson bound."""
    if n <= 0:
        return 1.0
    if x == 0:
        return min(1.0, 3.0 / n)
    try:
        from scipy.stats import beta
        return float(beta.ppf(0.95, x + 1, n - x)) if x < n else 1.0
    except Exception:   # no scipy: normal approximation, flagged
        p = x / n
        return min(1.0, p + 1.645 * math.sqrt(p * (1 - p) / n) + 1 / n)


# ------------------------------------------------------------------ pooling
def pool(runs, META=None, fill=None):
    """Pool the per-seed run metrics of one stage (sim2.Episode2.run output)."""
    META = META or {}
    if not runs:
        return None
    n = sum(r["commands_counted"] for r in runs)
    k1 = sum(r["n_one"] for r in runs)
    nz = sum(r["n_zero"] for r in runs)
    nd = sum(r["n_double"] for r in runs)
    nj = sum(r["n_unrecovered_jam"] for r in runs)
    secs = sum(r["command_seconds"] for r in runs)
    peak = max(r["torque"]["peak_Ncm"] for r in runs)
    p99 = max(r["torque"]["p99_Ncm"] for r in runs)
    rms = max(r["torque"]["rms_motor_on_Ncm"] for r in runs)
    stall = runs[0]["torque"]["stall_Ncm"]
    axles = {}
    for r in runs:
        for a in r["axles"]:
            A = axles.setdefault(a["joint"], {"joint": a["joint"], "ratio_to_drive": a["ratio_to_drive"],
                                              "radial_peak_N": 0.0, "radial_peak_raw_N": 0.0, "radial_p999_N": 0.0,
                                              "radial_p99_N": 0.0, "axial_peak_N": 0.0,
                                              "bending_peak_Nmm": 0.0, "bending_p99_Nmm": 0.0})
            for kk in ("radial_peak_N", "radial_peak_raw_N", "radial_p999_N", "radial_p99_N", "axial_peak_N",
                       "bending_peak_Nmm", "bending_p99_Nmm"):
                A[kk] = max(A[kk], a.get(kk, 0.0))
    # gear tooth force = torque / pitch radius (r = 0.5 t mm, forge/facts/units.md via loads.md G7)
    gears = []
    for g in META.get("gears", []) or []:
        j, t = g.get("joint", "drive"), float(g["teeth"])
        ratio = abs(axles.get(j, {}).get("ratio_to_drive", 1.0)) or 1.0
        r_m = 0.5 * t / 1000.0
        tau_peak = peak / 100.0 / ratio          # torque on that axle (losses ignored)
        tau_p99 = p99 / 100.0 / ratio
        gears.append({"joint": j, "teeth": t, "pitch_radius_mm": 0.5 * t,
                      "tooth_force_peak_N": round(tau_peak / r_m, 3), "tooth_force_p99_N": round(tau_p99 / r_m, 3)})
        if j in axles:
            axles[j]["radial_plus_tooth_peak_N"] = round(axles[j]["radial_peak_N"] + tau_peak / r_m, 3)
    for A in axles.values():
        A.setdefault("radial_plus_tooth_peak_N", A["radial_peak_N"])
    pen = max(r["max_penetration_mm"] for r in runs)
    if fill and fill.get("max_penetration_mm") is not None:
        pen = max(pen, fill["max_penetration_mm"])
    strandeds = [r["stranded"] for r in runs if r.get("stranded") is not None]
    ends = [r["end_reason"] for r in runs]
    return {
        "seeds": [r["seed"] for r in runs], "dispense_attempts": n, "exactly_one": k1, "zeros": nz, "doubles": nd,
        "unrecovered_jams": nj, "recovered_stalls": sum(r["recovered_stalls"] for r in runs),
        "commands_with_recovered_stall": sum(r["commands_with_recovered_stall"] for r in runs),
        "balls_lost": sum(r["balls_lost"] for r in runs), "leaked_before_start": sum(r["leaked_before_start"] for r in runs),
        "exactly_one_rate": round(k1 / n, 5) if n else None,
        "wilson_lb": round(wilson_lb(k1, n), 5),
        "jam_ub": round(jam_upper(nj, n), 6),
        "jam_ub_method": "rule of three (3/n)" if nj == 0 else "Clopper-Pearson one-sided 95 %",
        "throughput_per_min": round(k1 / (secs / 60.0), 3) if secs > 0 else 0.0,
        "torque": {"stall_Ncm": stall, "peak_Ncm": peak, "p99_Ncm": p99, "rms_motor_on_Ncm": rms,
                   "rms_all_Ncm": max(r["torque"]["rms_all_command_time_Ncm"] for r in runs),
                   "seconds_at_limit": round(sum(r["torque"]["seconds_at_limit"] for r in runs), 4),
                   "margin": round(1 - peak / stall, 4)},
        "axles": list(axles.values()), "gears": gears,
        "max_penetration_mm": pen,
        "stranded_max": max(strandeds) if strandeds else None, "stranded_per_seed": strandeds,
        "end_reasons": ends,
        "balls_loaded": [r["balls_loaded"] for r in runs],
        "sim_seconds": round(sum(r["sim_seconds"] for r in runs), 2),
        "wall_seconds_sum": round(sum(r["wall_seconds"] for r in runs), 2),
    }


# ------------------------------------------------------------------ gates
def _g(status, value, limit, why):
    return {"status": status, "value": value, "limit": limit, "why": why}


def _ok(cond, stage, final_stage="S3"):
    if not cond:
        return "FAIL"
    return "PASS" if STAGES.index(stage) >= STAGES.index(final_stage) else "PROVISIONAL"


def motor_id(META):
    """'21980' when META names the LEGO Powered Up / WeDo 2.0 Medium Motor; None = the v2 default (45603)."""
    mid = str((META or {}).get("motor") or "").strip()
    return mid if mid and mid != "45603" else None


def physics_gates(P, stage, fill_held, prefix="", META=None):
    """G1-G6 on a pooled stage P."""
    G = {}
    n, nj = P["dispense_attempts"], P["unrecovered_jams"]
    nmin, ubmax = LIMITS["g1_min_dispenses"][0], LIMITS["g1_ub"][0]
    if nj > 0:
        G["G1"] = _g("FAIL", {"unrecovered_jams": nj, "n": n, "ub": P["jam_ub"]}, "0 jams, >= 1500 dispenses",
                     f"{nj} unrecovered jam(s) in {n} dispense commands")
    elif stage == "S3":
        st = "PASS" if (n >= nmin and P["jam_ub"] <= ubmax) else "FAIL"
        G["G1"] = _g(st, {"unrecovered_jams": 0, "n": n, "ub": P["jam_ub"]}, f"n >= {nmin}, ub <= {ubmax}",
                     "0 jams" + ("" if st == "PASS" else f" but only {n} dispenses (< {nmin}): bound {P['jam_ub']:.4f} > {ubmax}"))
    else:
        G["G1"] = _g("PROVISIONAL", {"unrecovered_jams": 0, "n": n, "ub": P["jam_ub"]}, f"0 jams; n >= {nmin} at S3",
                     f"0 jams in {n}; rule-of-three bound {P['jam_ub']:.4f} (S3 needs <= {ubmax})")
    lb, rate = P["wilson_lb"], P["exactly_one_rate"]
    need = LIMITS["g2_lb"][0]
    small = n < 385   # Wilson lb of n/n reaches 0.99 only from n = 381
    if lb >= need:
        st = _ok(True, stage)
    elif stage != "S3" and small and rate is not None and rate >= need:
        st = "PROVISIONAL"
    else:
        st = "FAIL"
    G["G2"] = _g(st, {"wilson_lb": lb, "rate": rate, "n": n, "zeros": P["zeros"], "doubles": P["doubles"],
                      "jams": nj}, f"Wilson lb >= {need}",
                 f"{P['exactly_one']}/{n} exactly one; zeros {P['zeros']}, doubles {P['doubles']}, jams {nj}"
                 + ("; sample too small for the bound, point estimate used" if st == "PROVISIONAL" and lb < need else ""))
    fmin, smax = LIMITS["fill_min"][0], LIMITS["stranded_max"][0]
    if fill_held is None:
        G["G3"] = _g("NOT_RUN", None, f"fill >= {fmin}", "no fill test")
    elif stage == "S1":
        G["G3"] = _g("PROVISIONAL" if fill_held >= fmin else "FAIL", {"fill_held": fill_held}, f"fill >= {fmin}",
                     f"fill test held {fill_held}; emptying is measured at S2/S3")
    else:
        sm = P["stranded_max"]
        capped = [e for e in P["end_reasons"] if e.startswith("command cap")]
        cond = fill_held >= fmin and sm is not None and sm <= smax and not capped
        why = f"fill test held {fill_held}; stranded per seed {P['stranded_per_seed']}; ends {sorted(set(P['end_reasons']))}"
        G["G3"] = _g(_ok(cond, stage), {"fill_held": fill_held, "stranded_max": sm}, f"fill >= {fmin}, stranded <= {smax}", why)
    T = P["torque"]
    mid = motor_id(META)
    stall = LIMITS["stall_Ncm"][0] if mid is None else float(T["stall_Ncm"])   # 21980: motor_21980.json (ASSUMED)
    pk_lim, rms_lim = LIMITS["peak_frac"][0] * stall, LIMITS["rms_frac"][0] * stall
    if mid is not None:
        pk_lim, rms_lim = round(pk_lim, 3), round(rms_lim, 3)
    cond = T["peak_Ncm"] <= pk_lim and T["rms_motor_on_Ncm"] <= rms_lim
    ss = LIMITS["stall_strict_Ncm"][0]
    tail = (f"Advisory (loads.md stall {ss}): peak <= {ss / 2:.2f} "
            f"{'met' if T['peak_Ncm'] <= ss / 2 else 'NOT met'}, RMS <= {ss / 4:.2f} {'met' if T['rms_motor_on_Ncm'] <= ss / 4 else 'NOT met'}"
            if mid is None else f"Motor {mid}: stall {stall:.2f} N cm from motor_{mid}.json (ASSUMED proxy model, not measured)")
    G["G4"] = _g(_ok(cond, stage), {"peak_Ncm": T["peak_Ncm"], "p99_Ncm": T["p99_Ncm"], "rms_motor_on_Ncm": T["rms_motor_on_Ncm"],
                                    "seconds_at_limit": T["seconds_at_limit"], **({"motor": mid, "stall_Ncm": stall} if mid else {})},
                 f"peak <= {pk_lim} N cm, RMS <= {rms_lim} N cm",
                 f"peak {T['peak_Ncm']:.2f}, p99 {T['p99_Ncm']:.2f}, RMS(motor on) {T['rms_motor_on_Ncm']:.2f} N cm; "
                 f"{T['seconds_at_limit']} s at the torque limit. " + tail)
    rl, rsrc = radial_limit()
    tl = LIMITS["tooth_N"][0]
    worst = max(P["axles"], key=lambda a: a["radial_plus_tooth_peak_N"]) if P["axles"] else None
    tooth = max([g["tooth_force_peak_N"] for g in P["gears"]], default=None)
    cond = worst is not None and worst["radial_plus_tooth_peak_N"] <= rl and (tooth is None or tooth <= tl)
    bend = max([a["bending_peak_Nmm"] for a in P["axles"]], default=None)
    G["G5"] = _g(_ok(cond, stage), {"radial_peak_N": worst and worst["radial_peak_N"], "radial_peak_raw_N": worst and worst["radial_peak_raw_N"],
                                    "radial_p99_N": worst and worst["radial_p99_N"],
                                    "radial_plus_tooth_peak_N": worst and worst["radial_plus_tooth_peak_N"], "axle": worst and worst["joint"],
                                    "tooth_force_peak_N": tooth, "bending_peak_Nmm_advisory": bend},
                 f"radial (+ tooth) <= {rl} N; tooth <= {tl} N",
                 f"worst axle {worst and worst['joint']}: radial peak (5 ms mean) {worst and worst['radial_peak_N']} N, "
                 f"raw substep peak {worst and worst['radial_peak_raw_N']} N, p99.9 {worst and worst['radial_p999_N']} N, p99 {worst and worst['radial_p99_N']} N"
                 + (f"; tooth force peak {tooth} N" if tooth is not None else "; no gears declared (META['gears'])")
                 + f". Limit source: {rsrc}")
    pl = LIMITS["pen_mm"][0]
    G["G6"] = _g(_ok(P["max_penetration_mm"] <= pl, stage), {"max_penetration_mm": P["max_penetration_mm"]},
                 f"<= {pl} mm", f"max ball-part penetration {P['max_penetration_mm']} mm (sampled every 10 ms control tick)")
    if prefix:
        G = {prefix + k: v for k, v in G.items()}
    return G


def static_gates(static):
    L = static.get("legality") or {}
    unknown = L.get("unknown_ids", [])
    mism = L.get("ldraw_mismatches", [])
    custom = static.get("custom_parts", [])
    undeclared = static.get("custom_undeclared", [])
    leg = L.get("legality", 0.0)
    cond = not unknown and not mism and leg >= LIMITS["legality"][0] and not undeclared
    why = (f"legality {leg}; unknown LDraw IDs {unknown}; LDraw bbox mismatches {len(mism)}; "
           f"custom parts {len(custom)} ({'0 = full marks' if not custom else ', '.join(custom)}); undeclared custom {undeclared}")
    # SELF-CONTAINED, FULLY BUILT rule (user requirement, hard gate; 2026-12-21): 0 custom parts, connect.py
    # self_contained (one component with motor 21980 + hub + sensor), a real sensor at the outlet box.
    sc = static.get("self_contained")
    if sc is None:
        sc_ok, sc_why = False, "self-contained check not run (report predates the 2026-12-21 rule): FAIL"
    else:
        sc_ok, sc_why = bool(sc.get("pass")) and not custom, "self-contained: " + str(sc.get("why", sc.get("reason")))
    # G10 change parts (2026-12-21): every class build that was made must be legal and self-contained too
    cps = static.get("change_parts") or {}
    cp_bad = {c: v.get("why") for c, v in cps.items() if not v.get("ok")}
    n_cp = sum(len(v.get("declared") or []) for v in cps.values())
    why += "; " + sc_why + (f"; change parts {n_cp} declared over {len(cps)} class build(s)" if cps else "")
    if cp_bad:
        why += f"; failing class builds {sorted(cp_bad)}"
    cl = static.get("clutch_part")      # META['clutch'] declared: a real 76019 / 60c01 must be in the build
    if cl is not None and not cl.get("ok"):
        why += f"; META['clutch'] = {cl.get('declared')} but no such part in the build"
    cond_all = cond and sc_ok and not cp_bad and (cl is None or cl.get("ok"))
    G = {"G7": _g("PASS" if cond_all else "FAIL", {"legality": leg, "unknown_ids": unknown, "mismatches": len(mism),
                                                    "custom_count": len(custom), "undeclared": undeclared,
                                                    "self_contained": None if sc is None else {k: sc.get(k) for k in (
                                                        "pass", "custom_parts", "self_contained", "components",
                                                        "largest_component", "electronics_connected",
                                                        "sensor_on_ball_path", "sensors", "floating")},
                                                    "change_parts": {c: {"declared": v.get("declared"), "ok": v.get("ok")}
                                                                     for c, v in cps.items()},
                                                    "full_marks": cond_all and not custom},
                  "real LDraw IDs; legality >= 0.95; SELF-CONTAINED (0 custom, 1 connected component with motor, hub "
                  "and sensor; sensor at the outlet); change-part builds legal and self-contained", why)}
    g8 = static.get("g8")
    if g8 is None:
        G["G8"] = _g("NOT_RUN", None, "OK/EMPTY/JAM", "no control program checked")
    else:
        bad = [s["name"] + ": " + s["why"] for s in g8.get("scenarios", []) if s["gated"] and not s["pass"]]
        info = [s["name"] + (" pass" if s["pass"] else " FAIL") for s in g8.get("scenarios", []) if not s["gated"]]
        G["G8"] = _g("PASS" if g8.get("pass") else "FAIL", {"control": g8.get("control")}, "OK <emotion> n / EMPTY / JAM",
                     ("; ".join(bad) if bad else ("all gated scenarios answered correctly" if g8.get("scenarios") else "not run")) + (f" (informative: {', '.join(info)})" if info else "")
                     + (f"; {g8['reason']}" if g8.get("reason") else ""))
    return G


def evaluate(report):
    META = report.get("META", {})
    fill = report.get("fill")
    fill_held = fill.get("held_level_full") if fill else None
    stages = report.get("stages", {})
    out = {"contract_sha256_16": contract_sha(), "report_contract_sha256_16": report.get("contract_sha256_16"),
           "per_stage": {}, "pooled": {}}
    static = static_gates(report.get("static", {}))
    reached = None
    for st in STAGES:
        runs = stages.get(st, {}).get("runs")
        if not runs:
            continue
        P = pool(runs, META, fill)
        out["pooled"][st] = P
        G = physics_gates(P, st, fill_held, META=META)
        G.update(static)
        out["per_stage"][st] = G
        reached = st
    # G9 sensorless (open loop) at S2: G1 (0 unrecovered jams) and G2 (Wilson lb >= 0.99)
    g9runs = report.get("g9", {}).get("S2", {}).get("runs")
    if g9runs:
        P9 = pool(g9runs, META, fill)
        out["pooled"]["G9_open_S2"] = P9
        cond = P9["unrecovered_jams"] == 0 and P9["wilson_lb"] >= LIMITS["g2_lb"][0]
        g9 = _g("PASS" if cond else "FAIL", {"unrecovered_jams": P9["unrecovered_jams"], "wilson_lb": P9["wilson_lb"],
                                             "n": P9["dispense_attempts"], "zeros": P9["zeros"], "doubles": P9["doubles"]},
                "open loop at S2: 0 unrecovered jams and Wilson lb >= 0.99",
                f"open loop: {P9['exactly_one']}/{P9['dispense_attempts']} exactly one, zeros {P9['zeros']}, doubles {P9['doubles']}, jams {P9['unrecovered_jams']}"
                + (f" (motor {motor_id(META)}: timed dc pulses of open_loop_s = {META.get('open_loop_s')} s at "
                   f"{META.get('open_loop_duty', 100)} %; a timed pulse has no jam outcome, a blocked drive shows as zeros)"
                   if motor_id(META) else ""))
    else:
        g9r = report.get("g9", {})
        g9 = _g("NOT_RUN", None, "open loop at S2", "open-loop S2 not run" + (f" ({g9r.get('note')})" if g9r.get("note") else ""))
    # G10 universal: every payload class passes G1-G6 at S2 (P1 = the main S2 runs)
    classes = {}
    for c in PAYLOAD_CLASSES:
        runs = stages.get("S2", {}).get("runs") if c == "P1" else report.get("g10", {}).get(c, {}).get("S2", {}).get("runs")
        chg = (report.get("static", {}).get("change_parts") or {}).get(c)   # G10 change part check (2026-12-21)
        if not runs and not (chg is not None and not chg.get("ok")):
            classes[c] = {"status": "NOT_RUN"}
            continue
        if chg is not None and not chg.get("ok"):     # change part rule broken (2026-12-21): the class fails
            classes[c] = {"status": "FAIL", "failed": ["change_part"], "why": chg.get("why")}
            continue
        Pc = pool(runs, META, None)
        Gc = physics_gates(Pc, "S2", fill_held if c == "P1" else (report.get("g10", {}).get(c, {}).get("fill_held") or fill_held),
                           META=META)
        okc = all(Gc[k]["status"] in ("PASS", "PROVISIONAL") for k in ("G1", "G2", "G4", "G5", "G6"))
        classes[c] = {"status": "PASS" if okc else "FAIL",
                      "failed": [k for k in ("G1", "G2", "G4", "G5", "G6") if Gc[k]["status"] == "FAIL"],
                      "wilson_lb": Pc["wilson_lb"], "jams": Pc["unrecovered_jams"], "n": Pc["dispense_attempts"]}
    npass = sum(1 for v in classes.values() if v["status"] == "PASS")
    nrun = sum(1 for v in classes.values() if v["status"] != "NOT_RUN")
    g10 = _g("PASS" if npass == len(PAYLOAD_CLASSES) else ("NOT_RUN" if nrun <= 1 and classes["P1"]["status"] == "NOT_RUN" else "FAIL"),
             {"classes_passed": npass, "classes_run": nrun, "classes": classes},
             "all 7 payload classes pass G1-G6 at S2",
             f"{npass}/7 classes pass; not run: {[c for c, v in classes.items() if v['status'] == 'NOT_RUN']}")
    if reached:
        out["per_stage"][reached]["G9"] = g9
        out["per_stage"][reached]["G10"] = g10
        final = out["per_stage"][reached]
    else:
        final = dict(static, G9=g9, G10=g10)
    order = ["G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8", "G9", "G10"]
    final = {k: final[k] for k in order if k in final}
    passed = sum(1 for g in final.values() if g["status"] in ("PASS", "PROVISIONAL"))
    out["stage_reached"] = reached
    out["gates"] = final
    out["gates_passed"] = passed
    out["contract_met"] = reached == "S3" and all(g["status"] == "PASS" for g in final.values())
    core = ["G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8"]
    out["stage_passed"] = {st: all(out["per_stage"][st][k]["status"] in ("PASS", "PROVISIONAL") for k in core)
                           for st in out["per_stage"]}
    P = out["pooled"].get(reached) if reached else None
    items = {
        "1_gates_passed": passed, "1_stage_reached": reached, "1_G9_passed": g9["status"] == "PASS",
        "1_payload_classes_passed": npass,
        "2_jam_ub": P["jam_ub"] if P else 1.0,
        "3_wilson_lb": P["wilson_lb"] if P else 0.0,
        "4_torque_margin": P["torque"]["margin"] if P else -1.0,
        "5_throughput_per_min": P["throughput_per_min"] if P else 0.0,
        "6_part_count": report.get("static", {}).get("parts", 10 ** 6)
                        + sum(len(v.get("declared") or []) for v in (report.get("static", {}).get("change_parts") or {}).values()),
    }
    out["rank_items"] = items
    out["rank_key"] = rank_key(items)
    return out


def rank_key(it):
    """Ascending sort key (smaller = better). FITNESS.md 'Ranking', lexicographic."""
    st = STAGES.index(it["1_stage_reached"]) + 1 if it["1_stage_reached"] else 0
    return [-it["1_gates_passed"], -st, -int(bool(it["1_G9_passed"])), -it["1_payload_classes_passed"],
            it["2_jam_ub"], -it["3_wilson_lb"], -it["4_torque_margin"], -it["5_throughput_per_min"], it["6_part_count"]]


def pareto(items_list):
    """Non-dominated set over items 2-6 (jam_ub min, wilson max, margin max, throughput max, parts min)."""
    def vec(it):
        return (it["2_jam_ub"], -it["3_wilson_lb"], -it["4_torque_margin"], -it["5_throughput_per_min"], it["6_part_count"])
    V = [vec(it) for it in items_list]
    front = []
    for i, a in enumerate(V):
        dom = any(all(b[k] <= a[k] for k in range(5)) and any(b[k] < a[k] for k in range(5)) for j, b in enumerate(V) if j != i)
        if not dom:
            front.append(i)
    return front


def table(verdict):
    lines = [f"stage reached: {verdict['stage_reached']}   gates passed (PASS+PROVISIONAL): {verdict['gates_passed']}/10   "
             f"contract met: {verdict['contract_met']}"]
    for k, g in verdict["gates"].items():
        lines.append(f"  {k:4s} {g['status']:12s} {g['why']}")
    lines.append(f"  rank items: {json.dumps(verdict['rank_items'])}")
    lines.append(f"  rank key:   {verdict['rank_key']}")
    return "\n".join(lines)


def main(argv):
    if argv and argv[0] == "rank":
        rows = []
        for p in argv[1:]:
            R = json.load(open(p))
            v = R.get("verdict") or evaluate(R)
            rows.append((p, v))
        rows.sort(key=lambda r: r[1]["rank_key"])
        front = set(pareto([v["rank_items"] for _, v in rows]))
        out = []
        for i, (p, v) in enumerate(rows):
            out.append({"rank": i + 1, "report": p, "pareto": i in front, "rank_key": v["rank_key"], "items": v["rank_items"]})
        print(json.dumps(out, indent=1))
        return out
    R = json.load(open(argv[0]))
    v = evaluate(R)
    print(table(v))
    return v


if __name__ == "__main__":
    main(sys.argv[1:])
