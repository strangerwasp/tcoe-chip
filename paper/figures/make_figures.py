"""Generate the three PAPER.md figures from the exact table numbers.

Fig 1: mode signatures (Table 1) — h vs h1 and h vs sig for modes A, B, C.
Fig 2: noise curve (Table 3) — final diff vs noise rate for modes A and C.
Fig 3: field-10 decomposition (Table 6) — shared-positive retention by
variant (standard / anchor-only / origin-only / neither) for OR and MAJ00.
"""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = os.path.expanduser("~/workspace/goals/tcoe-autonomous-chip/files/paper/figures")
os.makedirs(OUT, exist_ok=True)

plt.rcParams.update({
    "font.size": 11,
    "axes.titlesize": 12,
    "axes.labelsize": 11,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.grid": True,
    "grid.color": "#e0e0e0",
    "grid.linewidth": 0.7,
    "figure.dpi": 300,
})

INDIGO = "#3b4a8f"
ORANGE = "#c96a2b"
GRAY = "#7a7a7a"

# --- Fig 1: mode signatures (Table 1) ---
modes = ["A\nself-referential", "B\nlemma perseverance", "C\nexplicit composition"]
h_vs_h1 = [0.698, 0.881, 0.781]
h_vs_sig = [0.579, 0.746, 0.747]
x = np.arange(len(modes))
w = 0.36
fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.bar(x - w / 2, h_vs_h1, w, label="h vs h1 (lemma)", color=INDIGO)
ax.bar(x + w / 2, h_vs_sig, w, label="h vs sig (input)", color=ORANGE)
ax.axhline(0.578, color=GRAY, linestyle="--", linewidth=1.1, label="decision threshold 0.578")
for xi, v in zip(x - w / 2, h_vs_h1):
    ax.text(xi, v + 0.02, f"{v:.3f}", ha="center", va="bottom", fontsize=10)
for xi, v in zip(x + w / 2, h_vs_sig):
    ax.text(xi, v + 0.02, f"{v:.3f}", ha="center", va="bottom", fontsize=10)
ax.set_xticks(x)
ax.set_xticklabels(modes)
ax.set_ylim(0, 1.05)
ax.set_ylabel("Plateau resonance (depths 11–20)")
ax.set_title("Figure 1 — Mode signatures (Table 1)")
ax.legend(frameon=False, loc="lower right")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig1_mode_signatures.png"))
plt.close(fig)

# --- Fig 2: noise curve (Table 3) ---
noise = [5, 15, 30, 45]
diff_a = [0.052, 0.071, 0.094, 0.099]
diff_c = [0.042, 0.111, 0.185, 0.255]
fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.plot(noise, diff_a, marker="o", color=INDIGO, label="Mode A (self-referential)")
ax.plot(noise, diff_c, marker="s", color=ORANGE, label="Mode C (explicit composition)")
for xi, v in zip(noise, diff_a):
    ax.text(xi, v + 0.012, f"{v:.3f}", ha="center", va="bottom", fontsize=10)
for xi, v in zip(noise, diff_c):
    if xi == 5:  # keep the two 5% labels from colliding
        ax.text(xi, v - 0.012, f"{v:.3f}", ha="center", va="top", fontsize=10)
    else:
        ax.text(xi, v + 0.012, f"{v:.3f}", ha="center", va="bottom", fontsize=10)
ax.set_xticks(noise)
ax.set_xticklabels(["5%", "15%", "30%", "45%"])
ax.set_xlabel("Noise rate")
ax.set_ylabel("Final diff = 1 − resonance (clean vs noised)")
ax.set_ylim(0, 0.30)
ax.set_title("Figure 2 — Noise response (Table 3)")
ax.legend(frameon=False, loc="upper left")
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig2_noise_curve.png"))
plt.close(fig)

# --- Fig 3: field-10 decomposition (Table 6) ---
variants = ["Standard", "Anchor-only", "Origin-only", "Neither"]
or_shared = [1.000, 1.000, 1.000, 0.568]
maj_shared = [0.886, 0.786, 1.000, 0.550]
x = np.arange(len(variants))
fig, ax = plt.subplots(figsize=(7.2, 4.2))
ax.bar(x - w / 2, or_shared, w, label="OR", color=INDIGO)
ax.bar(x + w / 2, maj_shared, w, label="MAJ00", color=ORANGE)
for xi, v in zip(x - w / 2, or_shared):
    ax.text(xi, v + 0.02, f"{v:.3f}", ha="center", va="bottom", fontsize=10)
for xi, v in zip(x + w / 2, maj_shared):
    ax.text(xi, v + 0.02, f"{v:.3f}", ha="center", va="bottom", fontsize=10)
ax.set_xticks(x)
ax.set_xticklabels(variants)
ax.set_ylim(0, 1.15)
ax.set_ylabel("Shared-positive retention")
ax.set_title("Figure 3 — Field-10 decomposition: the shared-bit lock (Table 6)")
ax.legend(frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.12), ncol=2)
fig.tight_layout()
fig.savefig(os.path.join(OUT, "fig3_field10_decomposition.png"))
plt.close(fig)

print("figures written to", OUT)
for f in sorted(os.listdir(OUT)):
    print(f, os.path.getsize(os.path.join(OUT, f)), "bytes")
