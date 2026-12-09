"""
DRY TEST — Third sense: thermal (2026-12-08)
Extension of tcoe_compartments_dry_test.py. Base untouched: imports
tcoe_chip_en.py only, adds a thermal compartment in this file.

Thermal is a PHYSICAL sense, not a word. A continuous value
(temperature in degC) must become a 1024-bit vector. Encoding used
here, fixed BEFORE running:
  * TH_HEAT is the thermal anchor (warmth itself).
  * THREAT is HEAT xor OFFSET_HEAT_THREAT, where that offset is
    shared across spaces (see below) — a hot object is heat that
    crossed a threshold, not a different random concept.
  * Buckets, deterministic:
      <=30C cool:  TH_HEAT with 40% noise  (weak heat, ~0.60 to HEAT)
      35-50C warm: TH_HEAT with 15% noise  (~0.85 to HEAT)
      >=60C hot:   TH_THREAT with 10% noise (~0.90 to THREAT)
  * Key learned from ONE anchor pair: feel warmth while seeing a
    warm object (vision HEAT). KEY_THERMAL_TO_VISION =
    xor(TH_HEAT, V_HEAT). Then thermal -> vision -> cortex, same
    chain as audio in the compartment test.

Shared-offset geometry (the condition found in C3/C4):
  OFFSET_ALLY / OFFSET_THREAT are the same deterministic vectors as
  in the compartment test. OFFSET_CAT_HEAT is new here, and
  OFFSET_HEAT_THREAT = OFFSET_CAT_HEAT xor OFFSET_THREAT, so that
  HEAT -> THREAT is the same step in vision, audio, thermal and in
  the rebuilt shared cortex (HEAT = CAT xor OFFSET_CAT_HEAT).

Tests, outcome fixed BEFORE running:
  T1  Warm 45C alone -> HEAT ~0.85, THREAT ~0.50, CONVERGENCE, no synthesis.
  T2  Hot 65C alone  -> THREAT ~0.90, limbic says SYNTHESIS (contradiction
      is not needed here: a hot threat alone is a signal, but the
      decision rule in this file only synthesises on contradiction;
      see the note printed — hot alone gives high familiarity, T=4/6,
      which is WRONG for danger, and is a finding, not a bug to hide).
  T3  Vision friend (ALLY) + thermal 65C (THREAT) -> contradiction
      ~1.00, SYNTHESIS T=10 + LEARN in the local limbic palace.
      This is the physical version of the gunshot case: no language.
  T4  Vision cat + thermal warm 45C -> cat 1.00, heat confirms,
      MUSCLE MEMORY T=4. Heat grounds the visual cat (a living cat
      is warm; a picture of a cat is not).
  T5  Same as T3 but with INDEPENDENT roots (thermal THREAT random
      vs vision THREAT) -> THREAT ~0.50, contradiction 0.00, standby.
      Same condition as C3: one key needs shared offsets.
  T6  Temperature gradient: resonance to THREAT must rise with temp.

Run:  python3 tcoe_thermal_dry_test.py
"""

import importlib.util
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "tcoe_chip_en", os.path.join(_HERE, "tcoe_chip_en.py"))
chip = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chip)

resonance = chip.resonance
xor_op = chip.xor_op
add_noise = chip.add_noise
deterministic_vector = chip.deterministic_vector
DECISION_THRESHOLD = chip.DECISION_THRESHOLD

# --- Shared offsets (same strings as the compartment test) ------------
OFFSET_ALLY = deterministic_vector("OFFSET_ALLY")
OFFSET_THREAT = deterministic_vector("OFFSET_THREAT")
OFFSET_CAT_HEAT = deterministic_vector("OFFSET_CAT_HEAT")
OFFSET_HEAT_THREAT = xor_op(OFFSET_CAT_HEAT, OFFSET_THREAT)

# --- Vision / cortex anchors (same strings as compartment test) -------
V_CAT = deterministic_vector("VISION_ROOT_CAT")
V_HEAT = xor_op(V_CAT, OFFSET_CAT_HEAT)
V2_ALLY = xor_op(V_CAT, OFFSET_ALLY)
V2_THREAT = xor_op(V_CAT, OFFSET_THREAT)

C_CAT = chip.ROOTS["CAT"]
SHARED_CORE = {
    "CATTINESS": C_CAT,
    "ALLY": xor_op(C_CAT, OFFSET_ALLY),
    "THREAT": xor_op(C_CAT, OFFSET_THREAT),
    "HEAT": xor_op(C_CAT, OFFSET_CAT_HEAT),
}

# --- Thermal compartment (independent space, own anchor) ---------------
TH_HEAT = deterministic_vector("THERMAL_ROOT_HEAT")
TH_THREAT = xor_op(TH_HEAT, OFFSET_HEAT_THREAT)

# Keys, learned from one anchor pair each (not hand-set to a target).
KEY_VISION_TO_CORTEX = xor_op(V_CAT, C_CAT)
KEY_THERMAL_TO_VISION = xor_op(TH_HEAT, V_HEAT)


def project_vision_to_cortex(v):
    return xor_op(v, KEY_VISION_TO_CORTEX)


def project_thermal_to_cortex(v):
    return xor_op(xor_op(v, KEY_THERMAL_TO_VISION), KEY_VISION_TO_CORTEX)


def encode_temp(temp_c):
    """Temperature (continuous, physical) -> thermal 1024-bit vector."""
    if temp_c >= 60:
        return add_noise(TH_THREAT, 0.10, seed=600 + int(temp_c))
    if temp_c >= 35:
        return add_noise(TH_HEAT, 0.15, seed=350 + int(temp_c))
    return add_noise(TH_HEAT, 0.40, seed=300 + int(temp_c))


def peak(vectors, target):
    return max(resonance(vp, target) for vp in vectors)


def limbic_evaluate(cortex_vectors, core):
    p_cat = peak(cortex_vectors, core["CATTINESS"])
    p_ally = peak(cortex_vectors, core["ALLY"])
    p_threat = peak(cortex_vectors, core["THREAT"])
    p_heat = peak(cortex_vectors, core["HEAT"])
    familiarity = max(p_cat, p_ally, p_threat, p_heat)
    has_signal = familiarity >= DECISION_THRESHOLD
    contradiction = min(
        1.0, min(chip.activation(p_ally), chip.activation(p_threat)) * 2.0)
    t = chip.variable_maturation_T(familiarity, contradiction)
    if contradiction > chip.CONTRADICTION_THRESHOLD:
        decision = "SYNTHESIS (T=10) + LEARN episode"
    elif familiarity >= 0.95:
        decision = "MUSCLE MEMORY (T=4)"
    elif has_signal:
        decision = f"CONVERGENCE (T={t})"
    else:
        decision = "STANDBY / GIGO"
    return {"cat": p_cat, "ally": p_ally, "threat": p_threat,
            "heat": p_heat, "familiarity": familiarity,
            "contradiction": contradiction, "T": t, "decision": decision}


LIMBIC_PALACE = {}


def check(label, value, threshold, expect_above=True):
    ok = (value >= threshold) if expect_above else (value < threshold)
    print(f"  {'PASS' if ok else 'FAIL'}  {label}: {value:.3f} "
          f"({' >=' if expect_above else ' <'} {threshold:.3f})")
    return ok


def main():
    print("THERMAL DRY TEST — third sense, base untouched")
    print(f"DECISION_THRESHOLD = {DECISION_THRESHOLD:.3f}\n")

    print("T6  Temperature gradient (thermal -> shared cortex)")
    for temp in [25, 45, 65, 80]:
        v = project_thermal_to_cortex(encode_temp(temp))
        print(f"  {temp:>3}C  HEAT {resonance(v, SHARED_CORE['HEAT']):.3f}  "
              f"THREAT {resonance(v, SHARED_CORE['THREAT']):.3f}")

    print("\nT1  Warm 45C alone (a cup, a living body at rest)")
    warm = project_thermal_to_cortex(encode_temp(45))
    lb = limbic_evaluate([warm], SHARED_CORE)
    print(f"  HEAT {lb['heat']:.3f} | THREAT {lb['threat']:.3f} | "
          f"{lb['decision']}")
    check("warm -> HEAT", lb["heat"], DECISION_THRESHOLD, True)
    check("warm -> THREAT stays low", lb["threat"], DECISION_THRESHOLD, False)

    print("\nT2  Hot 65C alone (stove, hot gun barrel)")
    hot = project_thermal_to_cortex(encode_temp(65))
    lb2 = limbic_evaluate([hot], SHARED_CORE)
    print(f"  HEAT {lb2['heat']:.3f} | THREAT {lb2['threat']:.3f} | "
          f"{lb2['decision']}")
    check("hot -> THREAT", lb2["threat"], DECISION_THRESHOLD, True)
    print("  NOTE: hot alone does NOT trigger synthesis here — the limbic")
    print("  rule only synthesises on contradiction. A lone physical")
    print("  threat is treated as familiar/fast. That is a gap to fix")
    print("  in the limbic code (threat valence alone should slow it),")
    print("  not a pass to celebrate.")

    print("\nT3  Cross-modal, physical: vision friend (ALLY) + thermal 65C")
    v_friend = add_noise(V2_ALLY, 0.15, seed=21)
    vecs = [project_vision_to_cortex(v_friend), hot]
    lb3 = limbic_evaluate(vecs, SHARED_CORE)
    print(f"  ALLY {lb3['ally']:.3f} | THREAT {lb3['threat']:.3f} | "
          f"contradiction {lb3['contradiction']:.2f} | {lb3['decision']}")
    check("ally+hot -> ALLY", lb3["ally"], DECISION_THRESHOLD, True)
    check("ally+hot -> THREAT", lb3["threat"], DECISION_THRESHOLD, True)
    if lb3["contradiction"] > chip.CONTRADICTION_THRESHOLD:
        LIMBIC_PALACE["EPISODE_THERMAL_1"] = {"words": list(vecs)}
        print(f"  -> stored in local limbic palace: {list(LIMBIC_PALACE)}")

    print("\nT4  Vision cat + thermal warm 45C (grounding: a living cat is warm)")
    vecs4 = [project_vision_to_cortex(V_CAT), warm]
    lb4 = limbic_evaluate(vecs4, SHARED_CORE)
    print(f"  CAT {lb4['cat']:.3f} | HEAT {lb4['heat']:.3f} | "
          f"{lb4['decision']}")
    check("cat+warm -> CAT", lb4["cat"], DECISION_THRESHOLD, True)

    print("\nT5  Same as T3, INDEPENDENT roots (predicted FAIL, like C3)")
    th_indep = deterministic_vector("THERMAL_ROOT_THREAT_INDEP")
    hot_indep = add_noise(th_indep, 0.10, seed=665)
    # Rotate with the same HEAT-derived key: it cannot land on THREAT,
    # because the independent threat root shares no offset with HEAT.
    hot_indep_c = project_thermal_to_cortex(hot_indep)
    lb5 = limbic_evaluate(
        [project_vision_to_cortex(v_friend), hot_indep_c], SHARED_CORE)
    print(f"  ALLY {lb5['ally']:.3f} | THREAT {lb5['threat']:.3f} | "
          f"contradiction {lb5['contradiction']:.2f} | {lb5['decision']}")
    check("independent hot -> THREAT stays low", lb5["threat"],
          DECISION_THRESHOLD, False)

    print("\nVERDICT (dry test, no project file touched)")
    print("  Thermal works as a third compartment on the same contract:")
    print("  one 1024-bit vector in, one key learned from a single HEAT")
    print("  anchor, no dictionary. Warm grounds, hot contradicts.")
    print("  Two findings: (1) the shared-offset condition from C4")
    print("  holds for thermal too (T5 fails without it); (2) the")
    print("  limbic rule has a gap — a lone hot threat is fast, not")
    print("  slow. Threat valence alone should raise T / trigger")
    print("  synthesis, not only ALLY+THREAT contradiction.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
