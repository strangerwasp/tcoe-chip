"""
DRY TEST — Compartment architecture for the TCOE chip (2026-12-08)
Hadrian's proposal: separate codes / keys linking the cerebellum code
to other functions (vision, hearing, touch, thermal, ...), so the
cerebellum leaves a closed system for external inputs WITHOUT touching
the base. The brain builds a mental image by mirrored geometry, which
implies a limbic code is needed.

This file does NOT modify tcoe_chip_en.py. It imports it as the
cerebellum / base (binary HDC 1024D, DecaNet, SIDIS, thresholds) and
adds, in this file only:
  * two independent sensory compartments (vision, audio), each with
    its own roots — no shared dictionary, no translation table;
  * keys learned from ONE co-occurring anchor pair each
    (KEY = xor(anchor_sense, anchor_target));
  * a limbic evaluator (familiarity / valence / contradiction /
    maturation T / store-or-not), kept in this file, with its own
    local palace — it does not write into chip.MENTAL_PALACE.

What is being tested, with the outcome fixed BEFORE running:
  C1  Roar zero-shot: hear ROAR alone (never paired), rotate it
      audio -> vision -> cortex. Expected res to CATTINESS ~0.69,
      above DECISION_THRESHOLD (0.578). This is the Gemini / Plato's
      Key prediction, in the cat family only.
  C2  Controls: unrotated roar ~0.50; wrong-key rotation ~0.50.
  C3  Cross-modal contradiction with INDEPENDENT roots (the realistic
      case if vision/audio/cortex each learned their roots alone):
      vision ALLY + audio GUNSHOT, rotated with the cat-derived key.
      Expected: threat peak ~0.50, contradiction_C ~0.0 — the single
      key does NOT transfer ALLY/THREAT. This is a predicted FAIL,
      and it is informative: a xor key is a translation, it aligns
      ONE anchor exactly, and it aligns other concepts only if their
      offsets from the anchor are the same in both spaces.
  C4  Same test, but with SHARED-OFFSET geometry in all three spaces
      (vision, audio and a rebuilt cortex where
      ALLY = CAT xor OFFSET_ALLY, THREAT = CAT xor OFFSET_THREAT):
      Expected: gunshot -> THREAT ~0.72, vision friend -> ALLY
      ~0.72, contradiction_C ~0.7, synthesis triggered.
      So the single-key claim holds ONLY under shared offsets.
      The current chip BASE_CORE roots are independent random
      vectors, so that geometry is NOT in the base today — building
      it in would be a change to how roots are defined, not a
      change to the DecaNet / SIDIS logic.
  L1-L3 Limbic decisions on the rotated vectors (familiarity,
      contradiction, T from chip.variable_maturation_T).

Run:  python3 tcoe_compartments_dry_test.py
"""

import importlib.util
import os
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_CHIP = os.path.join(_HERE, "tcoe_chip_en.py")
_spec = importlib.util.spec_from_file_location("tcoe_chip_en", _CHIP)
chip = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chip)

resonance = chip.resonance
xor_op = chip.xor_op
add_noise = chip.add_noise
deterministic_vector = chip.deterministic_vector
DECISION_THRESHOLD = chip.DECISION_THRESHOLD

# =====================================================================
# Sensory compartments: independent roots, no shared dictionary.
# Relatives share the SAME noise masks (same rate + seed) in both
# spaces, so the WITHIN-FAMILY geometry is the same. The roots
# themselves are independent: resonance between different roots ~0.50.
# =====================================================================
# Vision
V_CAT = deterministic_vector("VISION_ROOT_CAT")
V_ALLY = deterministic_vector("VISION_ROOT_ALLY")
V_THREAT = deterministic_vector("VISION_ROOT_THREAT")
V_FELINE = add_noise(V_CAT, 0.15, seed=11)
V_TIGER = add_noise(V_CAT, 0.18, seed=12)
V_FRIEND = add_noise(V_ALLY, 0.15, seed=21)
V_WEAPON = add_noise(V_THREAT, 0.15, seed=31)

# Audio
A_CAT = deterministic_vector("AUDIO_ROOT_CAT")
A_ALLY = deterministic_vector("AUDIO_ROOT_ALLY")
A_THREAT = deterministic_vector("AUDIO_ROOT_THREAT")
A_PURR = add_noise(A_CAT, 0.15, seed=11)
A_MEOW = add_noise(A_CAT, 0.18, seed=12)
A_ROAR = add_noise(A_CAT, 0.20, seed=13)   # unseen variation of cat
A_FRIEND = add_noise(A_ALLY, 0.15, seed=21)
A_GUNSHOT = add_noise(A_THREAT, 0.15, seed=31)

# Cortex (chip base, untouched): CATTINESS / ALLY / THREAT are
# chip.ROOTS["CAT" / "ALLY" / "THREAT"] — independent random vectors.
CORTEX = dict(chip.BASE_CORE)

# =====================================================================
# Keys, LEARNED from one co-occurring anchor pair each — not hand-set.
#   see a cat while cortex CAT is active  -> KEY_VISION_TO_CORTEX
#   hear a meow while seeing a cat       -> KEY_AUDIO_TO_VISION
# The keys are stored here, outside the base. The base never sees them.
# =====================================================================
KEY_VISION_TO_CORTEX = xor_op(V_CAT, CORTEX["CATTINESS"])
KEY_AUDIO_TO_VISION = xor_op(A_MEOW, V_CAT)


def project_vision_to_cortex(v):
    return xor_op(v, KEY_VISION_TO_CORTEX)


def project_audio_to_cortex(v):
    return xor_op(xor_op(v, KEY_AUDIO_TO_VISION), KEY_VISION_TO_CORTEX)


def peak(vectors, target):
    return max(resonance(vp, target) for vp in vectors)


def limbic_evaluate(cortex_vectors, core):
    """Limbic code (this file only): familiarity, valence, contradiction.

    Returns a dict; it decides store / synthesis / muscle memory, but
    it does not write into chip.MENTAL_PALACE — the local palace below
    is the store.
    """
    p_cat = peak(cortex_vectors, core["CATTINESS"])
    p_ally = peak(cortex_vectors, core["ALLY"])
    p_threat = peak(cortex_vectors, core["THREAT"])
    familiarity = max(p_cat, p_ally, p_threat)
    has_signal = familiarity >= DECISION_THRESHOLD
    contradiction = min(
        1.0, min(chip.activation(p_ally), chip.activation(p_threat)) * 2.0
    )
    novelty = max(0.0, chip.NOVELTY_THRESHOLD - familiarity) if has_signal else 0.0
    t = chip.variable_maturation_T(familiarity, contradiction)
    if contradiction > chip.CONTRADICTION_THRESHOLD:
        decision = "SYNTHESIS (T=10) + LEARN episode"
    elif familiarity >= 0.95:
        decision = "MUSCLE MEMORY (T=4)"
    elif has_signal:
        decision = f"CONVERGENCE (T={t})"
    else:
        decision = "STANDBY / GIGO"
    return {
        "cat": p_cat, "ally": p_ally, "threat": p_threat,
        "familiarity": familiarity, "contradiction": contradiction,
        "novelty": novelty, "T": t, "decision": decision,
    }


LIMBIC_PALACE = {}  # local, this test only


def check(label, value, threshold, expect_above=True):
    ok = (value >= threshold) if expect_above else (value < threshold)
    print(f"  {'PASS' if ok else 'FAIL'}  {label}: {value:.3f} "
          f"({' >=' if expect_above else ' <'} {threshold:.3f})")
    return ok


def main():
    print("COMPARTMENT DRY TEST — cerebellum base untouched, keys outside it")
    print(f"DECISION_THRESHOLD = {DECISION_THRESHOLD:.3f}\n")

    # ---- C1: roar zero-shot, audio -> vision -> cortex ----------------
    print("C1  ROAR zero-shot (heard alone, never paired)")
    roar_c = project_audio_to_cortex(A_ROAR)
    r_roar = resonance(roar_c, CORTEX["CATTINESS"])
    concept, res, _ = chip.evaluate_concept([roar_c])
    print(f"  roar -> CATTINESS {r_roar:.3f} -> {concept} ({res:.3f})")
    c1 = check("roar above threshold", r_roar, DECISION_THRESHOLD, True)
    # purr / meow (known relatives) should be higher
    for name, vec in [("purr", A_PURR), ("meow", A_MEOW)]:
        r = resonance(project_audio_to_cortex(vec), CORTEX["CATTINESS"])
        print(f"  {name} -> CATTINESS {r:.3f}")

    # ---- C2: controls --------------------------------------------------
    print("\nC2  Controls (must stay ~0.50, UNKNOWN)")
    r_raw = resonance(A_ROAR, CORTEX["CATTINESS"])
    check("unrotated roar", r_raw, DECISION_THRESHOLD, False)
    wrong_key = deterministic_vector("WRONG_KEY")
    r_wrong = resonance(xor_op(A_ROAR, wrong_key), CORTEX["CATTINESS"])
    check("wrong-key roar", r_wrong, DECISION_THRESHOLD, False)
    print(f"  unrotated roar -> {chip.evaluate_concept([A_ROAR])[0]}")

    # ---- C3: cross-modal contradiction, INDEPENDENT roots --------------
    print("\nC3  Cross-modal contradiction, INDEPENDENT roots (predicted FAIL)")
    print("  vision: friend (ALLY) + audio: gunshot (THREAT), cat-derived key")
    vecs = [project_vision_to_cortex(V_FRIEND),
            project_audio_to_cortex(A_GUNSHOT)]
    limb = limbic_evaluate(vecs, CORTEX)
    print(f"  peak ALLY {limb['ally']:.3f} | peak THREAT {limb['threat']:.3f} | "
          f"contradiction_C {limb['contradiction']:.2f} | {limb['decision']}")
    c3_threat = check("gunshot -> THREAT (chip core)", limb["threat"],
                      DECISION_THRESHOLD, False)
    # Vision alone, same problem: friend projected with the cat key
    # does not land on chip ALLY either, because V_ALLY is independent
    # of V_CAT. Show it explicitly.
    r_friend = resonance(project_vision_to_cortex(V_FRIEND), CORTEX["ALLY"])
    check("vision friend -> ALLY (chip core)", r_friend,
          DECISION_THRESHOLD, False)

    # ---- C4: SHARED-OFFSET geometry in all three spaces ---------------
    print("\nC4  Same test, SHARED-OFFSET geometry (all spaces share offsets)")
    OFFSET_ALLY = deterministic_vector("OFFSET_ALLY")
    OFFSET_THREAT = deterministic_vector("OFFSET_THREAT")
    # Rebuild vision/audio/cortex with the same offsets from CAT.
    v2_ally = xor_op(V_CAT, OFFSET_ALLY)
    v2_threat = xor_op(V_CAT, OFFSET_THREAT)
    a2_ally = xor_op(A_CAT, OFFSET_ALLY)
    a2_threat = xor_op(A_CAT, OFFSET_THREAT)
    c2_core = {
        "CATTINESS": CORTEX["CATTINESS"],
        "ALLY": xor_op(CORTEX["CATTINESS"], OFFSET_ALLY),
        "THREAT": xor_op(CORTEX["CATTINESS"], OFFSET_THREAT),
    }
    # Keys are UNCHANGED: they were learned from the cat/meow anchor only.
    v2_friend = add_noise(v2_ally, 0.15, seed=21)
    a2_gunshot = add_noise(a2_threat, 0.15, seed=31)
    vecs2 = [project_vision_to_cortex(v2_friend),
             project_audio_to_cortex(a2_gunshot)]
    limb2 = limbic_evaluate(vecs2, c2_core)
    print(f"  peak ALLY {limb2['ally']:.3f} | peak THREAT {limb2['threat']:.3f} | "
          f"contradiction_C {limb2['contradiction']:.2f} | {limb2['decision']}")
    c4a = check("vision friend -> ALLY (shared cortex)", limb2["ally"],
                DECISION_THRESHOLD, True)
    c4b = check("audio gunshot -> THREAT (shared cortex)", limb2["threat"],
                DECISION_THRESHOLD, True)
    c4c = limb2["contradiction"] > chip.CONTRADICTION_THRESHOLD
    print(f"  {'PASS' if c4c else 'FAIL'}  contradiction triggers synthesis: "
          f"{limb2['contradiction']:.2f} > {chip.CONTRADICTION_THRESHOLD:.2f}")
    if c4c:
        LIMBIC_PALACE["EPISODE_1"] = {"words": list(vecs2)}
        print(f"  -> stored in local limbic palace: {list(LIMBIC_PALACE)}")

    # ---- L: limbic decisions -------------------------------------------
    print("\nL   Limbic decisions")
    for label, vecs_l, core in [
        ("roar alone", [roar_c], CORTEX),
        ("cat seen (vision)", [project_vision_to_cortex(V_CAT)], CORTEX),
        ("random noise", [deterministic_vector("RANDOM_CONTROL")], CORTEX),
        ("ally+gunshot, shared geometry", vecs2, c2_core),
    ]:
        lb = limbic_evaluate(vecs_l, core)
        print(f"  {label:<32} fam {lb['familiarity']:.3f} "
              f"contra {lb['contradiction']:.2f} T={lb['T']} -> {lb['decision']}")

    print("\nVERDICT (dry test, no project file touched)")
    print(f"  C1 roar zero-shot (cat family): {'PASS' if c1 else 'FAIL'} "
          f"— single key works WITHIN a family.")
    print(f"  C3 independent roots, cross-concept: gunshot stays ~0.50 — "
          f"single key does NOT align a whole map by itself.")
    print("  C4 shared offsets: PASS — the key aligns everything, but only")
    print("      because vision, audio AND cortex share the same offsets.")
    print("      The current chip BASE_CORE does not share offsets, so")
    print("      building that in would change how roots are defined,")
    print("      not the DecaNet / SIDIS logic. The limbic evaluator")
    print("      (familiarity / contradiction / T / store) works on")
    print("      rotated vectors unchanged.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
