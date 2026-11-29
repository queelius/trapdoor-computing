# Focused foundations and hash-construction contribution audit

Date: 2026-10-13. Read-only review; no repository edits, archival builds, or archive execution. The strongest remaining candidate is a constrained construction-cost problem with separate error outcomes, not a new general theory of Bernoulli computation or entropy-optimal hashing. Several exact local calculations are useful, but important statements still exceed what they establish.

## Coverage and provenance

`W` below means `/home/spinoza/.codex/worktrees/9c46/trapdoor-computing-oai`; `O` means `/home/spinoza/github/trapdoor-computing-oai`. Unqualified evidence paths are relative to W.

Full source reading:

- `foundations/bernoulli-model.md` (322 lines), `foundations/noisy-gates.md` (156), and `foundations/trapdoor-boolean-algebra.md` (800, including the incomplete C++ sketches).
- `papers/crypto-perf-hash/paper/paper.tex` (1001 lines, all live sections and appendix; commented algorithms also inspected) and `paper/references.bib` (97 lines).
- `monograph/book/chapters/ch06-boolean-algebra.tex` (234), `ch11-hash-constructions.tex` (128), and `appendices/app-a-bernoulli.tex` (109).
- Root `CLAUDE.md`, crypto-perf-hash and monograph local `CLAUDE.md`; `ECOSYSTEM-TRIAGE.md`.

Selective cross-checks:

- Canonical `formalism/cipher-map-formalism.md`: correctness/space/Bernoulli correspondence and Boolean construction, especially lines 105–183 and 296–361; consistency log's resolved composition item C-12, lines 147–156. These checks distinguish unrecorded issues from already documented intersection/composition corrections. `research/novelty-assessment.md` lines 76–100 checked to avoid re-proposing generic channel contracts.
- O's `FUTURE-RESEARCH.md`: lines 1–230 read; remaining headings/source lists searched. Its type-tag/orbit/Turing-machine proposals were not audited here because they belong to other corpus families.
- O's `.archive/algebraic_cipher_types-legacy/ARCHIVED.md` read in full; `.papermill/proofs/proof-inventory-2026-03-19.md` lines 1–220 read, remaining claim headings searched. Inventory judgments were treated as leads, not mathematical evidence.
- Under O's `.archive/oblivious-computing-deprecated/`, root guidance read. Matching historical sources read in full: `research/bernoulli_data_type/include/bernoulli_bool/bernoulli_boolean.hpp` (90), `include/rate_span.hpp` (119), `include/hash_set/hash_set_lvl2_builder.hpp` (206). Read `papers/bernoulli_maps/sections/singular_hash_map.tex` lines 1–250 selectively, particularly the rate-distortion and search discussion at 61–118. Those paths below use abbreviation `OLD/` for O's `.archive/oblivious-computing-deprecated/research/bernoulli_data_type/`.

Not covered: Mathematica notebooks, archived PDFs/HTML exports, other Bernoulli manuscripts, current Python implementation, paper build/layout, or exhaustive literature search. Local mathematical checks used independent Python exact enumeration and finite sums, not historical code. No unit/integration suite was run because nothing was implemented or changed.

## Five findings

### 1. Seed-search accounting is salvageable; the maximum-entropy/optimality proof is not

**Evidence.** `papers/crypto-perf-hash/paper/paper.tex:479` explicitly calls replacing an expectation of a logarithm by the logarithm of an expectation a fix; lines 482 and 529 continue to identify these unequal quantities. Lines 530–551 call the enumeration of all finite bitstrings prefix-free and equate entropy with stored length. In contrast, appendix lines 919–976 contains the correct geometric bit-length law.

**Validity.** Under independent trials with success probability p, Q is geometric on positive integers and L=floor(log2 Q), so

`P(L=l)=(1-p)^(2^l-1) [1-(1-p)^(2^l)]`,

`E[L]=sum_{j>=1}(1-p)^(2^j-1)`.

At p=1/2 these give E[L]=0.632843..., log2 E[Q]=1, and H(Q)=2. These are three different quantities. All finite bitstrings are not prefix-free: even `0` is a prefix of `00`, and the enumeration includes the empty string. Randomizing within a length makes the string uniform *conditional on that length*: H(seed)=H(L)+E[L], not E[L]. A length delimiter or external framing has a real accounting role. The asymptotic per-key formula can survive an O(1) total correction for one seed; that does not repair exact equalities or omitted per-bucket overhead.

There is also a concrete oracle mismatch: lines 331–332/621 truncate to ceil(log2 N) bits and reduce modulo N, but lines 410–434 assume uniform N-way outputs. For N=m=3, residues have probabilities (1/2,1/4,1/4), up to permutation, giving success probability 3/16, not 2/9. Use unbiased range reduction and unambiguous, domain-separated `(key, seed)` inputs before applying the geometric model.

**Novelty.** The correct leading MPHF storage law, geometric seed coding, and practical encoding overhead are prior art. CHD §3 explicitly uses Jensen's inequality; RecSplit §5.4 analyzes Golomb–Rice seed codes. The local appendix is a useful exact finite-size calculation, not evidence for a new entropy theorem. [CHD](https://sources.debian.org/src/cmph/2.0.2-3.1/papers/esa09.pdf), [RecSplit](https://arxiv.org/pdf/1910.06416).

### 2. A useful exact partition invariant exposes the construction-time tail

**Evidence.** `papers/crypto-perf-hash/paper/paper.tex:738` gives bucket success probabilities; lines 760–786 assert that small buckets have probabilities near one and small variance. Lines 766–779 again treat log expected index as actual encoded length.

**Validity.** Conditional on fixed bucket sizes s_l, uniform outputs into N slots, and fresh oracle inputs, with a_l=sum of earlier bucket sizes,

`p_l=(N-a_l)_(s_l)/N^(s_l)` and `product_l p_l=(N)_m/N^m`.

Thus total **surprisal** `sum_l -log2 p_l` is independent of the partition and order, for every partition, not just in the singleton limit. Construction cost `sum_l 1/p_l` is very different. At minimal load N=m, the final bucket of size s has `E[T_last]=m^s/s!`; s=1 already gives m trials. All singleton buckets require m H_m trials with variance `m^2 H_m^(2)-m H_m`, of order m², not O(m). At m=8, partitions into sizes 1, 2, 4, and 8 give expected total trials approximately 21.743, 40.610, 173.105, and 416.102, while their total surprisal remains 8.701 bits. This is a useful explanation of what splitting does and does not save.

Also, the load-factor adjustment example at line 840 cannot reduce outside-key collisions: for an injection g, `g(h(x))=g(h(y)) iff h(x)=h(y)`. A larger declared codomain alone changes neither occupied image nor collision events; it also conflicts with the paper's original image-based load definition (lines 242–246).

**Novelty.** The local two-level algorithm closely follows CHD's Algorithm 1, including descending bucket order and stored search indices. CHD already warns about the minimal-load coupon-collector tail. RecSplit's Theorem 1 gives a related product-probability invariant for recursive splitting. These are strong overlaps, not merely similar terminology. A contribution would need a different constrained objective or new bound beyond these mechanisms. [CHD](https://sources.debian.org/src/cmph/2.0.2-3.1/papers/esa09.pdf), [RecSplit](https://arxiv.org/pdf/1910.06416).

### 3. Dense signatures and one-bit images need different, task-specific error laws

**Evidence.** Dense independent hash bits and the valid single-level FPR appear at `foundations/trapdoor-boolean-algebra.md:302` and 343–405. Its two-level approximation is at 483–508 and is repeated as a formula in the canonical spine at line 337. The monograph instead defines *one-bit* hashes at `monograph/book/chapters/ch06-boolean-algebra.tex:27`, while using a fill factor |A|/2^n at lines 156 and 207.

**Validity.** For B bins, d payload bits, and k stored keys, an independent external query sees K~Binomial(k,1/B) occupants. The exact dense-signature FPR is

`E[(1-2^(-K-1))^d]`,

not `(1-2^(-k/B-1))^d`. With k=B=8 and d=32, the exact answer is 0.01427456, versus 0.0001004524 in the mean-substitution formula, a factor of 142.10. This is not uniformly an upper/lower-bound relation; k=1,B=2,d=1 reverses its direction. A fully enumerated 512-outcome check for k=B=d=2 gives exactly 137/256, agreeing with the mixture formula.

Set overlap also matters. For dense signatures let a=|A\B|, b=|B\A|, c=|A∩B|. The bit-subset test has probability `[1-2^(-(b+c))(1-2^(-a))]^n`. Equality subtracts both directional mismatch probabilities *inside* the bracket, then raises to n. The blog's size-only subset law at lines 434–475 loses overlap and wrongly multiplies the two dependent subset events. Exact enumeration verified the corrected laws for all 26 nonempty triples a,b,c in {0,1,2}.

For the monograph's one-bit construction, membership FPR is instead `1-(1-1/n)^k`; n is the number of slots, not 2^n. Complement's membership behavior and bit-image fidelity must be distinguished. In a finite surjective hash universe, even nested sets need not have monotonically increasing complement-image gap: four elements hashing as (0,0,1,1) give gap sizes 0,1,0,1,0 as they are inserted. This refutes the unqualified monotonic claim at ch06:129–146. Larger universe size also does not itself imply surjectivity, contrary to the proof at 135–138.

**Novelty.** These are corrective occupancy/overlap calculations and a model distinction, not yet a new data structure. Potential value lies in an analysis derived from actual operator and hash structure that predicts task error. No novelty inference is made from the unsuccessful retrieval of the blocked-Bloom-filter paper; that paper remains a comparison to complete before any publication claim.

### 4. The entropy-plus-noise storage law is established approximate-map theory; positive distortion changes the problem

**Evidence.** `monograph/book/chapters/ch11-hash-constructions.tex:70` fixes region sizes proportional to output probabilities while allowing eta>0; lines 95–111 claim the unchanged storage floor is achieved. `appendices/app-a-bernoulli.tex:75` identifies all wrong codeword outcomes with FNR. Historical `OLD/papers/bernoulli_maps/sections/singular_hash_map.tex:66` explicitly considers construction-time/rate-distortion tradeoffs, but lines 80–101 use one binomial point mass instead of a threshold tail and have sign/entropy inconsistencies.

**Validity and overlap.** Talbot & Talbot's *Bloom maps*, Theorem 1, already gives `log2(1/epsilon)+H(p)+o(1)` for maps correct on stored keys. Their Theorem 2 separately accounts for outside false positives, stored-key erasures, and stored-key misassignments, with distortion-dependent terms. Therefore eta=FNR only fits constructions in which every incorrect stored answer is an erasure; a wrong valid label is a different outcome. The relevant p for that counting bound is the stored-label histogram, not arbitrary query traffic. [Bloom maps](https://arxiv.org/pdf/0710.3246).

The chapter's described MPHF-plus-value-array also lacks enough machinery to imply its FPR: four uniform slots with two member slots produce FPR 1/2, not the 10^-3 claimed at ch11:59–65. A fingerprint or specified larger acceptance mechanism is required. This is a gap in the chapter's description, not a tested allegation about the current library.

**Candidate insight, verified locally with exact dyadic masses.** A positive *global* error allowance can change the best seed-search region allocation. For label counts (7,1), total accepted mass epsilon=1/2, and permission for one incorrect key, allocating masses epsilon·(7/8,1/8) gives per-seed success 20588575/4294967296 = 0.004793651. Allocating epsilon·(63/64,1/64), with both labels still represented in a 7-bit output space, gives 532637715318471/72057594037927936 = 0.007391833, reducing expected trials from 208.61 to 135.28. At zero errors the histogram-proportional allocation is optimal. Thus retaining that allocation under positive error budgets needs justification. This is a construction-specific optimization lead, not a novel rate-distortion principle: Shannon already treats arbitrary distortion matrices and unequal error costs. [Shannon](https://gwern.net/doc/cs/algorithm/information/1959-shannon.pdf).

### 5. Whole-function noise, per-input noise, and posterior confidence are not interchangeable types

**Evidence.** `foundations/bernoulli-model.md:207` correctly distinguishes applying an exact function to noisy inputs from sampling a noisy function. But its function confusion matrix at 232–241 conflicts with the product calculation at 252–259. `foundations/noisy-gates.md:101` has correct conditional AND cases under independent input errors, while lines 113–130 describe them as confidence after observing the output. `OLD/include/bernoulli_bool/bernoulli_boolean.hpp:39` itself recognizes the forward/posterior distinction; its operator sketches do not establish a sound propagation implementation. `OLD/include/rate_span.hpp:27` ignores its third argument, so even that interval prototype is not validation evidence.

**Validity.** In the four-function symmetric channel with off-diagonal mass epsilon/3, each input of the sampled identity function is correct with probability `1-2epsilon/3`; both are correct with probability `1-epsilon`. At epsilon=1/2, these are marginals 2/3, product 4/9, and actual joint probability 1/2. The channel is not a product of its pointwise channels. A fixed sampled function also repeats the same answer on a repeated input. Separately, `P(observed output | latent input)` is not `P(latent output | observed output)` without a prior. These counterexamples specify a semantic mismatch beyond the already audited generic composition-bound issue.

**Novelty.** The distinction is valuable for type/API contracts, but broad noisy-computation or encoded-regime claims are prior art. Pippenger's 1985 paper, §2, already defines decoded correctness over an arbitrary representation domain A with interpretation h:A→Bool, and separates perturbations from approximation guarantees. A new contribution would need a tractable, sound analysis for the actual static hash artifacts, not just the Bernoulli renaming. [Pippenger](https://www.mit.edu/~6.454/papers/pippenger.pdf).

## Primary-source records

All five below were inspected as actual paper PDFs through web tools, not inferred from search snippets. Coverage is deliberately selective.

| Source | Inspection scope | Closest overlap |
|---|---|---|
| **Djamal Belazzougui, Fabiano C. Botelho, Martin Dietzfelbinger (2009), _Hash, Displace, and Compress_**, ESA; [paper](https://sources.debian.org/src/cmph/2.0.2-3.1/papers/esa09.pdf) | PDF pp. 1–6: lower bounds, random-function assumptions, Algorithm 1, beginning of analysis/heavy buckets; experiment table vicinity | Essentially the two-level construction skeleton; geometric indices, compression/access overhead, minimal-load construction tail. Local bibliography already cites it, but does not adequately distinguish the local result. |
| **Emmanuel Esposito, Thomas Mueller Graf, Sebastiano Vigna (2020; 2019 preprint), _RecSplit: Minimal Perfect Hashing via Recursive Splitting_**, ALENEX; [paper](https://arxiv.org/pdf/1910.06416) | §§4–5 and selected §§6–7, PDF pp. 3–7: construction, bijection search, Theorem 1 invariance, seed coding, avoiding correlations | Recursive seed search, invariant success-product/space budget, explicit coding and construction costs. |
| **David Talbot, John Talbot (2007 preprint), _Bloom maps_**; [paper](https://arxiv.org/pdf/0710.3246) | §§1–2 and Theorems 1–2/proof of Theorem 1; §3 construction/erasure remark; selected appendix proof counting constraints, PDF pp. 11–13 | Exact entropy-plus-FPR expression; output-frequency-sensitive encoding; distinct erasures/misassignments and distortion-dependent storage bounds. |
| **Nicholas Pippenger (1985), _On Networks of Noisy Gates_**, FOCS; [paper](https://www.mit.edu/~6.454/papers/pippenger.pdf) | Introduction and §2, PDF pp. 1–3, especially representation regimes and strong/weak correctness definitions | Noisy stochastic gates on arbitrary interpreted representation domains; meaningful decoded task accuracy predates these notes. |
| **Claude E. Shannon (1959), _Coding Theorems for a Discrete Source With a Fidelity Criterion_**, IRE International Convention Record; [paper](https://gwern.net/doc/cs/algorithm/information/1959-shannon.pdf) | Reprint pp. 325–333 (PDF pp. 1–9): distortion matrices, unequal costs, R(d), product sources, Theorem 1 and proof | Task-weighted distortion versus exact symbol fidelity; optimizing coding under permitted error is established theory. |

Attempted but not fully retrieved: Putze, Sanders & Singler, *Cache-, Hash- and Space-Efficient Bloom Filters* (KIT author listing and search record found; linked paper fetch failed). It is not counted as inspected evidence. No claim of absence of prior art follows.

## Best narrowly falsifiable next target

**Optimize seed-search cost for two-label acceptance maps under a specified stored-key distortion constraint.** Fix n0,n1, an output width w, epsilon, positive region masses alpha0 and alpha1 that are multiples of 2^-w and sum to epsilon, and a maximum d incorrect stored keys. With independently domain-separated oracle trials, the exact success probability is

`P_alpha = sum_{i+j >= n0+n1-d} Bin(n0,i;alpha0) Bin(n1,j;alpha1)`.

The concrete target is to characterize the maximizing allocation and its transition away from alpha_y=epsilon·n_y/n, first for two labels, then compare global-error and per-label-error constraints. Report both expected trials 1/P_alpha and the exact expected seed length from finding 1, plus codec/length metadata; do not identify either with an unrestricted storage lower bound.

The (7,1) example above already falsifies universal optimality of histogram allocation for positive global distortion. A successful research result must add a useful exact characterization, asymptotically tight exponent, or constrained algorithm beyond standard rate-distortion/random-coding calculations. A negative result that it reduces completely to known coding optimization is an acceptable stopping condition. This is narrower and better supported than proposing a new general Bernoulli formalism.
