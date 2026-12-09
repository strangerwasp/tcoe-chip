"""
DRY TEST v2 — Silhouette T recalibration (DeepSeek points, 2026-12-08)
Base untouched: imports tcoe_chip_en.py, installs the 4 benchmark
roots in memory only. Supersedes v1 (single seed, undefined "clear
margin", no energy weighting).

Question: variable_maturation_T gives T=6 for familiarity 0.75-0.76
(silhouette 50%), but fixed T=10 was slightly better in B3 on INPUT
fidelity (MUSIC 0.858 vs 0.841, DOOR 0.846 vs 0.833). DeepSeek
suggested familiarity 0.70-0.80 -> T=8. Is T=8 actually better?

Method, fixed BEFORE running (v2 changes vs v1):
  * 3 seeds per case (v1 used 1). For 1024-bit vectors the std of a
    random resonance is ~0.0156, so a 0.01 gap between T=6 and T=8
    can be noise. Report mean +- std over seeds.
  * "Clear margin" is now DEFINED: T=8 beats T=6 by >= 0.02 in mean
    root fidelity, in at least 5/20 cases, AND res(T=8) >= threshold
    in every case. Otherwise the band is not worth applying.
  * Cases with fam < DECISION_THRESHOLD are marked BELOW-THRESHOLD
    and excluded from the best-T count: a below-threshold input is
    noise, its "best T" is not significant.
  * Energy is in the verdict: T=8 costs 32u vs T=6 24u (+8u per case).
  * Metric is ROOT fidelity (h_final vs clean root), the attractor
    the synthesis is supposed to converge to. v1 already showed
    T=4 wins all 20 on this metric; v2 checks whether that survives
    3 seeds, and whether T=8 is a real improvement over T=6.

Run:  python3 tcoe_silhouette_T_dry_test.py
"""

import importlib.util
import os
import statistics
import sys

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location(
    "tcoe_chip_en", os.path.join(_HERE, "tcoe_chip_en.py"))
chip = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(chip)

ROOTS = {
    "CAT": chip.ROOTS["CAT"],
    "LIGHT": chip.deterministic_vector("ROOT_LIGHT"),
    "HEAT": chip.deterministic_vector("ROOT_HEAT"),
    "MUSIC": chip.deterministic_vector("ROOT_MUSIC"),
    "DOOR": chip.deterministic_vector("ROOT_DOOR"),
}
SEEDS = [2000, 3000, 4000]
TS = [4, 6, 8, 10, 12]
MARGIN = 0.02


def main():
    print("SILHOUETTE T DRY TEST v2 — 3 seeds, margin >= 0.02, energy")
    print(f"THRESHOLD = {chip.DECISION_THRESHOLD:.3f}, "
          f"std of random resonance ~0.0156 (1024 bits)\n")
    print(f"{'Root':<6} {'Keep':>4} {'Fam':>5} {'T_rule':>6} "
          f"{'T4':>11} {'T6':>11} {'T8':>11} {'T10':>11} {'T12':>11}  Best")
    best_counts = {}
    t8_beats_t6 = 0
    t8_above_threshold = True
    n_valid = 0
    for name, root in ROOTS.items():
        for keep in [0.5, 0.4, 0.3, 0.2]:
            fams, res = [], {t: [] for t in TS}
            for seed in SEEDS:
                sil = chip.silhouette_vector(
                    root, keep, seed=seed + int(keep * 100))
                fams.append(chip.resonance(sil, root))
                for t in TS:
                    h, _, _ = chip.run_dialectic(sil, root, True, synthesis_step=t)
                    res[t].append(chip.resonance(h, root))
            fam = statistics.mean(fams)
            mean = {t: statistics.mean(res[t]) for t in TS}
            std = {t: statistics.stdev(res[t]) for t in TS}
            below = fam < chip.DECISION_THRESHOLD
            if below:
                print(f"{name:<6} {keep:>4.1f} {fam:>5.3f} "
                      f"BELOW-THRESHOLD — excluded from best-T count")
                continue
            n_valid += 1
            t_rule = chip.variable_maturation_T(fam, 0.0)
            best = max(mean, key=mean.get)
            best_counts[best] = best_counts.get(best, 0) + 1
            if mean[8] - mean[6] >= MARGIN:
                t8_beats_t6 += 1
            if mean[8] < chip.DECISION_THRESHOLD:
                t8_above_threshold = False
            cells = " ".join(f"{mean[t]:>5.3f}+-{std[t]:.3f}" for t in TS)
            print(f"{name:<6} {keep:>4.1f} {fam:>5.3f} {t_rule:>6} "
                  f"{cells}  T={best}")
    print(f"\nValid cases (fam >= threshold): {n_valid}/20")
    print(f"Best-T counts (mean over 3 seeds): {best_counts}")
    print(f"T=8 beats T=6 by >= {MARGIN} in {t8_beats_t6} case(s); "
          f"res(T=8) >= threshold in all cases: {t8_above_threshold}")
    print(f"Energy: T=6 = 24u, T=8 = 32u (+8u per case in the band)")
    print(f"Partner (fam 0.837, above the 0.70-0.80 band): "
          f"T={chip.variable_maturation_T(0.837, 0.0)} unchanged")
    apply = (t8_beats_t6 >= 5 and t8_above_threshold)
    print("\nVERDICT (dry test, no project file touched)")
    print(f"  Apply the 0.70-0.80 -> T=8 band? {'YES' if apply else 'NO'} "
          f"(rule: >= 5 cases with margin >= {MARGIN} AND all above "
          f"threshold). T=4's lead is reported, not applied: synthesis "
          f"after only fields 1-3 would skip most of the dialectic.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
