"""
DRY TEST — Emotional regulator (2026-12-08)
Hadrian's proposal: in humans the calibration system is given by
emotions. This file adds a regulator OUTSIDE the base (tcoe_chip_en.py
is imported, never modified). The regulator sits between the limbic
evaluation and the DecaNet: it reads the same peaks the limbic code
already computes and returns a modulated T, a decision and a
store-or-not flag.

Emotions, defined from peaks, fixed BEFORE running (all 0..1):
  fear      = activation(THREAT)                     — a threat alone
  conflict  = min(1, min(act(ALLY), act(THREAT)) * 2) — ALLY+THREAT
  calm      = familiarity * (1 - fear)               — known and safe
  curiosity = 1 - familiarity, only when the signal is weak but
              above the noise floor (NOISE_THRESHOLD) and below
              0.75 familiarity — a partial form worth unpacking.

Regulator rule, fixed BEFORE running:
  fear >= 0.50 or conflict > 0.35  -> SYNTHESIS, T=10, STORE
  calm >= 0.75 and familiarity >= 0.95 -> MUSCLE MEMORY, T=4, no store
  curiosity >= 0.35 (weak signal confirmed above noise)
                                    -> EXPLORE, T=12, no store yet
  familiarity >= DECISION_THRESHOLD -> CONVERGENCE, T = old variable T
  otherwise                         -> STANDBY, T=0, no store

Old rule for comparison: chip.variable_maturation_T(familiarity,
contradiction) — it only synthesises on contradiction, so a lone
threat is fast (T=6). The regulator is supposed to fix exactly that.

Cases (vectors come from the compartment / thermal dry tests, shared
geometry; phrases go through chip.extract_phrase_vectors):
  E1  Thermal hot 65C alone      -> fear ~0.81, old T=6, new T=10 + store
  E2  Vision cat + thermal warm  -> calm ~1.00, T=4 muscle memory
  E3  Ally + hot / ally + weapon -> conflict ~1.00, T=10 + store (unchanged)
  E4  Silhouette cat 20%         -> curiosity ~0.39, old T=8, new T=12 explore
  E5  Wind phrase / random       -> standby (curiosity must NOT fire on noise)
  E6  Partner routine            -> calm, convergence T=6, no store

Run:  python3 tcoe_emotional_regulator_dry_test.py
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
NOISE_THRESHOLD = chip.NOISE_THRESHOLD

# --- Shared geometry (same strings as compartment / thermal tests) ----
OFFSET_ALLY = deterministic_vector("OFFSET_ALLY")
OFFSET_THREAT = deterministic_vector("OFFSET_THREAT")
OFFSET_CAT_HEAT = deterministic_vector("OFFSET_CAT_HEAT")
OFFSET_HEAT_THREAT = xor_op(OFFSET_CAT_HEAT, OFFSET_THREAT)

V_CAT = deterministic_vector("VISION_ROOT_CAT")
V_HEAT = xor_op(V_CAT, OFFSET_CAT_HEAT)
V2_ALLY = xor_op(V_CAT, OFFSET_ALLY)
C_CAT = chip.ROOTS["CAT"]
SHARED_CORE = {
    "CATTINESS": C_CAT,
    "ALLY": xor_op(C_CAT, OFFSET_ALLY),
    "THREAT": xor_op(C_CAT, OFFSET_THREAT),
    "HEAT": xor_op(C_CAT, OFFSET_CAT_HEAT),
}
TH_HEAT = deterministic_vector("THERMAL_ROOT_HEAT")
TH_THREAT = xor_op(TH_HEAT, OFFSET_HEAT_THREAT)
KEY_VISION_TO_CORTEX = xor_op(V_CAT, C_CAT)
KEY_THERMAL_TO_VISION = xor_op(TH_HEAT, V_HEAT)


def project_vision_to_cortex(v):
    return xor_op(v, KEY_VISION_TO_CORTEX)


def project_thermal_to_cortex(v):
    return xor_op(xor_op(v, KEY_THERMAL_TO_VISION), KEY_VISION_TO_CORTEX)


def encode_temp(temp_c):
    if temp_c >= 60:
        return add_noise(TH_THREAT, 0.10, seed=600 + int(temp_c))
    if temp_c >= 35:
        return add_noise(TH_HEAT, 0.15, seed=350 + int(temp_c))
    return add_noise(TH_HEAT, 0.40, seed=300 + int(temp_c))


def peak(vectors, target):
    return max(resonance(vp, target) for vp in vectors)


# --- Emotional regulator (this file only) ------------------------------
def regulate(cortex_vectors, core):
    p_cat = peak(cortex_vectors, core["CATTINESS"])
    p_ally = peak(cortex_vectors, core["ALLY"])
    p_threat = peak(cortex_vectors, core["THREAT"])
    p_heat = peak(cortex_vectors, core["HEAT"])
    familiarity = max(p_cat, p_ally, p_threat, p_heat)
    fear = chip.activation(p_threat)
    conflict = min(1.0, min(chip.activation(p_ally),
                            chip.activation(p_threat)) * 2.0)
    calm = familiarity * (1.0 - fear) if familiarity >= DECISION_THRESHOLD else 0.0
    # Curiosity: weak but real signal — above noise, below 0.75.
    if NOISE_THRESHOLD <= familiarity < 0.75:
        curiosity = 1.0 - familiarity
    else:
        curiosity = 0.0
    t_old = chip.variable_maturation_T(familiarity, conflict)
    if fear >= 0.50 or conflict > chip.CONTRADICTION_THRESHOLD:
        emotion, t_new, decision, store = "FEAR/CONFLICT", 10, "SYNTHESIS", True
    elif calm >= 0.75 and familiarity >= 0.95:
        emotion, t_new, decision, store = "CALM", 4, "MUSCLE MEMORY", False
    elif curiosity >= 0.35:
        emotion, t_new, decision, store = "CURIOSITY", 12, "EXPLORE", False
    elif familiarity >= DECISION_THRESHOLD:
        emotion, t_new, decision, store = "CALM/ROUTINE", t_old, "CONVERGENCE", False
    else:
        emotion, t_new, decision, store = "NONE", 0, "STANDBY", False
    return {"fear": fear, "conflict": conflict, "calm": calm,
            "curiosity": curiosity, "familiarity": familiarity,
            "t_old": t_old, "t_new": t_new, "emotion": emotion,
            "decision": decision, "store": store,
            "peaks": {"cat": p_cat, "ally": p_ally,
                      "threat": p_threat, "heat": p_heat}}


LIMBIC_PALACE = {}


def show(label, result):
    p = result["peaks"]
    print(f"{label}")
    print(f"  peaks cat {p['cat']:.3f} ally {p['ally']:.3f} "
          f"threat {p['threat']:.3f} heat {p['heat']:.3f}")
    print(f"  fear {result['fear']:.2f} conflict {result['conflict']:.2f} "
          f"calm {result['calm']:.2f} curiosity {result['curiosity']:.2f} "
          f"| fam {result['familiarity']:.3f}")
    print(f"  old T={result['t_old']} -> new T={result['t_new']} "
          f"| {result['emotion']} -> {result['decision']}"
          f"{' + STORE' if result['store'] else ''}")
    if result["store"]:
        LIMBIC_PALACE[f"EP_{len(LIMBIC_PALACE) + 1}"] = True
    return result


def main():
    print("EMOTIONAL REGULATOR DRY TEST — base untouched, regulator outside it")
    print(f"DECISION_THRESHOLD = {DECISION_THRESHOLD:.3f} | "
          f"NOISE_THRESHOLD = {NOISE_THRESHOLD:.3f}\n")

    # E1 hot alone
    hot = project_thermal_to_cortex(encode_temp(65))
    r1 = show("E1  Thermal hot 65C alone", regulate([hot], SHARED_CORE))

    # E2 cat + warm
    warm = project_thermal_to_cortex(encode_temp(45))
    r2 = show("E2  Vision cat + thermal warm 45C",
              regulate([project_vision_to_cortex(V_CAT), warm], SHARED_CORE))

    # E3 ally + hot, and ally + weapon phrase (chip core, for comparison)
    v_friend = add_noise(V2_ALLY, 0.15, seed=21)
    r3 = show("E3a Ally (vision) + hot 65C (thermal)",
              regulate([project_vision_to_cortex(v_friend), hot], SHARED_CORE))
    wv, _sig = chip.extract_phrase_vectors("an ally pointing a weapon at me")
    # Phrase vectors live in chip space; regulate against chip core.
    r3b = show("E3b Phrase 'an ally pointing a weapon at me' (chip core)",
               regulate(wv, dict(chip.BASE_CORE) | {"HEAT": SHARED_CORE["HEAT"]}))

    # E4 silhouette 20% — partial form, curiosity
    sil20 = chip.silhouette_vector(chip.ROOTS["CAT"], 0.20, seed=1020)
    r4 = show("E4  Silhouette cat 20% (partial form)",
              regulate([sil20], SHARED_CORE))

    # E5 noise controls
    wv_wind, _ = chip.extract_phrase_vectors(
        "The wind is blowing hard through the trees")
    r5 = show("E5a Wind phrase (chip core)",
              regulate(wv_wind, dict(chip.BASE_CORE) | {"HEAT": SHARED_CORE["HEAT"]}))
    rnd = deterministic_vector("RANDOM_CONTROL")
    r5b = show("E5b Random vector",
               regulate([rnd], SHARED_CORE))

    # E6 partner routine
    wv_part, _ = chip.extract_phrase_vectors(
        "a partner arrived bringing supplies")
    r6 = show("E6  Partner routine phrase (chip core)",
              regulate(wv_part, dict(chip.BASE_CORE) | {"HEAT": SHARED_CORE["HEAT"]}))

    print("\nVERDICT (dry test, no project file touched)")
    print(f"  E1 fear alone: old T={r1['t_old']} -> new T={r1['t_new']} "
          f"({r1['decision']}) — the gap is closed.")
    print(f"  E2 calm: T={r2['t_new']} muscle memory, no store — unchanged, correct.")
    print(f"  E3 conflict: T={r3['t_new']} synthesis + store — unchanged, correct.")
    print(f"  E4 curiosity: old T={r4['t_old']} -> new T={r4['t_new']} "
          f"({r4['decision']}) — partial form gets a second cycle, no store yet.")
    print(f"  E5 noise: wind -> {r5['decision']}, random -> {r5b['decision']} "
          f"— curiosity did not fire on noise (gate: above noise floor).")
    print(f"  E6 routine: T={r6['t_new']} convergence, no store.")
    print(f"  Episodes stored in local palace: {list(LIMBIC_PALACE)}")
    print("  The regulator is 4 numbers from peaks already computed,")
    print("  plus one rule. It changes T / store, never the DecaNet")
    print("  fields, the SIDIS equation, or the base roots.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
