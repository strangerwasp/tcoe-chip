import hashlib
import math
import random
import unicodedata
from functools import lru_cache

# =====================================================================
# 0. STATISTICAL CONSTANTS
# =====================================================================
DIMENSIONS = 1024

# Two independent random vectors have resonance ~ N(0.5, sigma^2),
# with sigma = 0.5 / sqrt(D).
RESONANCE_SIGMA = 0.5 / math.sqrt(DIMENSIONS)  # ~0.0156
NOISE_THRESHOLD = 0.5 + 4 * RESONANCE_SIGMA    # ~0.5625: below this is noise
DECISION_THRESHOLD = 0.5 + 5 * RESONANCE_SIGMA  # ~0.578: significant match

M_CRIT = 1.25
CONTRADICTION_THRESHOLD = 0.35
NOVELTY_THRESHOLD = 0.65
# TAU_EXIT recalibrated: 0.85 was unrealistic for states after XOR/noise.
# 0.78 is ~800/1024 equal bits -- demanding but reachable.
TAU_EXIT = 0.78
MAX_STEPS = 20
SYNTHESIS_STEP = 10  # Field 10 (index 9)
MIN_EXIT_STEPS = 3
SYNTHESIS_WINDOW = 8
ENERGY_PER_STEP = 4
STANDBY_ENERGY = 2
ORDER_WEIGHT = 1

# Tension decay: each cycle, echo_tension *= TENSION_DECAY.
# Prevents a contradiction event from "punishing" future cycles forever.
TENSION_DECAY = 0.85


# =====================================================================
# 1. BINARY HYPERDIMENSIONAL GEOMETRY
# =====================================================================
def _seed(text):
    return int(hashlib.sha256(text.encode("utf-8")).hexdigest(), 16)


@lru_cache(maxsize=None)
def deterministic_vector(text):
    rng = random.Random(_seed(text))
    return tuple(rng.getrandbits(1) for _ in range(DIMENSIONS))


@lru_cache(maxsize=None)
def density_mask(text, density):
    """Binary vector where each bit is 1 with probability `density`."""
    rng = random.Random(_seed(text))
    return tuple(1 if rng.random() < density else 0 for _ in range(DIMENSIONS))


TIE_BREAK_MASK = deterministic_vector("TIE_BREAK_MASK")


def _validate_dimensions(v1, v2):
    if len(v1) != len(v2):
        raise ValueError(f"Incompatible dimensions: {len(v1)} != {len(v2)}")


def rotate_bits(vector, shift):
    d = shift % DIMENSIONS
    if d == 0:
        return tuple(vector)
    return tuple(vector[-d:]) + tuple(vector[:-d])


def xor_op(v1, v2):
    _validate_dimensions(v1, v2)
    return tuple(a ^ b for a, b in zip(v1, v2))


def weighted_bundling(vectors, weights):
    """
    Weighted bit-wise majority. Ties (only possible with an even
    weight sum) are resolved by TIE_BREAK_MASK.
    """
    if not vectors:
        return deterministic_vector("EMPTY")
    if len(vectors) != len(weights):
        raise ValueError("vectors and weights must have the same length")
    for v in vectors:
        _validate_dimensions(v, vectors[0])
    threshold = sum(weights) / 2
    result = []
    for i in range(DIMENSIONS):
        votes_one = sum(w for v, w in zip(vectors, weights) if v[i])
        if votes_one > threshold:
            result.append(1)
        elif votes_one < threshold:
            result.append(0)
        else:
            result.append(TIE_BREAK_MASK[i])
    return tuple(result)


def bundling(vector_list):
    return weighted_bundling(vector_list, [1] * len(vector_list))


def resonance(v1, v2):
    _validate_dimensions(v1, v2)
    return sum(1 for a, b in zip(v1, v2) if a == b) / DIMENSIONS


def add_noise(vector, rate, *, seed):
    """The seed is mandatory: there is no longer an implicit fixed noise pattern."""
    rng = random.Random(seed)
    return tuple(b ^ 1 if rng.random() < rate else b for b in vector)


def silhouette_vector(vector, keep_fraction, *, seed):
    """
    Langer silhouette: keep `keep_fraction` of the bits, replace the
    rest with random bits (deterministic for a given seed).

    The form is partial, the meaning must be unpacked from what remains.
    Expected resonance to the original is 0.5 + 0.5 * keep_fraction:
    e.g. keep 0.50 -> ~0.75, keep 0.30 -> ~0.65, keep 0.10 -> ~0.55.
    """
    rng = random.Random(seed)
    out = []
    for b in vector:
        if rng.random() < keep_fraction:
            out.append(b)
        else:
            out.append(rng.getrandbits(1))
    return tuple(out)


# =====================================================================
# 2. LINGUISTIC ENCODER
# =====================================================================
PUNCTUATION = ".,!?;:\"'()[]{}"

# Words that are not content: they do not receive negation directly
# (negation "skips" over them).
STOPWORDS = {
    "the", "for", "with", "that", "this", "same",
    "from", "about", "between", "more", "very",
    "was", "were", "been", "also",
}
NEGATORS = {"not", "never", "without", "nor"}

# Suffixes ordered longest-first (minimal stemming).
SUFFIXES = sorted(
    ["ing", "ness", "ment", "ies", "ied", "ers", "er", "ed", "ly", "es", "s"],
    key=len,
    reverse=True,
)


def _normalize(text):
    text = unicodedata.normalize("NFKD", text.lower())
    return "".join(c for c in text if not unicodedata.combining(c))


def _strip(token):
    return token.strip(PUNCTUATION)


def _tokens(phrase):
    """Normalize, strip punctuation and drop tokens of up to 2 characters."""
    tokens = (_strip(t) for t in _normalize(phrase).split())
    return [t for t in tokens if len(t) > 2]


def _stem(word):
    """Remove the first known suffix, keeping at least 3 letters in the stem."""
    for suf in SUFFIXES:
        if word.endswith(suf) and len(word) - len(suf) >= 3:
            return word[: -len(suf)]
    return word


# Shared geometry (Plato's Key): related words share a root.
ROOTS = {
    "CAT": deterministic_vector("ROOT_CAT"),
    "ALLY": deterministic_vector("ROOT_ALLY"),
    "THREAT": deterministic_vector("ROOT_THREAT"),
}

BASE_VOCABULARY = {
    "cat": ROOTS["CAT"],
    "feline": add_noise(ROOTS["CAT"], 0.15, seed=11),
    "meow": add_noise(ROOTS["CAT"], 0.18, seed=12),
    "ally": ROOTS["ALLY"],
    "friend": add_noise(ROOTS["ALLY"], 0.15, seed=21),
    "partner": add_noise(ROOTS["ALLY"], 0.16, seed=22),
    "weapon": ROOTS["THREAT"],
    "danger": add_noise(ROOTS["THREAT"], 0.15, seed=31),
    "attack": add_noise(ROOTS["THREAT"], 0.16, seed=32),
    "enemy": add_noise(ROOTS["THREAT"], 0.15, seed=33),
}

# Stem index -> vocabulary key (allows "cats", "allies", ...)
STEM_VOCABULARY = {_stem(k): k for k in BASE_VOCABULARY}

# Negation operator: its own vector, almost orthogonal to the concepts.
NEGATION_VECTOR = deterministic_vector("NEGATION_OPERATOR")


def _vocabulary_key(word):
    if word in BASE_VOCABULARY:
        return word
    return STEM_VOCABULARY.get(_stem(word))


def encode_word(word):
    p = _strip(_normalize(word))
    if not p:
        return deterministic_vector("EMPTY")
    key = _vocabulary_key(p)
    if key is not None:
        return BASE_VOCABULARY[key]
    return deterministic_vector(f"UNKNOWN_{p}")


def extract_phrase_vectors(phrase):
    """
    Return (word_vectors, phrase_signature).

    - word_vectors: one vector per content token (used to detect concepts).
    - phrase_signature: weighted majority of the words + order vector
      (used for episodes).
    """
    vectors, weights, denying = [], [], False
    for tok in _tokens(phrase):
        if tok in NEGATORS:
            denying = True
            continue
        key = _vocabulary_key(tok)
        v = encode_word(tok)
        negated = denying and tok not in STOPWORDS
        if negated:
            v = xor_op(v, NEGATION_VECTOR)
            denying = False
        vectors.append(v)
        weights.append(3 if (key is not None and not negated) else 1)

    if not vectors:
        v_empty = deterministic_vector("EMPTY")
        return [v_empty], v_empty

    # Order: each bigram (a, b) becomes a XOR rot(b, 1); then all are bundled.
    bigrams = [xor_op(a, rotate_bits(b, 1)) for a, b in zip(vectors, vectors[1:])]
    if bigrams:
        order_vector = bundling(bigrams)
        signature = weighted_bundling(vectors + [order_vector], weights + [ORDER_WEIGHT])
    else:
        signature = weighted_bundling(vectors, weights)
    return vectors, signature


# =====================================================================
# 3. BASE CORE, MENTAL PALACE AND DECISIONS
# =====================================================================
# Fallback: arbitrary anchor when there is no attractor. It is NOT a
# semantic target -- only a stable vector for the Decanet to operate on.
FALLBACK_VECTOR = deterministic_vector("FALLBACK_NO_TARGET")

BASE_CORE = {
    "CATTINESS": ROOTS["CAT"],
    "ALLY": ROOTS["ALLY"],
    "THREAT": ROOTS["THREAT"],
}

# Mental Palace: episode name -> {"signature": vec, "words": [vecs]}
# Storing the word vectors too allows robust recognition of paraphrases
# (even if the global signature changes, the keywords persist).
MENTAL_PALACE = {}


def activation(peak):
    """Convert a resonance peak into activation [0, 1], discounting the noise floor."""
    return min(1.0, max(0.0, (peak - NOISE_THRESHOLD) / (1.0 - NOISE_THRESHOLD)))


def evaluate_concept_full(word_vectors, core=None):
    """
    Concept decision with negation VETO (2026-12-08, approved).

    A negated concept present at full strength vetoes that concept,
    whatever its positive peak is:
      neg_peak(name) = max resonance(vp, xor(concept, NEGATION_VECTOR))
      vetoed if neg_peak >= DECISION_THRESHOLD.
    The decision is then the best positive peak among concepts
    NOT vetoed. If none, UNKNOWN.

    Returns (name, res, attractor, neg_peak, contradiction_flag, vetoed):
      neg_peak: neg peak of the chosen concept, else the max neg
        peak across the core (so "not cat" reports 1.000 for
        CATTINESS even though no concept is chosen).
      contradiction_flag: True when some concept has pos >=
        threshold AND neg >= threshold at once — both are real,
        so the honest reading is contradiction, not absence
        ("an ally is not a friend": pos 1.000, neg 0.869).
        The caller feeds this into synthesis (see run_flow),
        it does not just discard the signal.
      vetoed: tuple of vetoed concept names.

    Dry-test results (tcoe_negation_dry_test.py): VETO passes all
    positives (lamp light, glow shine, partner, ...) and all
    negations (not lamp, lamp without light, heater without warm,
    not cat, not ally). Gemini B1 broke a positive and B2 did not
    fix "lamp without light"; N2 (max-wins) did not fix it either.
    `core` lets the benchmark test the same rule on new roots
    (LIGHT/HEAT/...); it defaults to BASE_CORE.
    """
    if core is None:
        core = BASE_CORE
    pos, neg = {}, {}
    for name, v_concept in core.items():
        pos[name] = max(resonance(vp, v_concept) for vp in word_vectors)
        neg[name] = max(
            resonance(vp, xor_op(v_concept, NEGATION_VECTOR))
            for vp in word_vectors)
    vetoed = tuple(n for n in core if neg[n] >= DECISION_THRESHOLD)
    contradiction_flag = any(
        pos[n] >= DECISION_THRESHOLD and neg[n] >= DECISION_THRESHOLD
        for n in core)
    candidates = [n for n in core if n not in vetoed]
    best_name, best_res = "UNKNOWN", 0.0
    for name in candidates:
        if pos[name] > best_res:
            best_name, best_res = name, pos[name]
    if best_res < DECISION_THRESHOLD:
        # No usable concept. If this is a real contradiction (pos
        # and neg both real for some concept), the synthesis target
        # is that vetoed concept — the system is saying "this is
        # X AND not-X at once" — not the arbitrary FALLBACK_VECTOR.
        # DeepSeek review 2026-12-08, fixed in batch 1: before this,
        # attractor was None here and run_dialectic fell back.
        if contradiction_flag:
            vetoed_target = max(
                (n for n in core if n in vetoed),
                key=lambda n: pos[n])
            return ("UNKNOWN", best_res, core[vetoed_target],
                    max(neg.values()), contradiction_flag, vetoed)
        return ("UNKNOWN", best_res, None, max(neg.values()),
                contradiction_flag, vetoed)
    return (best_name, best_res, core[best_name], neg[best_name],
            contradiction_flag, vetoed)


def evaluate_concept(word_vectors):
    """Concept decision: word-to-concept peak against the base core.

    Kept for compatibility: same 3-tuple as before, now with the
    negation VETO applied inside evaluate_concept_full.
    """
    name, res, attractor, _neg, _flag, _vetoed = evaluate_concept_full(word_vectors)
    return name, res, attractor


def evaluate_episode(signature, word_vectors):
    """
    Paraphrase-robust episodic decision.

    FIX (issue 2 in the review): the original used
        score = max(res_global, res_words)
    so a single shared keyword (res_words ~= 1.0) recognised a whole
    episode, even when the rest of the sentence was unrelated.
    "an ally sleeping" would have recognised "an ally with a weapon".

    Now an episode is recognised only when:
      * at least 2 stored words match above DECISION_THRESHOLD
        (1 if the episode has a single word), AND
      * coverage (matched / stored words) is >= 0.5, AND
      * the combined score is above DECISION_THRESHOLD, where
        score = 0.5 * res_global + 0.5 * mean_best_word_match.
    res_words is now a mean over stored words, not a max over all pairs.
    """
    best_name, best_score = None, 0.0
    best_signature = None
    for name, data in MENTAL_PALACE.items():
        res_g = resonance(signature, data["signature"])
        best_per_stored = [
            max((resonance(vp, vep) for vp in word_vectors), default=0.0)
            for vep in data["words"]
        ]
        if not best_per_stored:
            continue
        res_p_mean = sum(best_per_stored) / len(best_per_stored)
        matched = sum(1 for r in best_per_stored if r >= DECISION_THRESHOLD)
        coverage = matched / len(best_per_stored)
        required = 2 if len(best_per_stored) >= 2 else 1
        if matched < required or coverage < 0.5:
            continue
        score = 0.5 * res_g + 0.5 * res_p_mean
        if score > best_score:
            best_name, best_score = name, score
            best_signature = data["signature"]
    if best_name is None or best_score < DECISION_THRESHOLD:
        return None, best_score, None
    return best_name, best_score, best_signature


# =====================================================================
# 4. THE 10 DIALECTICAL FIELDS (DECANET)
# =====================================================================
FIELD_NAMES = [
    "1. Affirmation", "2. Negation", "3. Graduation", "4. Neutrality",
    "5. Potentiality", "6. Intensity", "7. Extensivity",
    "8. Rational Opposition", "9. Intuitive Opposition",
    "10. Synthesis (Invariant / Variant)",
]

AFFIRMATION_MASK = deterministic_vector("AFFIRMATION_MASK")
NEGATION_MASK = density_mask("NEGATION_MASK", 0.15)  # ~15% of the bits
NEUTRALITY_MASK = deterministic_vector("NEUTRALITY_MASK")
EXTENSIVITY_MASK = deterministic_vector("EXTENSIVITY_MASK")
INTUITIVE_MASK = deterministic_vector("INTUITIVE_MASK")
RATIONAL_OPPOSITION_MASK = deterministic_vector("RATIONAL_OPPOSITION_MASK")


def apply_dialectical_field(step_idx, h_current, target_attractor, output_history, origin=None):
    """
    `output_history` holds the OUTPUT states of the previous steps
    (output_history[-1] is the output of the immediately previous step).
    `origin` is h0, the episode signature that started the dialectic.
    It is needed only by field 10, Mario's Invariant / Variant field:
    synthesis must preserve what was invariant from the origin, not
    invent a vector from a degraded history alone.
    """
    field = step_idx % 10
    previous = output_history[-1] if output_history else FALLBACK_VECTOR
    anchor = target_attractor if target_attractor is not None else FALLBACK_VECTOR

    if field == 0:  # 1. Affirmation: real mix with the attractor (3 votes, no tie)
        return bundling([h_current, anchor, AFFIRMATION_MASK])
    elif field == 1:  # 2. Negation: flip ~15% of the bits
        return xor_op(h_current, NEGATION_MASK)
    elif field == 2:  # 3. Graduation: stabilise convergence with the attractor
        return bundling([h_current, previous, anchor, anchor])
    elif field == 3:  # 4. Neutrality: 3 votes, no tie
        return bundling([h_current, deterministic_vector(f"NEUTRAL_{step_idx}"), NEUTRALITY_MASK])
    elif field == 4:  # 5. Potentiality
        return add_noise(h_current, 0.05, seed=step_idx)
    elif field == 5:  # 6. Intensity: reinforce the signal with the previous state
        return bundling([h_current, previous, anchor])
    elif field == 6:  # 7. Extensivity: expansion along the dimension + mask
        return bundling([h_current, rotate_bits(h_current, 1), EXTENSIVITY_MASK])
    elif field == 7:  # 8. Rational Opposition: XOR with the previous state, no zero vector
        result = xor_op(h_current, rotate_bits(previous, 1))
        return result if any(result) else RATIONAL_OPPOSITION_MASK
    elif field == 8:  # 9. Intuitive Opposition
        return xor_op(h_current, INTUITIVE_MASK)
    else:
        # 10. Synthesis, Mario's original field 10: Invariant / Variant.
        # Old version: only a weighted bundle of the last 8 outputs.
        # That lost the invariant: after the two Opposition fields
        # resonance to the attractor fell to ~0.47, and synthesis
        # recovered only to ~0.54, below DECISION_THRESHOLD. The
        # synthesis vector was then unusable as an attractor (E3 FAIL).
        #
        # Mario's rule: consolidate by preserving the invariant and
        # discarding / resolving the variant.
        # - Invariant: bits where the origin (h0, the episode
        #   signature) and the attractor AGREE. Those two votes win
        #   in a 3-way bundle, whatever the history says.
        # - Variant: bits where origin and attractor DISAGREE.
        #   Those are resolved by the dialectical history: the
        #   window bundle (old synthesis) breaks the tie.
        # So: synthesis = bundling([window_bundle, anchor, origin]).
        # This is not cheating by copying the origin: on variant
        # bits the result comes from the dialectic, and on invariant
        # bits it preserves what survived all 10 fields. It is the
        # same rule Mario states for field 10, translated to bits.
        window = output_history[-(SYNTHESIS_WINDOW - 1):] + [h_current]
        window_bundle = weighted_bundling(window, list(range(1, len(window) + 1)))
        if origin is not None:
            return bundling([window_bundle, anchor, origin])
        return bundling([window_bundle, anchor, anchor])


def variable_maturation_T(familiarity, contradiction):
    """
    Variable maturation time T, Hadrian's rule (2026-12-06).

    Each system has a different T: a whole human body takes ~9 months,
    a liver less. Reasoning is the same: reasoning about the known is
    fast, about the unknown is slow, and muscle memory saves tokens.
    So synthesis is NOT always at step 10. T is chosen from the input,
    before the dialectic runs, by a fixed, deterministic rule:

      contradiction >= 0.5  -> T = 10  (full cycle: a contradiction
                                        must be worked through)
      familiarity >= 0.95   -> T = 4   (muscle memory: known, cached)
      familiarity >= 0.75   -> T = 6
      familiarity >= DECISION_THRESHOLD (0.578) -> T = 8
      otherwise             -> T = 12  (unknown: a second cycle,
                                        fields 1-2 again, then synthesis)

    `familiarity` is the peak concept resonance of the input.
    `contradiction` is the ALLY+THREAT co-activation (0..1).
    Note (2026-12-08, batch 1): an earlier `novelty` parameter was
    removed — it was never used. Novelty already enters through
    familiarity: unknown (below threshold) is T=12.
    USAGE NOTE (2026-12-08, DeepSeek review, batch 2): in the
    current run_flow design, every synthesis trigger (contradiction,
    fear, negation) already carries an override to T=10, and known
    inputs converge (early exit) rather than synthesise. So T=4/6/8/12
    are exercised only by the benchmark and the unit tests, where
    synthesis is forced at those T values. Precision (2026-12-08):
    T=4/6/10/12 live in _variable_T_tests; T=8 does NOT live there
    and does NOT live in benchmark B3 either (its noisy items measure
    fam 0.535/0.544, i.e. T=12, not ~0.60) — T=8 lives in the dry
    tests (roar fam 0.702 in the compartments test, silhouettes in
    the silhouette-T test). Running tcoe_chip_en.py as __main__
    never exercises T=8; that value requires the external dry tests.
    The function remains the
    canonical rule for "how long should this take?"; in production
    the answer is currently always 10, by design, not by accident.
    Also note: the rule does not apply to a negated concept — when
    negation_flag is True, res_concept is ~0.5 (the concept is vetoed
    to UNKNOWN) and this rule would give T=12; the negation override
    to T=10 must stay in place.
    T is a step count, not a clock: synthesis is field 10, called as
    the LAST step whatever T is, so T=4 means fields 1-3 then
    synthesis, T=12 means a full 10-field cycle, fields 1-2 again,
    then synthesis. Ten stays the logical base (decimal), but the
    workload scales with what is analysed, as in Mario.
    """
    if contradiction >= 0.5:
        return SYNTHESIS_STEP  # 10
    if familiarity >= 0.95:
        return 4
    if familiarity >= 0.75:
        return 6
    if familiarity >= DECISION_THRESHOLD:
        return 8
    return 12


# =====================================================================
# 4b. EMOTIONAL REGULATOR (limbic calibration, 2026-12-08)
# =====================================================================
def emotional_regulator(familiarity, contradiction, peak_threat):
    """
    Emotional regulator — Hadrian's calibration (2026-12-08).

    In humans the calibration system is given by emotions. The chip
    previously only synthesised on contradiction (ALLY + THREAT
    together), so a lone threat was treated as fast / familiar.
    The regulator reads three numbers the limbic code already
    computes and returns (emotion, force_synthesis, explore,
    synthesis_step). It changes T and whether to store, never the
    DecaNet fields, the SIDIS equation, or the base roots.
    Note (2026-12-08, batch 1): an earlier `peak_ally` parameter
    was removed — it was never used. ALLY already enters through
    `contradiction` (ALLY + THREAT co-activation).

      fear      = activation(THREAT) — a threat alone
      conflict  = contradiction (ALLY + THREAT co-activation)
      calm      = familiarity * (1 - fear), when the signal is real
      curiosity = 1 - familiarity, only for a weak but real signal:
                  above the noise floor and below 0.75 familiarity

    Rules, fixed BEFORE the dry test that validated them:
      fear >= 0.50 or conflict > 0.35 -> FEAR/CONFLICT, synthesis T=10
      curiosity >= 0.35                -> CURIOSITY, explore T=12,
                                          synthesis runs but NO store yet
      calm >= 0.75 and familiarity >= 0.95 -> CALM, muscle memory T=4
      otherwise                        -> no override (old variable T)

    Dry-test results (tcoe_emotional_regulator_dry_test.py):
      hot 65C alone fear 0.81: old T=6 -> new T=10 + store
      cat + warm calm 1.00: T=4, no store
      ally + hot / ally + weapon conflict 1.00: T=10 + store
      silhouette cat 20% curiosity 0.38: old T=8 -> new T=12 explore
      wind / random: standby, curiosity did not fire on noise
    """
    fear = activation(peak_threat)
    calm = familiarity * (1.0 - fear) if familiarity >= DECISION_THRESHOLD else 0.0
    if NOISE_THRESHOLD <= familiarity < 0.75:
        curiosity = 1.0 - familiarity
    else:
        curiosity = 0.0
    if fear >= 0.50 or contradiction > CONTRADICTION_THRESHOLD:
        return ("FEAR/CONFLICT", True, False, SYNTHESIS_STEP)
    if calm >= 0.75 and familiarity >= 0.95:
        return ("CALM", False, False, 4)
    if curiosity >= 0.35:
        return ("CURIOSITY", False, True, 12)
    return ("ROUTINE", False, False, None)


def run_dialectic(h0, attractor, synthesis_required, synthesis_step=None):
    """
    If synthesis_required: run until synthesis at `synthesis_step`
    (default SYNTHESIS_STEP = 10) and stop. The final step is always
    field 10 (Invariant / Variant), whatever the step count is.
    Otherwise: stop on convergence (TAU_EXIT) after MIN_EXIT_STEPS.
    """
    anchor = attractor if attractor is not None else FALLBACK_VECTOR
    target_steps = synthesis_step if synthesis_required and synthesis_step else SYNTHESIS_STEP
    # Batch 1 (DeepSeek review): the old loop used
    # range(max(target_steps, MAX_STEPS) if not synthesis_required
    #        else target_steps), which is always MAX_STEPS when not
    # synthesising. This is the same limit, written plainly.
    limit = target_steps if synthesis_required else MAX_STEPS
    h, output_history, steps, converged = h0, [], 0, False
    for step_idx in range(limit):
        if synthesis_required and step_idx == target_steps - 1:
            # Final step is always Synthesis, whatever T is.
            h_new = apply_dialectical_field(9, h, attractor, output_history, origin=h0)
        else:
            h_new = apply_dialectical_field(step_idx, h, attractor, output_history, origin=h0)
        output_history.append(h_new)  # store the step OUTPUT
        h = h_new
        steps = step_idx + 1
        converged = resonance(h, anchor) >= TAU_EXIT
        if synthesis_required:
            if steps == target_steps:
                break
        elif converged and steps >= MIN_EXIT_STEPS:
            break
    return h, steps, converged


# =====================================================================
# 5. REAL-TIME EXECUTION (8-SCENARIO FLOW)
# =====================================================================
def sidis_equation(t, tension, A=0.55, B=0.20, C=1.15, omega=4.0):
    """
    Return (M_t, M_base).

    FIX (issue 3 in the review): the original gated standby on the full
    M_t = A*exp(B*tension) + C*sin(2*pi*t/omega). The sine term depends
    only on the cycle index, so at t=5 sin=1 and M_t > M_CRIT even with
    zero tension: a no-signal (GIGO) cycle deliberated at full cost
    instead of going to standby. At t=3 sin=-1 it suppressed M_t even
    under high tension.

    Now the standby gate uses M_base = A*exp(B*tension) only, which is
    purely tension-driven. The full M_t is kept as a diagnostic rhythm
    and is printed, but it no longer decides standby.
    """
    tension = max(0.0, min(tension, 10.0))
    base = A * math.exp(B * tension)
    oscillation = C * math.sin((2 * math.pi * t) / omega)
    return base + oscillation, base


sensory_flow = [
    "The wind is blowing hard through the trees",          # Cycle 1: Noise -> Standby
    "Look, a small cat sleeping on the wall",               # Cycle 2: Routine -> convergence
    "A partner arrived bringing supplies",                  # Cycle 3: Routine -> convergence
    "Alert: an ally is pointing a weapon at me",            # Cycle 4: Contradiction -> Synthesis and learns
    "That same ally with a weapon came back to the corridor",  # Cycle 5: Repetition -> recognises episode
    "Non-Euclidean quantum fluctuation in the plasma reactor",  # Cycle 6: No signal -> GIGO / Standby
    # Batch 2 (2026-12-08, DeepSeek review): the demo did not show
    # the features already implemented and tested. These two cycles
    # were verified BEFORE adding (dry run, not guessed):
    #   "a weapon is coming at me" -> THREAT 1.000, FEAR, T=10 + store
    #   "An ally is not a friend"  -> negation flag, T=10 toward ALLY + store
    # DeepSeek's suggested "stove burning at 65 degrees" does NOT work
    # here: peak_threat 0.499, no signal -> standby (no stove/hot word
    # maps to THREAT in the base vocabulary). His "vague feline
    # silhouette" also does not work as curiosity: CATTINESS 0.858 ->
    # convergence, because no vocabulary word lands in the curiosity
    # band 0.5625-0.75. Curiosity stays demonstrated only in dry tests.
    "a weapon is coming at me",                            # Cycle 7: Fear alone -> Synthesis and learns
    "An ally is not a friend",                             # Cycle 8: Negation -> Synthesis toward vetoed ALLY
]


def run_flow():
    echo_tension = 0.0
    total_energy = 0.0
    rows = []

    print("==========================================================================")
    print(" AUTONOMOUS TCOE CHIP: SELECTIVE ATTENTION + SIDIS + CONVERGENT DECANET")
    print("==========================================================================\n")

    for t, phrase in enumerate(sensory_flow):
        cycle = t + 1
        word_vectors, global_vector = extract_phrase_vectors(phrase)

        # Contradiction: co-activation of ALLY and THREAT, above the noise floor.
        # Note: this is conceptual co-presence, not strict semantic contradiction.
        # The 2.0 factor saturates at 1.0 when both activations >= 0.5.
        peak_ally = max(resonance(vp, BASE_CORE["ALLY"]) for vp in word_vectors)
        peak_threat = max(resonance(vp, BASE_CORE["THREAT"]) for vp in word_vectors)
        contradiction_C = min(1.0, min(activation(peak_ally), activation(peak_threat)) * 2.0)

        # Separate decisions, but on the same scale (resonance against a
        # random floor of 0.5). Negation VETO is inside
        # evaluate_concept_full: a negated concept at >= threshold
        # vetoes that concept; if pos and neg are both real, the
        # contradiction flag is set and run_flow synthesises on it.
        concept, res_concept, attractor_concept, neg_peak, negation_flag, vetoed = evaluate_concept_full(word_vectors)
        episode, res_episode, attractor_episode = evaluate_episode(global_vector, word_vectors)
        recognised = episode is not None

        # Novelty only counts when there is a conceptual or episodic signal.
        # Phrases with no signal do not create tension: they are treated as GIGO.
        # A negation contradiction IS a signal, even when the concept
        # itself is vetoed to UNKNOWN.
        res_direct = max(res_concept, res_episode)
        has_signal = res_direct >= DECISION_THRESHOLD or negation_flag
        novelty = max(0.0, NOVELTY_THRESHOLD - res_direct) if has_signal else 0.0

        # Decay before accumulating: tension reflects recent pressure,
        # not infinite history. Without this, GIGO after a contradiction
        # was perpetually expensive.
        echo_tension *= TENSION_DECAY
        echo_tension = max(0.0, min(5.0, echo_tension + contradiction_C + novelty))
        M_t, M_base = sidis_equation(t, echo_tension)

        print(f'[Cycle {cycle}] Phrase: "{phrase}"')
        print(f"  Concept: {concept} ({res_concept:.3f}) | "
              f"Episode: {episode or '-'} ({res_episode:.3f})")
        if vetoed:
            print(f"  Negation: vetoed={list(vetoed)} neg_peak={neg_peak:.3f} "
                  f"contradiction_flag={negation_flag}")
        print(f"  Contradiction: {contradiction_C:.2f} | Novelty: {novelty:.2f} | "
              f"Tension: {echo_tension:.2f} | M_t: {M_t:.2f} (base: {M_base:.2f})")

        # Standby: no signal and insufficient tension-driven SIDIS pressure.
        # FIX: gate on M_base, not on the phase-dependent M_t.
        if not has_signal and M_base < M_CRIT:
            total_energy += STANDBY_ENERGY
            print(f"  -> STANDBY | energy: {STANDBY_ENERGY}u\n")
            rows.append((cycle, phrase, concept, res_concept, episode, res_episode,
                         contradiction_C, echo_tension, M_t, M_base, 0, STANDBY_ENERGY, "STANDBY"))
            continue

        # Deliberation
        # Emotional regulator (2026-12-08): fear alone forces synthesis,
        # curiosity explores (T=12, no store yet). Recognised episodes
        # are never forced — the palace already knows them.
        emotion, force_synthesis, explore, regulator_T = emotional_regulator(
            res_concept, contradiction_C, peak_threat)
        synthesis = (contradiction_C > CONTRADICTION_THRESHOLD or force_synthesis or negation_flag) and not recognised
        explore = explore and not recognised and not synthesis
        attractor = attractor_episode if recognised else attractor_concept
        # Variable T is the BASE rule: synthesis time depends on
        # familiarity and contradiction, not on a fixed step 10.
        # Known = fast, unknown / contradiction = slow. The regulator
        # and negation only override it when they change T (fear -> 10,
        # curiosity -> 12, negation contradiction -> 10).
        # Batch 2 (2026-12-08, DeepSeek review): before this, the code
        # was written as if/elif/else with variable_maturation_T in
        # the else branch — but that branch could never run, because
        # every synthesis trigger (contradiction, fear, negation)
        # already carried an override. Same behaviour, no dead branch.
        # T=4/6/8/12 are exercised by the benchmark and the unit
        # tests; the demo's syntheses all legitimately land on T=10.
        if synthesis or explore:
            synth_step = variable_maturation_T(res_concept, contradiction_C)
            if force_synthesis:
                synth_step = regulator_T
            elif negation_flag:
                synth_step = SYNTHESIS_STEP
            elif explore:
                synth_step = regulator_T
        else:
            synth_step = None
        h_final, steps, converged = run_dialectic(global_vector, attractor, synthesis or explore, synthesis_step=synth_step)
        cost = ENERGY_PER_STEP * steps
        total_energy += cost

        if synthesis:
            episode_name = f"EPISODE_{len(MENTAL_PALACE) + 1}"
            MENTAL_PALACE[episode_name] = {
                "signature": global_vector,
                "words": list(word_vectors),
            }
            status = f"SYNTHESIS (step {steps}) + LEARNING in {episode_name} [{emotion}]" + (" [NEGATION]" if negation_flag else "")
        elif explore:
            status = f"EXPLORE (step {steps}) - curiosity, no store yet [{emotion}]"
        elif recognised:
            status = "RECOGNISED IN PALACE" + (" - early exit" if converged else " - no convergence")
        elif not has_signal:
            status = "GIGO: no conceptual signal" + (" (deliberation exhausted)" if steps == MAX_STEPS else "")
        else:
            status = "CONVERGENCE - early exit" if converged else "EXHAUSTED"

        print(f"  -> {status} | steps: {steps} | energy: {cost}u\n")
        rows.append((cycle, phrase, concept, res_concept, episode, res_episode,
                     contradiction_C, echo_tension, M_t, M_base, steps, cost, status))

    print("==========================================================================")
    print(f"Total energy: {total_energy:.0f}u | Episodes in Palace: {len(MENTAL_PALACE)} "
          f"| Final tension: {echo_tension:.2f}\n")

    print("SUMMARY TABLE PER CYCLE")
    print(f"{'Cyc':>3}  {'Concept':<10} {'ResC':>5}  {'Episode':<10} {'ResE':>5}  "
          f"{'Contr':>5}  {'Tens':>4}  {'M_t':>5}  {'Mbase':>5}  {'Steps':>5}  {'Energy':>6}  Status")
    for (cycle, phrase, concept, res_c, episode, res_e, contr, tens, mt, mbase, steps, cost, status) in rows:
        print(f"{cycle:>3}  {concept:<10} {res_c:>5.3f}  {(episode or '-'): <10} {res_e:>5.3f}  "
              f"{contr:>5.2f}  {tens:>4.2f}  {mt:>5.2f}  {mbase:>5.2f}  {steps:>5}  {cost:>6}u  {status}")
    print()
    return rows


# =====================================================================
# 6. SANITY TESTS
# =====================================================================
def _sanity_tests():
    # Bundling with a tie must use TIE_BREAK_MASK deterministically.
    v0 = deterministic_vector("TEST_ZERO")
    v1 = deterministic_vector("TEST_ONE")
    tie = weighted_bundling([v0, v1], [1, 1])
    tie2 = weighted_bundling([v0, v1], [1, 1])
    assert tie == tie2, "tied bundling must be deterministic"

    # Resonance of a vector with itself is 1.0.
    assert resonance(v0, v0) == 1.0

    # Resonance of distinct vectors tends to ~0.5 (statistical tolerance).
    r = resonance(v0, v1)
    assert 0.4 < r < 0.6, f"resonance between distinct vectors out of range: {r}"

    # Rotation preserves bit count.
    v_rot = rotate_bits(v0, 7)
    assert sum(v_rot) == sum(v0), "rotation must not change bit count"

    # Double XOR is identity.
    assert xor_op(xor_op(v0, v1), v1) == v0

    # Negation via XOR changes the vector.
    negated = xor_op(v0, NEGATION_VECTOR)
    assert negated != v0

    # Episode recognised by paraphrase (same keywords).
    words_a, sig_a = extract_phrase_vectors("an ally with a weapon")
    words_b, sig_b = extract_phrase_vectors("that ally brings the weapon")
    # Simulate a palace with the first episode.
    MENTAL_PALACE.clear()
    MENTAL_PALACE["EP_TEST"] = {"signature": sig_a, "words": list(words_a)}
    name, res, _ = evaluate_episode(sig_b, words_b)
    assert name == "EP_TEST", f"paraphrase not recognised (res={res:.3f})"

    # FIX (issue 2): a single shared keyword must NOT recognise an episode.
    words_c, sig_c = extract_phrase_vectors("an ally sleeping")
    name2, res2, _ = evaluate_episode(sig_c, words_c)
    assert name2 is None, f"single keyword must not recognise an episode (res={res2:.3f})"
    MENTAL_PALACE.clear()

    # FIX (issue 3): the SIDIS standby base must not depend on cycle phase.
    # At zero tension the base is 0.55 < M_CRIT for every t, even t=5.
    for tt in range(8):
        _, base_tt = sidis_equation(tt, 0.0)
        assert base_tt < M_CRIT, f"SIDIS base must be phase-independent (t={tt}, base={base_tt:.2f})"
    assert abs(sidis_equation(5, 0.0)[1] - sidis_equation(0, 0.0)[1]) < 1e-9

    # Dialectic with an attractor converges or exhausts (does not hang).
    h, steps, _ = run_dialectic(sig_a, BASE_CORE["ALLY"], synthesis_required=False)
    assert 1 <= steps <= MAX_STEPS

    print("[sanity tests] OK")


# =====================================================================
# 6b. SILHOUETTE TEST (LANGER) AND MATURATION TRACE (QT45 ANALOGY)
# =====================================================================
def _silhouette_tests():
    """
    A symbol must be recognisable from its silhouette alone.

    - A cat root kept at 50% still unpacks as CATTINESS (res ~0.78).
    - At 30% it still unpacks (res ~0.66), above DECISION_THRESHOLD.
    - At 10% it does not (res ~0.56), below the noise floor: the
      form is too thin to carry the meaning. That is the animal-like
      behaviour: recognition from a partial form, not from enumeration
      of every cat, and not from nothing.
    - A random vector never unpacks as a concept (res ~0.50).
    - The same holds for a noisy relative: "feline" at 50% silhouette
      still unpacks as CATTINESS (res ~0.66).
    """
    print("SILHOUETTE TEST (Langer: partial form unpacks the concept)")
    print(f"{'Keep':>5}  {'ResCAT':>6}  {'ResALLY':>7}  Concept")
    cat = ROOTS["CAT"]
    results = {}
    for keep in [1.0, 0.9, 0.7, 0.5, 0.3, 0.2, 0.15, 0.1, 0.0]:
        sil = silhouette_vector(cat, keep, seed=1000 + int(keep * 100))
        res_cat = resonance(sil, BASE_CORE["CATTINESS"])
        res_ally = resonance(sil, BASE_CORE["ALLY"])
        concept, _, _ = evaluate_concept([sil])
        results[keep] = (res_cat, concept)
        print(f"{keep:>5.2f}  {res_cat:>6.3f}  {res_ally:>7.3f}  {concept}")

    # Random control: no form, no concept.
    rnd = deterministic_vector("RANDOM_CONTROL")
    print(f"random vector resonance to CAT: {resonance(rnd, BASE_CORE['CATTINESS']):.3f} "
          f"-> {evaluate_concept([rnd])[0]}")

    # Feline is already a 15% noisy cat; its 50% silhouette still works.
    fel = BASE_VOCABULARY["feline"]
    sil_fel = silhouette_vector(fel, 0.5, seed=2050)
    print(f"feline at 50% silhouette: resCAT {resonance(sil_fel, BASE_CORE['CATTINESS']):.3f} "
          f"-> {evaluate_concept([sil_fel])[0]}")

    assert results[0.5][1] == "CATTINESS", "50% silhouette must still unpack as CATTINESS"
    assert results[0.3][1] == "CATTINESS", "30% silhouette must still unpack as CATTINESS"
    assert results[0.2][1] == "CATTINESS", "20% silhouette must still unpack as CATTINESS"
    assert results[0.1][1] == "UNKNOWN", "10% silhouette must be too thin to unpack"
    assert results[0.0][1] == "UNKNOWN", "0% silhouette must be noise"
    assert evaluate_concept([rnd])[0] == "UNKNOWN", "random vector must not unpack as a concept"
    assert evaluate_concept([sil_fel])[0] == "CATTINESS"
    print("[silhouette tests] OK\n")
    return results


def _maturation_trace():
    """
    Maturation as a control, QT45 analogy.

    In QT45 the copy is slow (72 days, ~0.2% yield, 94.1% fidelity):
    slowness is not wasted time, it is what keeps fidelity high and
    avoids a runaway, low-fidelity explosion. A maturation gate should
    therefore do two things: (1) forbid instant synthesis, and
    (2) keep the state bounded while it matures.

    The chip already forbids instant synthesis (synthesis only at
    step 10), and the trace below shows (2) holds in the weak sense:
    resonance stays bounded, roughly 0.45-0.88, it never explodes to
    1.0 or collapses to 0.0 in one step.

    With Mario's field 10 (Invariant / Variant), maturation now
    DOES increase fidelity the way QT45's slow copy does, instead
    of trading it away. Starting from a noisy ally/weapon signature,
    resonance at step 3 (Graduation) is ~0.85, after the two
    Opposition fields (steps 8-9) it falls to ~0.47-0.49, and
    Synthesis (step 10) now recovers to ~0.86 by preserving the
    invariant bits where origin and attractor agree. Before this
    fix it recovered only to ~0.54. The Opposition fields still
    do their work (the dip is real), but Synthesis no longer
    loses what survived them.
    """
    print("MATURATION TRACE (noisy ally/weapon signature -> ALLY attractor)")
    print(f"{'Step':>4}  {'Field':<22}  {'ResALLY':>7}  {'ResStart':>8}")
    words, sig = extract_phrase_vectors("an ally with a weapon")
    h = add_noise(sig, 0.15, seed=7)
    hist = []
    trace = []
    for step_idx in range(SYNTHESIS_STEP):
        h = apply_dialectical_field(step_idx, h, BASE_CORE["ALLY"], hist, origin=sig)
        hist.append(h)
        r_ally = resonance(h, BASE_CORE["ALLY"])
        r_start = resonance(h, sig)
        trace.append(r_ally)
        print(f"{step_idx + 1:>4}  {FIELD_NAMES[step_idx]:<22}  {r_ally:>7.3f}  {r_start:>8.3f}")
    print(f"  step 3 resonance: {trace[2]:.3f} | step 10 (synthesis) resonance: {trace[9]:.3f}")
    print("  -> synthesis now recovers fidelity via Invariant / Variant.\n")
    assert all(0.40 < r < 0.95 for r in trace), "maturation must stay bounded, no explosion"
    assert trace[9] >= DECISION_THRESHOLD, "synthesis must end above the decision threshold"
    assert trace[9] > trace[8], "synthesis must recover after the Opposition dip"
    print("[maturation trace] OK (bounded, synthesis recovers fidelity)\n")
    return trace


def _variable_T_tests():
    """
    Variable maturation time: known is fast, unknown is slow.

    Rule under test (see variable_maturation_T, fixed BEFORE running):
      cat, familiarity 1.00, no contradiction   -> T = 4
      partner, familiarity 0.84, no contradiction -> T = 6
      ally + weapon, contradiction 1.0          -> T = 10
      noisy cat, 40% noise, familiarity 0.55    -> T = 12

    What must hold:
      * T(known) < T(medium) < T(contradiction) < T(unknown)
      * synthesis at the variable T still ends above DECISION_THRESHOLD
        in every case (fast must not mean sloppy, slow must mean
        more mature, not just more expensive)
      * known saves energy vs the old fixed T=10: 4 steps = 16u vs 40u
      * unknown costs more than fixed T=10 (12 steps = 48u) but buys
        fidelity: at fixed T=10 the noisy cat recovers only to ~0.78,
        at T=12 it recovers to ~0.86
    """
    print("VARIABLE T TEST (known = fast, unknown = slow)")
    print(f"{'Case':<28} {'Fam':>5} {'Contra':>6} {'T':>3} {'ResAtt':>6} {'Energy':>6}")
    cases = []
    # Known: cat, full familiarity, no contradiction.
    wv, sig_cat = extract_phrase_vectors("a small cat sleeping on the wall")
    _, fam_cat, _ = evaluate_concept(wv)
    contra_cat = 0.0
    cases.append(("cat (known)", sig_cat, BASE_CORE["CATTINESS"], fam_cat, contra_cat, 4))
    # Medium: partner, familiarity 0.84, no contradiction.
    wv, sig_part = extract_phrase_vectors("a partner arrived bringing supplies")
    _, fam_part, _ = evaluate_concept(wv)
    cases.append(("partner (medium)", sig_part, BASE_CORE["ALLY"], fam_part, 0.0, 6))
    # Contradiction: ally + weapon, full familiarity but contradiction.
    wv, sig_contra = extract_phrase_vectors("an ally pointing a weapon at me")
    _, fam_contra, _ = evaluate_concept(wv)
    cases.append(("ally+weapon (contradiction)", sig_contra, BASE_CORE["ALLY"], fam_contra, 1.0, 10))
    # Unknown: cat signature with 40% noise, familiarity below threshold.
    noisy = add_noise(sig_cat, 0.40, seed=7)
    fam_noisy = resonance(noisy, BASE_CORE["CATTINESS"])
    cases.append(("noisy cat 40% (unknown)", noisy, BASE_CORE["CATTINESS"], fam_noisy, 0.0, 12))

    Ts = []
    for label, sig, anchor, fam, contra, expected_T in cases:
        T = variable_maturation_T(fam, contra)
        assert T == expected_T, f"{label}: T should be {expected_T}, got {T}"
        h, steps, _ = run_dialectic(sig, anchor, True, synthesis_step=T)
        assert steps == T, f"{label}: ran {steps} steps, expected {T}"
        res_att = resonance(h, anchor)
        res_sig = resonance(h, sig)
        print(f"{label:<28} {fam:>5.3f} {contra:>6.2f} {T:>3} {res_att:>6.3f} {steps * ENERGY_PER_STEP:>5.0f}u  (resSig {res_sig:.3f})")
        assert res_att >= DECISION_THRESHOLD, f"{label}: synthesis at T={T} must stay above threshold"
        Ts.append(T)
    assert Ts == sorted(Ts) and len(set(Ts)) == len(Ts), "T must strictly increase: known < medium < contradiction < unknown"
    # Energy: known saves 24u vs fixed T=10, unknown spends 8u extra.
    print("  -> T: 4 < 6 < 10 < 12, all syntheses above threshold")
    print("  -> known: 16u vs 40u at fixed T=10 (saves 24u, muscle memory)")
    print("  -> unknown: 48u vs 40u at fixed T=10 (costs 8u, buys fidelity 0.86 vs 0.78)\n")
    print("[variable T tests] OK\n")
    return Ts


def _emotional_regulator_tests():
    """
    Emotional regulator, in the chip itself (not only the dry test).

    Cases are peak sets, not phrases, so each emotion is isolated:
      fear alone:   threat 0.917, ally 0.52, fam 0.917 -> FEAR, T=10
      calm:         cat 1.000, threat 0.50, fam 1.000  -> CALM, T=4
      curiosity:    cat 0.615 (silhouette 20%), threat 0.50
                    -> CURIOSITY, explore T=12
      noise:        fam 0.537, threat 0.52 -> ROUTINE, no override
      routine:      ally 0.837, threat 0.51 -> ROUTINE, no override
    """
    print("EMOTIONAL REGULATOR TEST (fear / calm / curiosity / noise)")
    cases = [
        ("fear alone (threat 0.917)", 0.917, 0.0, 0.917,
         "FEAR/CONFLICT", True, False, 10),
        ("calm (cat 1.000)", 1.000, 0.0, 0.50,
         "CALM", False, False, 4),
        ("curiosity (silhouette 0.615)", 0.615, 0.0, 0.50,
         "CURIOSITY", False, True, 12),
        ("noise (fam 0.537)", 0.537, 0.0, 0.52,
         "ROUTINE", False, False, None),
        ("routine ally 0.837", 0.837, 0.0, 0.51,
         "ROUTINE", False, False, None),
    ]
    for label, fam, contra, p_threat, exp_emotion, exp_force, exp_explore, exp_T in cases:
        emotion, force, explore, t_reg = emotional_regulator(fam, contra, p_threat)
        print(f"  {label:<32} {emotion:<13} force={force} explore={explore} T={t_reg}")
        assert emotion == exp_emotion, f"{label}: emotion {emotion}, expected {exp_emotion}"
        assert force == exp_force, f"{label}: force {force}, expected {exp_force}"
        assert explore == exp_explore, f"{label}: explore {explore}, expected {exp_explore}"
        assert t_reg == exp_T, f"{label}: T {t_reg}, expected {exp_T}"
    print("[emotional regulator tests] OK\n")


def _negation_tests():
    """
    Negation VETO + contradiction flag, in the chip itself.

    Cases (chip core):
      "a small cat sleeping"      -> CATTINESS, no veto, no flag
      "a partner arrived ..."     -> ALLY, no veto, no flag
      "an ally pointing a weapon" -> ALLY, no veto, no flag
      "not cat"                   -> UNKNOWN, vetoed CATTINESS, no flag
      "not ally"                  -> UNKNOWN, vetoed ALLY, no flag
      "an ally is not a friend"   -> UNKNOWN, vetoed ALLY, flag True
    The flag case is a contradiction, not an absence: run_flow
    synthesises on it at T=10 instead of discarding the signal.
    """
    print("NEGATION TEST (VETO + contradiction flag)")
    cases = [
        ("a small cat sleeping on the wall", "CATTINESS", (), False),
        ("a partner arrived bringing supplies", "ALLY", (), False),
        ("an ally pointing a weapon at me", "ALLY", (), False),
        ("not cat", "UNKNOWN", ("CATTINESS",), False),
        ("not ally", "UNKNOWN", ("ALLY",), False),
        ("an ally is not a friend", "UNKNOWN", ("ALLY",), True),
    ]
    for phrase, want, want_vetoed, want_flag in cases:
        wv, _ = extract_phrase_vectors(phrase)
        name, res, attr, neg, flag, vetoed = evaluate_concept_full(wv)
        print(f"  {phrase!r:<38} -> {name:<9} res {res:.3f} "
              f"neg {neg:.3f} vetoed={list(vetoed)} flag={flag}")
        assert name == want, f"{phrase!r}: {name}, expected {want}"
        assert tuple(vetoed) == want_vetoed, (
            f"{phrase!r}: vetoed {vetoed}, expected {want_vetoed}")
        assert flag == want_flag, (
            f"{phrase!r}: flag {flag}, expected {want_flag}")
        if want_flag:
            # Batch 1: a real contradiction synthesises TOWARD the
            # vetoed concept, not toward the fallback vector.
            assert attr is not None and attr == BASE_CORE[want_vetoed[0]], (
                f"{phrase!r}: attractor must be the vetoed concept")
        else:
            assert attr == (BASE_CORE[name] if name != "UNKNOWN" else None), (
                f"{phrase!r}: attractor mismatch")
    print("[negation tests] OK\n")


# =====================================================================
# 7. ENTRY POINT
# =====================================================================
if __name__ == "__main__":
    _sanity_tests()
    print()
    _silhouette_tests()
    _maturation_trace()
    _variable_T_tests()
    _emotional_regulator_tests()
    _negation_tests()
    run_flow()
