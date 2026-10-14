# Fixed-geometry Ribbon deletion certificates: primary-source boundary

Alexander Richard Towell. Internal review, 2026-10-13. Worktree baseline
`0f02543`; pinned native source `be92fa6f1ea982f0758851e830e3a9aee94ee357`.
This supplements the native-law dossier, derivation, and prior-art review. It
does not change their observations or establish a new native experiment.

**Judgment:** reuse of coefficient data, packed parity evaluation, affine-leaf
Fourier expansion, and signed subtraction are established computational or
elementary algebraic ingredients. Exact signed evaluation is the matched known
baseline. The defensible narrowed target is a measured, decoder-aware finite
family certificate with explicit cache reuse and cancellation savings. Neither
certificate A nor candidate B currently supports a foundational novelty claim.

## 1. Source and assumption matrix

The adjacent `fixed-geometry-source-records.json` records access and inspection
depth. Previously catalogued IDs are reused without editing the global catalog.

| Source | Inspected technical overlap | Boundary for this task |
|---|---|---|
| [Ribbon, JACM 2026](https://publikationen.bibliothek.kit.edu/1000191446/177619178), `ribbon2026` | Sections 2 and 7.2: localized coefficient rows, forced first coefficient, interleaved solution columns, population-count extraction of result bits. | The representation slices the stored solution across cells; our bank slices query coefficients across keys. The change of orientation is ordinary matrix transposition/bit slicing. Its random construction/filtering law does not certify a fixed deterministic finite query law. |
| [Dietzfelbinger–Walzer, ESA 2019](https://drops.dagstuhl.de/storage/00lipics/lipics-vol144-esa2019/LIPIcs.ESA.2019.39/LIPIcs.ESA.2019.39.pdf), `random-band2019` | Sections 1.2 and 3: retrieval is a banded binary scalar product, with bit-parallel AND/XOR and parity operations; retries retain a successful hash identifier. | Nonmember answers are unrestricted. Construction complexity is not the cost of auditing every artifact on a finite key population. |
| [Biham, CS0891/FSE 1997](https://download.openwall.net/pub/projects/john/contrib/bitslice-des/biham/cs0891.ps.gz), `bitslice-des1997` | Author's original text, sections 1–2: transpose independent instances into bit planes, execute Boolean gates in machine-word parallel, include representation-conversion overhead. | Applies to the coefficient-bank evaluator as a standard implementation pattern; no Ribbon deletion or statistical certificate theorem. Original author links failed; the preserved original PostScript was inspected after conversion. |
| [Serre–Püschel, arXiv v1 2017](https://arxiv.org/pdf/1710.08029), `walsh-algorithms2017` | Section 1.1, equations (1)–(3): character matrix and recursive factorization into stages of butterflies. | Dense transformation presumes a supplied table on the Boolean cube. Our input is a finite list of coefficient samples; histogram construction, dimension reduction and exponential table size must be charged. |
| [Naor–Naor, 1993](https://www.wisdom.weizmann.ac.il/~naor/PAPERS/bias.pdf), `small-bias1993` | Section 2, Theorem 2.1/proof; section 4, Lemma 4.1: parity coefficients, Fourier distance bound, pullback through linear maps. | Supplies certificate A's tools, not a bias guarantee for the pinned mixer. The source's distance convention is L1, twice TV here. |
| [Carlet, author-hosted technical monograph](https://www.math.univ-paris13.fr/~carlet/book-fcts-Bool-vect-crypt-codes.pdf), `carlet-boolean2021` | Section 2.3: butterfly algorithm, Proposition 10, Lemma 4, Corollary 4; subspace-indicator transform, affine translation, inversion. | Author technical reference, not a claim of original priority. Supports standard affine-character machinery; local prefix specialization is elementary. |
| [McSherry et al., CIDR 2013](https://www.cidrdb.org/cidr2013/Papers/CIDR13_Paper111.pdf), `differential-dataflow2013` | Sections 3.1–3.2 and aggregation discussion in 4.2: weighted collections, retained signed differences, count/sum maintenance. | Direct computational analogue of consolidating signed terms before aggregation. Does not give our norm bound or assure sparse changes after Ribbon rebuilds. Its general iteration machinery is unnecessary here. |

The random-band and Ribbon sources give the closest retrieval operations; the
Fourier and bit-slicing sources give the closest evaluation baselines. The
generic incremental source explains why signed difference reuse should not be
presented as a new general method. No cited source was inspected as an entire
literature or theorem corpus.

## 2. Actual shared input and cost model

For each group fix the literal mapper `q -> (S(q),C(q))`, tail width `b=63`,
physical cell count `M`, returned seed, and finite weighted key law `D`.
Artifacts in the group may have different physical words, logical rows, spans,
and decoder-visible masks. For the pinned implementation, identical returned
seed and `M` identify the mapper only while the mapper implementation and
configuration are held fixed. Requested seeds are not returned seeds.

Let `N_s` be the number of query records at start `s`, `N=sum_s N_s`, `K` the
number of admissible starts, and `omega` the machine word width. Store each tail
coordinate as a packed bit vector over records at that start. Coefficient
mapping and transposition happen once per group. A straightforward bank needs
`bN` bits plus start/weight metadata and `O(bN)` bit placements; hashing costs
also depend on total input-key bytes. Do not describe this as artifact-free
constant preprocessing.

For equiprobable records the unconditioned character count is

`J_s(h)=sum_{q:S(q)=s} D(q) (-1)^(h dot C(q))`.

XOR the selected bit planes and population-count the resulting vector. A
fresh sparse mask costs `O((|h|+1) ceil(N_s/omega))` word operations with a
simple implementation. `J_s(0)=p_s` is exact without a parity evaluation.
Cache entries keyed by `(returned_seed,M,start,mask)` are valid only inside a
namespace containing the mapper version/configuration and query-law digest.
Duplicate key records may be aggregated if their weights are preserved.
Arbitrary weights require a weighted reduction; popcount alone is insufficient.
Grouping equal weights or using integer multiplicities are explicit alternatives.

Only cache misses inspect bank records. Hits still incur mask generation,
dictionary operations and certificate aggregation. Certificate A with artifact
rank `r` requests at most `K(2^r-1)` raw functional masks. A naive mask-generation
cost is `O(K b (2^r-1))`; Gray-code/linear-map implementations can share work.
Decoder B instead depends on prefix-constraint ranks below, not necessarily `r`.
Across `A` artifacts the cache cost depends on the union of demanded masks,
not automatically one artifact's mask count. This union can keep growing.

**Matched exact baselines must receive the same bank.** They include cached
signed parity sums followed by exact leaf evaluation; direct packed evaluation
of the decoder's required output-prefix bits followed by leaf counts; and, when
small enough, a histogram plus fast Walsh transform. A scalar baseline that
rehashes all keys for every artifact would measure preprocessing reuse against
an avoidable implementation cost.

For a transform baseline let `k_s` be the dimension of the span of all demanded
masks at start `s`. Map each coefficient record to its `k_s` basis parities,
construct a weighted histogram with `2^k_s` entries, and transform it. This costs
basis evaluation/histogram construction plus `O(k_s 2^k_s)` additions and
`O(2^k_s)` storage. The transformed table answers every demanded mask by its
basis coordinates. The dimension can approach 63 even when each individual
artifact has small rank; a full `2^63` transform is not a practical comparison.
Sparse cached evaluation is the corresponding baseline when the table is large.
Integer counts are exact but require enough count bits; rational weights have
their own bit-complexity. These are local cost deductions, not claims of optimality.

## 3. Certificates A and B

Certificate A is the existing derivation's `g/R/B` raw bound, geometric-plus-
residual variant, decoder minimum, and triangle transfer. The reusable bank
changes its evaluation cost. It does not change the theorem or prove the
needed conditional biases small. An exact signed reconstruction from the same
bank remains ordinary Fourier evaluation.

For B, fix a distinct decoder leaf `y` with prefix `p_y` of length `d_y`.
At start `s`, let `x_E,s,y` be the prefix of the forced physical word and let
`H_E,s,y` be the `d_y by b` matrix of prefixes of its tail words. The indicator
of this leaf is exactly

`f_E,s,y(c)=2^-d_y sum_{t in F2^d_y} (-1)^(t dot (p_y+x_E,s,y)) chi_(H_E,s,y^T t)(c)`.

This identity is a product of the elementary bit-equality indicators. It is
also the standard character expansion of affine constraints. Define
`alpha_E,s,y(h)` by **summing** the displayed signed coefficients with equal
mask `h`. The canonical map may be empty if the constraints are inconsistent.
Otherwise, if `k=rank(H_E,s,y)`, it contains `2^k` coefficients of magnitude
`2^-k`. Deduplicating without summing signed contributions is incorrect.
Thus shallow/coarse leaves can avoid raw rank's exponential dependence.

On a shared mapper define `d_s,y(h)=alpha_0,s,y(h)-alpha_E,s,y(h)`.
Then the signed actual leaf difference is exactly

`DeltaP_y=sum_s,h d_s,y(h) J_s(h)`.

Equal coefficients for the same actual `(start,mask)` cancel before any bound.
Same mask with a different coefficient, or at another start, does not cancel.
Equal aggregate input spans are unnecessary; actual shared coefficient law is
necessary. Canonical tables cost space proportional to their retained terms;
merging two sparse tables costs their combined sizes with suitable dictionaries
or sorted maps. The expensive initial expansion still has to be charged.

Let `q_E,y=sum_s alpha_E,s,y(0)p_s` be the fair-tail geometric leaf law and
`u_E,y=dec_*Uniform(W_E)(y)` the span-reference leaf law. Let
`epsilon_s(h)>=|J_s(h)|` cover every retained nonzero difference mask, and put

`T_E=1/2 sum_y [ |(q_0,y-q_E,y)-(u_0,y-u_E,y)| + sum_s,h!=0 |d_s,y(h)| epsilon_s(h) ]`.

Writing actual deletion TV as `A_E` and span-reference deletion TV as `L_E`,
the reverse triangle inequality gives **`|A_E-L_E|<=T_E`**. Proof: subtract
the reference signed difference from `DeltaP`, separate its constant term,
bound its nonconstant character terms, and take half its leaf L1 norm. Every
leaf identity is retained. Zero-weight starts contribute zero.

For the *same leafwise L1 bounds and envelopes*, this subtraction bound is no
larger than separately bounding each artifact's reference error and adding:
`|a-b|<=|a|+|b|` applies to geometry and each mask coefficient. This does not
establish dominance over A's raw energy bound or its mixed minimum. Keep the
minimum over justified certificates. Retaining known signed `J` for selected
terms and bounding the rest is valid but should be called partial exact
evaluation with a residual bound. Using all signed `J` makes exact evaluation
of the leaf law; it is not a new statistical predictor.

## 4. Limits and novelty decision

Local exhaustive arithmetic checked 64 reduced-band layouts, 768 affine-leaf
indicator cases, and all 4,096 layout pairs under one fixed skewed coefficient
law. The displayed transfer bound held throughout; it was strictly smaller
than the corresponding separate leafwise L1 bound on 1,778 pairs. This is a
finite algebra sanity check with exact fractions, not evidence of native
performance, hash quality, logical rebuild realizability or broad coverage.
The original key universe and artifacts were not regenerated for this review.

Common mapper reuse does not imply sparse physical changes after deletion.
Elimination may propagate globally. Identical nonvisible word changes can
cancel completely for the decoder; distinct visible changes may produce
disjoint masks and no savings. Rebuilds changing `M` or returned seed require
separate banks. Failed/empty builds remain outside the successful finite-family
contract. A bank over realized masks certifies that declared family; future
artifacts require coverage of their new masks. No randomness or independence
is supplied by caching.

Report preprocessing time, peak memory, generated/canonical/difference term
counts, distinct cache misses and hits, fresh word scans, per-artifact work,
exact actual TV, A, B, and exact shared-bank baseline time. Include pairs with
physically different artifacts in the same mapper group. State whether the
bound or evaluator wins, and separate amortized from total cost. A tighter
bound alone is a useful elementary refinement, not proof of a new algorithmic
complexity class or a new security definition.

Fresh searches covered Ribbon reusable/batched queries, banded parity
operations, linear-query/Walsh preprocessing, bit slicing, and signed incremental
aggregation. Several hits were irrelevant or inaccessible. Absence of an exact
matching title supplies no priority evidence. The current novelty judgment is
**standard ingredients plus an elementary task-specific reduction; any stronger
research contribution remains contingent on a matched, reproducible advantage**.
