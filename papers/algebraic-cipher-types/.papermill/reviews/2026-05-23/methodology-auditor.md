# Methodology Auditor Report

**Date**: 2026-05-23
**Reviewer role**: Experimental design, statistical rigor, reproducibility.

## Summary

The 2026-04-30 experimental rerun closed all four prior major methodology gaps (M2/M3/M4/M5 from the 2026-04-13 review). Tables 1, 2, and 3 now report mean plus or minus one standard deviation across five seeds. The 2026-04-30 verification verified all numerics. I re-verified the table arithmetic and the methodology setup; both hold.

The headline finding (AND-chain FPR divergence by 35x at k=3, 12,160x at k=5, while OR chains stay within 10% of theory) is supported by the experimental setup and statistically meaningful. The structural explanation (deterministic cipher map composed with itself breaks the independence assumption underlying the Bernoulli prediction) is logically correct.

## Findings

### Strengths

1. **All three tables report mean and standard deviation across multiple seeds**. The seed-search failures for the intermediate granularity level (n=2 successful of 5 attempted) are honestly reported in the prose and in the table caption (line 1512).

2. **Hardware spec line is present** (line 1400). All timings reported on the same hardware (x86_64, single-threaded, Python 3.12).

3. **Reproducibility script archived**: per state.md, the driver is `experiment_paper_tables.py` in the cipher-maps sibling repo, with output saved to `docs/paper-numbers.md`. The handshake is documented.

4. **Table 1 baseline framing is correct**. "Plaintext baseline = 1.00/1.00 by construction" reflects that the cipher Boolean type is a sound over-approximation (no false negatives by construction; false positives quantified by p_T). This is not a measured comparison, it is a structural invariant, and the table caption is clear about that.

5. **Table 2 internal arithmetic re-verified**:
   - AND theoretical FPRs: p_T^k for p_T=0.05, k=1..5: 5e-2, 2.5e-3, 1.25e-4, 6.25e-6, 3.125e-7. Matches table exactly.
   - OR theoretical FPRs: 1 - 0.95^k for k=1..5: 0.05, 0.0975, 0.142625, 0.185494, 0.226219. Matches table exactly.
   - Ratios spot-checked: AND k=5: 0.0038 / 3.125e-7 = 12,160 (correct).

### Concerns

#### MIN-3 (NEW). The "1000 trials per seed" for Table 2 deserves a power analysis note.

- **Location**: §7.3, Table 2 caption (line 1457-1459) and surrounding prose.
- **Quoted text**: "FPR through Boolean chains, 200-document subset, 1{,}000 trials per seed, n_text{seeds} = 5."
- **Problem**: At k=5, theoretical FPR is 3.125e-7, so 1000 trials gives an expected count of 0.0003 false positives under the Bernoulli model, that is, vanishingly few. The empirical FPR of 0.0038 corresponds to about 3.8 false positives per 1000 trials. Over 5 seeds with SD = 0.0029, this is consistent with about 4 +/- 3 FPs per seed. The variability is high (SD of 0.0029 vs. mean of 0.0038 means coefficient of variation about 76%). The 12,160x ratio is real and qualitatively unmistakable, but the order-of-magnitude framing is more honest than three-significant-figure precision would suggest. The current display (Empirical FPR 0.0038 +/- 0.0029) is honest but not framed in a way that draws attention to the variability.
- **Suggestion**: Add a sentence after Table 2 or in the structural-explanation paragraph that says: "At k=5, the small expected FP count under the Bernoulli model (about 0.3 FPs across 1000 trials) means the 12,160x ratio is dominated by a few-FP-per-seed empirical floor; the qualitative claim ('exceeds Bernoulli prediction by orders of magnitude') is robust, the specific multiplier is sensitive to trial count and would tighten with more trials." This is responsible reporting of an effect that is structurally real but quantitatively noisy.
- **Severity**: Minor. Not a defect, just a candor improvement.

#### MIN-4 (NEW). Table 3's seed-search failure (n=2 successful out of 5) leaves intermediate-level statistics weak.

- **Location**: §7.3, Table 3 row "Intermediate" (line 1520).
- **Quoted text**: "Intermediate (3 groups, $n = 2$) & $1.67 \pm 1.16$ & $138$\,B & $7.4$ & $3$"
- **Problem**: With n=2, the SD is computed from two data points and is not meaningful. Build time 1.67 +/- 1.16 with n=2 is essentially "two attempts gave [a, b]". The space (138B) and bits/elem (7.4) appear to be reported without per-seed SDs.
- **Suggestion**: Either (a) report the two raw build-time values explicitly ("1.67s and X" or "[a, b]"), or (b) increase n by re-trying with different seed offsets until 5 attempts succeed (the seed-search backend can be retried with new seeds). The latter is the right fix; the former is the honest minimum.
- **Severity**: Minor.

#### MIN-5 (CARRY-OVER). Noise-budget asymptotic per-step T factor (MIN-4 of 2026-04-29) still unaddressed.

- **Location**: Proposition 6.4 (Noise unreliability), lines 1318-1341.
- **Problem**: Cited as "acceptable for this venue (PLAS / IACR ePrint / arXiv all tolerate this level of asymptotic accounting)" in the 2026-04-30 review. Re-confirming this assessment.
- **Severity**: Minor (carry-over).

### Confirmed sound

- Five-seed averaging methodology is appropriate.
- Plaintext baseline framing is correct.
- Hardware spec and reproducibility script linkage are in place.
- The structural explanation for the AND/OR asymmetry (lines 1480-1497) is logically and methodologically sound.
- The counter-intuitive finding for Table 3 (leaf annotations use less raw space than root: 140B vs 694B) is correctly explained by smaller per-component domains and is physically reasonable.

## Recommendation

The methodology is sound. The minor concerns are about candor and presentation, not about the validity of the findings.
