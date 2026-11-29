# Future Research: Salient Ideas Mined from the Notebook

This file lives at `~/github/trapdoor-computing/FUTURE-RESEARCH.md`
(monorepo root) as of the 2026-04-29 archive of the C++ notebook.
**All bare relative paths (`include/...`, `src/...`, `.papermill/...`)
in this document refer to files inside the archive at
`.archive/algebraic_cipher_types-legacy/`** (formerly
`papers/algebraic_cipher_types/`). The notebook is frozen; do not
edit. To inspect a referenced file, prepend the archive prefix
(e.g., `cat .archive/algebraic_cipher_types-legacy/include/cipher_tags/cipher_tag.hpp`).

This file documents five ideas that surfaced during the 2026-04-12 audit
of the 2019-2022 C++ notebook against the active papers in
`~/github/trapdoor-computing/papers/`. Each idea is salient, partially
worked out in the C++ source, and **not currently developed in any
paper**. The notebook itself is not publishable (per the 2026-03-19
papermill review at `.papermill/reviews/review-2026-03-19.md`); this
document captures what should be carried forward.

The five ideas in this document are independent of each other in the
sense that each could become a separate artifact, but they share a
unifying theme: every one of them is a structural property of cipher
types that is not visible at the value level, only at the type level
or the orbit level or the secret level. Together they sketch a layer
above the current cipher-maps + algebraic-cipher-types stack.

This document does not catalogue what has already been absorbed. For
that, see `.papermill/state.md`'s review history and §1 of the audit
report (which lives in this conversation, not on disk; the summary is:
cipher Boolean type, sum-type impossibility, three-monad pipeline,
template-encoded levels, and the Bernoulli FPR model are all in
papers).

---

## 1. Cipher type tags and the type-equality FPR

**Source files**:
- `include/cipher_tags/cipher_tag.hpp` (the FPR derivation, lines 79-118)
- `include/cipher_tags/cipher_tag_composition.hpp` (S-expression composition for sums, products, exponentials)
- `include/cipher_tags/cipher_type_registry.hpp` (the registry pattern, lines 92-325)
- `include/cipher_tags/cipher_type_registry_driver.cpp` (driver harness)

### The core insight

Cipher confidentiality, in all current papers, lives at the *value*
level: the latent value $x$ encoded in a cipher value $c$ is hidden
modulo the orbit closure under available operations. The notebook
opens a second level: cipher confidentiality at the *type* level.

A `cipher_tag` is a small bitstring derived from a plaintext type
identifier (e.g., a hash of `typeid(T).hash_code()`) under a secret.
Two cipher values of the same plaintext type carry equal cipher tags
(modulo the secret). The untrusted machine, lacking the secret,
cannot decode a cipher tag to a plaintext type. But it can do
*one* operation on cipher tags: equality testing.

The notebook derives the FPR of cipher-tag equality:

$$
\mathrm{fpr} = \frac{2^{-k} 2^{-l} (2 - p)(1 - q) + 2^{-k} q (1 - p)}{1 - p q}
$$

where $k, l$ are the bit lengths of the two cipher tags, $p$ is the
prior probability that the two underlying plaintext types are in fact
the same, and $q$ is the prior probability that the two cipher tags
were derived under the same secret. When queries originate from a
trusted system that uses one secret throughout ($q = 1$), this
collapses to the clean expression $\mathrm{fpr} = 2^{-k}$.

The S-expression composition rule then extends this to compound types:
- product type: `(* (cipher_tag X) (cipher_tag Y))` with tag combiner `XOR`
- sum type: `(+ (cipher_tag X) (cipher_tag Y))` with combiner `OR`
- function type: `(fn (cipher_tag X) (cipher_tag Y))` with combiner `XOR`
- recursive types: nested S-expressions

### Why the combiners differ

The notebook's commentary (`cipher_tag_composition.hpp:25-31`) is
direct: a **joint** encoding of $X + Y$ uses one combiner; a
**componentwise** encoding `cipher(X) + cipher(Y)` uses another. The
distinction at the value level is precisely the joint vs.
componentwise encoding granularity that drives the sum-type
impossibility theorem in `algebraic-cipher-types/main.tex` §4. Here,
the same distinction lives at the *type* level: the type tag itself
records whether the type was ciphered jointly or componentwise. Which
means the type tag itself is an information-leak channel that
respects the same encoding-granularity discipline as the values.

### Cipher type registry: a runtime trapdoor for types

`cipher_type_registry<MagicBits>` is a stored map from plaintext type
labels to cipher tags, served back through `is_type<T>(cipher_tag, secret)`
and friends. Properties:

- The trusted machine constructs and holds the registry, keyed by a
  secret.
- The untrusted machine sees only opaque tags. It can ask "are these
  two tags equal?" with the FPR above. It cannot enumerate the
  registry, decode a tag, or determine the underlying type.
- A `metadata()` struct exposes two boolean toggles:
  `queryable_type_info()` (controls whether even the trusted machine
  can decode a tag back to its plaintext label) and
  `cipher_of_secret()` (controls whether the secret hash is exposed
  for type-equality cross-referencing). Together they cover four
  modes:
  - both on: full cipher-typed system, decodable on trusted machine
  - first off, second on: type-erased values with cross-secret
    equality
  - first on, second off: decodable types but no cross-secret
    correlation
  - both off: pure equivalence-class information only
- The `MagicBits` template parameter is a salt: distinct cipher-tag
  spaces from the same underlying secret are derivable by varying it.
  This is the type-level analogue of the typed-composition-chain
  device in `algebraic-cipher-types/main.tex` §5.5: distinct cipher
  spaces come from distinct salts, and the typed-chain bound applies.

### Connections to current papers

- **`algebraic-cipher-types/`** describes type-level distinctions
  abstractly (the `C(X)` notation) but does not carry a quantitative
  type-equality leakage analysis. The FPR formula and the four
  registry modes are missing.
- **`cipher-maps/`** treats representation uniformity at the value
  level only; the type-level analogue (cipher-tag uniformity) is
  unstated.
- **`maximizing-confidentiality/`** discusses encoding granularity at
  the value level. The type-level granularity discussion is absent.

### Open problems

1. **Formalize the FPR derivation.** The notebook gives the formula
   but no proof. A full derivation under the random-oracle model
   would tie cipher-tag equality to a single hash collision event
   plus a secret-collision event, both controllable.
2. **Type-level orbit analysis.** The orbit-closure framework of
   `algebraic-cipher-types/` §5 applies to values. Lifting it to
   types would give a *type orbit* under available type operations
   (sum, product, function), with a confidentiality bound on
   type-level adversarial knowledge. Likely yields a clean
   information-theoretic bound: the adversary learns at most
   $\log_2 |\mathrm{type\text{-}orbit}|$ bits about the underlying
   plaintext type structure.
3. **Type-level vs. value-level coupling.** When a cipher value is
   tagged with a cipher type, the two levels of leakage compose. The
   composition has not been analyzed. A natural starting point: are
   they additive in entropy, or does coupling create cross-level
   leakage?
4. **PLAS positioning.** The cipher type registry is essentially an
   information-flow type system specialized to trapdoor computing.
   Sabelfeld and Myers' framework treats labels as security levels;
   here, cipher tags are the labels, and the FPR formula gives a
   quantitative leakage measure for label-equality queries. This is
   a natural extension to cite in PLAS submissions.

### Suggested artifact

A short note (5-7 pages) titled "Cipher Type Tags: Information-Flow
Types for Trapdoor Computing" or a §4.5 subsection of
`algebraic-cipher-types/` titled "Type-Level Confidentiality." Either
form should:

- state and prove the FPR formula
- formalize the registry's four modes
- give the type-orbit bound
- position against information-flow type systems and quantitative
  information flow

Estimated effort: 2-3 weeks for a standalone note, 3-5 days for a
subsection.

---

## 2. XOR-orbit cipher iterators

**Source files**:
- `include/cipher_value_types/cipher_map_list.hpp` (lines 114-151)
- `include/cipher_value_types/cipher_map_map.hpp` (lines 14-72)
- `include/cipher_value_types/cipher_vec.hpp` (lines 55-111)

### The core insight

The orbit-closure framework in `algebraic-cipher-types/` §5 treats the
orbit as a *leakage measure*: the adversary's view grows with each
operation, and the orbit's size bounds the residual confidentiality.
The notebook treats the orbit as a *constructive primitive*: design
the orbit's shape, and you have encoded a data structure inside the
cipher map.

Concretely, the iterator advance step in `cipher_map_list.hpp` is

```cpp
auto & operator++() {
    h_ ^= hash(y_);
    y_ = f(h_);
    return *this;
}
```

so a list $[y_0, y_1, y_2, \ldots]$ is encoded by a single cipher map
$f$ and a starting key $k$:
- $y_0 = f(k)$
- $y_1 = f(k \oplus h(y_0))$
- $y_2 = f(k \oplus h(y_0) \oplus h(y_1))$
- $\ldots$
- terminate at the sentinel $\mathrm{hash}(0)$

The untrusted machine sees a sequence of opaque cipher-map lookups.
Each lookup uses a key derived from the previous output by XORing in
its hash. The untrusted machine has no idea that this encodes
iteration order: it sees a cipher map being applied to a sequence of
keys whose values appear unrelated.

`cipher_map_map.hpp` extends this to two-level orbits (a map whose
values are themselves iterable lists), and `cipher_vec.hpp` extends
to indexed access. The construction is uniform: orbit shape encodes
data structure shape.

### What's interesting about the construction

1. **Single cipher map, multiple data structures.** One cipher map
   $f$, varied by starting key, yields different lists.
2. **Iteration is "free" from the trusted machine's perspective.**
   The cipher map only stores the per-step transition; iteration is
   the untrusted machine's responsibility.
3. **The orbit is *deliberately* shaped.** This inverts the leakage
   reading of orbits: instead of orbits emerging from operations,
   they are constructed from data.
4. **The iterator state is the XOR-accumulator $h$**, which depends
   on the entire history of values seen so far. This means an
   adversary that intercepts at any step does not gain access to
   earlier or later cells: the chain is tamper-evident in a weak
   sense.

### Connections to current papers

- **`algebraic-cipher-types/`** §5 treats orbits exclusively as
  leakage. The constructive use is absent.
- **`cipher-maps/`** treats cipher maps as functions; data
  structures built from cipher maps are not considered.
- **`maximizing-confidentiality/`** discusses cipher data layouts in
  the encoding-granularity language but not the orbit-as-iterator
  device.

### Open problems

1. **Confidentiality of orbit-encoded data structures.** What does
   the untrusted machine learn from observing the iterator orbit?
   The orbit reveals the list's *length* (the orbit grows by one
   each step until termination). It also reveals iteration *order*
   (the chain is sequential). It does not directly reveal the
   per-element cipher values' latent meanings. Quantifying this
   precisely: an XOR-orbit-encoded list of length $n$ leaks
   $\log_2 n$ bits of length information at most, plus the
   per-element confidentiality bound times $n$.
2. **Random-oracle assumption.** The construction assumes
   $\mathrm{hash}$ is collision-resistant on the cipher value space.
   What if it isn't? Collisions would create cycles or branches in
   the orbit. The construction tolerates *some* collisions because
   the sentinel handles termination, but the analysis needs to be
   made precise.
3. **Mutability.** The notebook gestures at mutable cipher data
   structures (`cipher_vec.hpp`'s comment about "$c v c A$ to be
   randomly mutated") but does not implement them. Mutability via
   orbit reshaping is an open construction problem: can you "insert"
   into an XOR-orbit list without rewriting the whole orbit?
4. **Random access.** The XOR-orbit construction is sequential. Can
   you build an XOR-orbit-equivalent for random-access vectors?
   The notebook's `cipher_vec.hpp` punts on this. A possible answer:
   index types must themselves be cipher values, and the cipher map
   takes the cipher index to the orbit element. This is again
   essentially the dual-query cipher map pattern (see §6 below).

### Suggested artifact

A 10-12 page paper titled "Designed Orbits: Cipher Data Structures
via Hash Chains" or similar. Sections:

1. Introduction: orbits as construction, not leakage
2. The XOR-orbit list construction
3. Confidentiality and leakage analysis
4. Generalization to maps and indexed access
5. Mutability via orbit reshaping (if solvable)
6. Comparison with cipher-tree and cipher-graph alternatives

This deserves to be a separate paper because the constructive use of
orbits is conceptually distinct from the destructive use already in
`algebraic-cipher-types/`. It would also create a natural
follow-up arc: leakage analysis (current paper) followed by
construction (this paper) followed by a unified theory of cipher
data structures (a third paper).

Estimated effort: 4-6 weeks.

---

## 3. Selector-driven nondeterministic cipher Turing machines

**Source files**:
- `include/turing_machine/tm.hpp` (lines 46-155, the `transition_fn`
  template + `Selector`; lines 175-227, the deterministic `tm` class;
  lines 357-408, the `cipher_tm` and `native_cipher_tm` wrappers)
- `include/cipher_tm/tm.hpp` (lines 1-35, a smaller variant)
- `include/turing_machine/tm.py` (a real Turing's-1936 program)

### The core insight

The cipher Turing machine in `algebraic-cipher-types/` §6.1 is
deterministic: the transition cipher map produces one output per
state-symbol input, and the head movement is in the clear. The
notebook generalizes this in two orthogonal directions: the
transition relation can be non-functional (multiple successors per
state-symbol), and a **selector** determines how that
multivaluedness is resolved.

The transition relation is a subset $R \subseteq Q \times \Gamma
\times \Gamma \times \{L, R, S\} \times Q$ where the projection onto
the first two coordinates is not necessarily injective. A selector
is a function $\sigma$ that, given the partition of $R$ indexed by a
state-symbol pair, picks one element from that partition:

$$
\sigma : Q \times \Gamma \times \mathcal{P}(\Gamma \times \{L, R, S\} \times Q) \to \Gamma \times \{L, R, S\} \times Q.
$$

Different selectors yield different behaviors:

- **First-element selector** (the notebook's default): equivalent to
  a deterministic cipher TM, picks the first matching tuple.
- **Random selector**: turns the cipher TM into a *nondeterministic*
  one. Repeated invocations on the same input induce a sampling
  distribution over outputs. This is a probabilistic Turing machine.
- **Time-indexed selector**: the selector carries an internal
  counter; on the $k$-th invocation it returns the $k$-th element
  in the partition. This makes the cipher TM *non-ergodic*: its
  behavior changes over time.

### Why this matters: open question 3 in the current paper

`algebraic-cipher-types/` §8 lists as open question 3:

> *Cipher TM with oblivious head.*
> Can the head direction be ciphered at acceptable cost?

The selector device is the construction. With a random or time-indexed
selector, the head movement is no longer a deterministic function of
the input. Two inputs that produce different head-movement sequences
on a deterministic TM may produce *the same* head-movement
distribution on a randomized cipher TM. This *partially* hides the
access pattern at the cost of randomized computation.

The cost analysis is missing in the notebook. A complete construction
would need:
- a quantitative bound on how much the random selector reduces
  head-movement leakage (e.g., min-entropy of the head sequence
  conditioned on the input)
- a comparison with ORAM's $O(\log N)$ overhead
- an existence theorem for selectors achieving a target
  leakage-vs-cost trade-off

### Local vs. global homophonic cipher TMs

The notebook adds a definitional refinement that's also salient (see
§4 below for a more general treatment). Briefly: a *global homophonic*
cipher TM produces a head-movement distribution that's uniform across
all possible inputs. A *local homophonic* cipher TM produces a
distribution that's uniform only across a *sample* of expected
inputs. The selector design space includes local-but-not-global
homophonic TMs, which are cheaper to construct than global ones but
require workload-aware tuning.

### `native_cipher_tm`: encoder/decoder layers

`turing_machine/tm.hpp:385-408` wraps a cipher TM with an encoder $E$
and decoder $D$ that convert between a "native" cipher format and the
TM's internal cipher format. The notebook does not implement this,
but the type signature is clear: $E$ and $D$ are themselves cipher
maps (one per direction), and the wrapped TM exposes a different
external interface than its internal one.

This is functorially the *change of base* operation, and it's the
infrastructure needed for the cipher-rekeying paper (see §5). The
encoder $E : \mathcal{C}(X, s_1) \to \mathcal{C}(X, s_2)$ rekeys
inputs; the decoder $D : \mathcal{C}(X, s_2) \to \mathcal{C}(X, s_1)$
rekeys outputs. Together they let you run a cipher TM under one
secret while exposing it under another.

### Connections to current papers

- **`algebraic-cipher-types/`** §6.1 treats only the deterministic
  cipher TM. §8 open question 3 asks for the construction this
  section provides.
- **`cipher-maps/`** does not address Turing-style models of
  computation.
- **None of the papers** discusses nondeterministic or randomized
  cipher TMs, time-varying cipher programs, or the encoder/decoder
  wrapper pattern.

### Open problems

1. **Quantify head-movement leakage under each selector.** What is
   $H(d_1, d_2, \ldots, d_T \mid x)$ for a deterministic, random, and
   time-indexed selector? The deterministic case gives zero
   conditional entropy (per `prop:head-determinism`). What about the
   others?
2. **Comparison with ORAM.** ORAM achieves access-pattern
   indistinguishability with $O(\log N)$ per-access overhead.
   Random-selector cipher TMs have a different cost structure: the
   per-step work is unchanged, but multiple runs may be needed to
   smooth the access-pattern distribution. When is one preferable?
3. **Time-indexed selectors and replay.** A time-indexed cipher TM
   gives different results on the $k$-th and $(k+1)$-th run with the
   same input. This is interesting for environments where replay
   attacks are a concern, but it also means the cipher TM is no
   longer a function. What does the orbit-closure framework say
   about a non-functional cipher map?
4. **Construct non-ergodic cipher TMs.** Concrete instances of
   time-indexed selectors that achieve specific leakage bounds.

### Suggested artifact

A §6.4 subsection of `algebraic-cipher-types/` titled "Selector cipher
TMs and partial access-pattern hiding," addressing open question 3
directly. Or a 6-8 page focused note titled "Selector Cipher Turing
Machines: A Spectrum from Deterministic to ORAM-like." The shorter
version is preferable: this is one tightly-focused result.

Estimated effort: 2-3 weeks.

---

## 4. Local vs. global homophonic ciphers

**Source files**:
- `include/turing_machine/tm.hpp` (lines 322-348, the inline
  commentary attached to `cipher_tm`)
- Plus the surrounding context on input distributions and
  equivalence classes throughout `tm.hpp`

### The core insight

The representation-uniformity property in `cipher-maps/` and
`algebraic-cipher-types/` §3 is a *global* condition: the marginal
distribution of cipher values, taken over all latent values weighted
by the input distribution, is $\delta$-close to uniform on
$\mathbb{B}^n$. The notebook proposes a weaker but more practical
condition.

Define:

- **Global homophonic cipher** ($\delta$-bounded, current
  formalization): for the prior input distribution $D$ over latent
  values $X$, and for any fixed equivalence class (e.g., the set of
  cipher values that decode to a fixed latent value $x^*$), the
  marginal distribution of cipher values within that class is
  uniform up to $\delta$-deviation.
- **Local homophonic cipher**: the same uniformity, but only with
  respect to a *sample* of expected inputs $\tilde{D}$, not the full
  prior. The sample $\tilde{D}$ is the workload distribution observed
  during operation.

The distinction matters because:

1. Global homophony requires either a uniform prior (rare) or a
   $\delta$-bound that's robust to all distributions, which is
   harder to guarantee.
2. Local homophony is verifiable empirically: run the workload, check
   that the cipher-value distribution is uniform within each class.
   If it isn't, retune the encoding.
3. Many real systems are *naturally* local homophonic but not
   global homophonic. A cipher map built for a specific corpus
   (e.g., 20 Newsgroups in `algebraic-cipher-types/` §7.3) is
   uniform on that corpus's distribution but may be skewed on a
   different corpus.

### What the current papers do

The 20 Newsgroups Boolean search experiments in
`algebraic-cipher-types/` §7.3 are *implicitly* local homophonic.
The cipher Boolean type is constructed with a fixed allocation
$(p_T, p_F, p_N) = (0.05, 0.90, 0.05)$ based on the expected query
distribution. Members of the corpus's vocabulary land in $T$;
non-members land randomly. This is uniform within $T$ over the
corpus's word frequencies, not uniform over all possible inputs.

The current papers do not flag this distinction. The local-vs-global
language would clarify what's actually being proven and what's being
assumed.

### Connections to current papers

- **`cipher-maps/`** §4 defines representation uniformity globally
  (Property 2). The local version is unstated.
- **`algebraic-cipher-types/`** experiments rely on local homophony
  but never name it.
- **`maximizing-confidentiality/`** discusses encoding granularity
  in the global setting; the local refinement would extend the
  framework to workload-conditioned analyses.

### Open problems

1. **Formalize local homophony.** Definition: cipher map $\hat{f}$
   is $(\delta, \tilde{D})$-locally homophonic if the marginal
   cipher-value distribution under input distribution $\tilde{D}$
   is $\delta$-close to uniform within each equivalence class. The
   global version is the limit as $\tilde{D}$ ranges over all
   possible distributions.
2. **Workload-conditioned confidentiality bounds.** The
   confidentiality bound in `algebraic-cipher-types/`
   `thm:confidentiality-bound` is stated for the prior $D$. The
   local version would give a workload-conditioned bound: $H(X
   \mid \mathcal{V}_F(c), \tilde{D})$.
3. **Detection of distributional drift.** A local homophonic
   cipher is calibrated to a workload. If the workload drifts, the
   cipher's properties drift with it. Can the cipher itself
   detect drift, or does the trusted machine need to monitor and
   retune?
4. **Local-vs-global gap.** When is a local homophonic cipher
   *also* global homophonic? Sufficient conditions: uniform
   workload, or sufficient mixing in the cipher-map construction.
   Necessary conditions are open.

### Suggested artifact

A 3-4 page extended remark or short subsection in `cipher-maps/`
§4 titled "Local versus global representation uniformity," plus a
forward reference from `algebraic-cipher-types/` §7.3 acknowledging
the experiments are local homophonic. This is small but precise: it
clarifies what's already being done, and it gives future papers a
vocabulary for workload-conditioned analyses.

Estimated effort: 3-5 days.

---

## 5. Cipher rekeying: functorial change of secret

**Source files**:
- `include/cipher_value_types/cipher_value_older.hpp` (lines 40-67,
  the functor commentary)
- `include/turing_machine/tm.hpp` (lines 385-408, `native_cipher_tm`
  with encoder/decoder)
- `include/cipher_tags/cipher_tag.hpp` (the `cipher_secret_type` as a
  hash, hinting at secret-as-data)

### The core insight

Every cipher value, cipher map, and cipher data structure in the
trapdoor-computing framework is parameterized by a secret $s$. The
secret is the trapdoor: it's what the trusted machine has and the
untrusted machine doesn't. All current papers treat the secret as
**fixed**: one secret per system, established at construction time,
unchanged thereafter.

Real systems rotate keys. They share data across trust boundaries
where different parties hold different secrets. They want to retire
old secrets without going through plaintext (which would defeat the
purpose).

The notebook frames this as a **functor between cipher spaces**.
Given two secrets $s_1$ and $s_2$, define a transformation

$$
r_{s_1 \to s_2} : \mathcal{C}(X, s_1) \to \mathcal{C}(X, s_2)
$$

such that for all $c \in \mathcal{C}(X, s_1)$,
$\mathrm{dec}_{s_1}(c) = \mathrm{dec}_{s_2}(r_{s_1 \to s_2}(c))$. The
transformation is "rekeying": it changes the secret without changing
the latent value.

The functor framing extends to operations: if $f : \mathcal{C}(X,
s_1) \to \mathcal{C}(Y, s_1)$ is a cipher map, then there's a
corresponding $f' : \mathcal{C}(X, s_2) \to \mathcal{C}(Y, s_2)$
that satisfies the naturality square

$$
\begin{aligned}
\mathcal{C}(X, s_1) &\xrightarrow{f} \mathcal{C}(Y, s_1) \\
\downarrow r_X &\quad\quad \downarrow r_Y \\
\mathcal{C}(X, s_2) &\xrightarrow{f'} \mathcal{C}(Y, s_2)
\end{aligned}
$$

i.e., rekeying then applying $f'$ is the same as applying $f$ then
rekeying. The cipher operations and the rekeying functor commute.

### When can rekeying happen on the untrusted machine?

This is the central question. There are three regimes:

1. **Trusted-machine rekeying**: $r$ is computed by the trusted
   machine, which decodes under $s_1$ and re-encodes under $s_2$.
   Always possible, but expensive: every cipher value passes
   through plaintext on the trusted machine.
2. **Cipher-map-mediated rekeying**: $r$ is implemented as a
   *cipher map* $\hat{r}$ that the untrusted machine evaluates. The
   trusted machine constructs $\hat{r}$ once (using both secrets);
   the untrusted machine applies it to all cipher values needing
   rekeying. This is cheap but requires the trusted machine to know
   *both* secrets at construction time.
3. **Public-key-style rekeying**: $\hat{r}$ is constructable by a
   third party without access to either secret. This is proxy
   re-encryption in the classical literature; it's not implementable
   information-theoretically without further assumptions.

The notebook focuses on regime 2. The construction is essentially:
$\hat{r}$ is a cipher map for the function $r_{s_1 \to s_2}$ which is
defined as $\mathrm{enc}_{s_2} \circ \mathrm{dec}_{s_1}$. The
trusted machine knows both $s_1$ and $s_2$; it constructs $\hat{r}$
by enumerating $\mathcal{C}(X, s_1)$, decoding each value to its
latent, re-encoding under $s_2$, and storing the (input, output)
pair.

### What rekeying leaks

Naively, observing the same cipher value before and after rekeying
seems harmless: $c$ and $\hat{r}(c)$ are both opaque. But the
*relation* between them is observable: the adversary now has two
encodings of the same latent value under different secrets. This is
**correlation leakage across cipher spaces**.

Specifically, if the adversary observes pairs $(c_i, \hat{r}(c_i))$
for many values, they can build the empirical distribution over
cross-cipher-space pairs. Over enough samples, this distribution
converges to a mixture of the joint $(\mathrm{enc}_{s_1}(x),
\mathrm{enc}_{s_2}(x))$ for $x \sim D$. The adversary doesn't know
$x$, but they know the *paired structure* of the two cipher spaces.

This is exactly the encoding-granularity correlation leakage from
`algebraic-cipher-types/` §4 §rem:shared-vars, but at the
cross-cipher-space level. The orbit-closure framework lifts directly
if we treat $r$ as another operation in $F$: the orbit grows to
include both $c$ and $\hat{r}(c)$, and the confidentiality bound
counts both.

### Connections to current papers

- **None of the current papers** discuss rekeying. The fixed-secret
  assumption is universal.
- The `cipher_value_older.hpp` commentary is the only place in the
  notebook that develops the rekeying functor explicitly.
- The `native_cipher_tm` wrapper anticipates the encoder/decoder
  pattern but does not connect it to rekeying.

### Open problems

1. **Quantify rekeying leakage.** A sequence of rekeyings $s_0 \to
   s_1 \to s_2 \to \ldots$ produces a sequence of cipher values
   $c_0, c_1, c_2, \ldots$ all encoding the same latent value. What's
   the residual confidentiality after $k$ rekeyings? Likely
   $H(X \mid \mathcal{V}_F) \geq H(X) - k \log_2 |\mathrm{orbit}|$
   for a single starting value, by direct extension of the
   orbit-closure bound.
2. **Randomized rekeying.** If the rekeying functor outputs a
   *distribution* over cipher values (using the multiple
   representations machinery), the cross-space correlation is
   smeared. Quantify the trade-off: how much representation
   multiplicity is needed to reduce correlation leakage to a target
   level?
3. **Composable rekeying chains.** Can a sequence of rekeyings
   $r_{s_0 \to s_1}, r_{s_1 \to s_2}, \ldots$ compose into a single
   $r_{s_0 \to s_n}$? Functorially yes (composition of natural
   transformations); space-wise it depends on whether the
   intermediate cipher maps can be eliminated.
4. **Key rotation as rekeying.** A periodic key rotation policy
   becomes a sequence of rekeyings. Steady-state behavior, refresh
   intervals, and forward secrecy are application-level questions
   that build on the rekeying primitive.
5. **Operations as functors.** The full category-theoretic story:
   cipher operations and cipher rekeying are both functors on a
   category whose objects are cipher spaces. Naturality squares
   give the commutation laws. This is a clean abstraction worth
   stating.

### Suggested artifact

**A standalone paper** of 12-15 pages. The rekeying problem is
substantial enough, and the existing papers don't address it at
all, so a separate paper is the right home. See the companion paper
draft at `~/github/trapdoor-computing/papers/cipher-rekeying/`,
which is being scaffolded alongside this document.

Estimated effort: 6-10 weeks for the paper.

---

## Cross-cutting themes

These five ideas are independent but they reveal three structural
features of the current trapdoor-computing framework that are worth
naming:

### Theme 1: the secret is data

In all current papers, the secret is *parameter*, not data. It's
fixed at construction time and disappears into the cipher map's
implementation. Ideas 1 (cipher type tags) and 5 (rekeying) both
recover the secret as a first-class object: tags carry a hash of
the secret, and rekeying changes the secret. Once the secret is
data, you can index cipher operations by secret, you can have
multiple secrets coexist, and you can analyze leakage with respect
to secret-equality queries.

This suggests an extension to the current formalism: cipher values
are pairs $(c, \tilde{s})$ where $\tilde{s}$ is a hash or other
trapdoor of the actual secret $s$. The current papers implicitly
assume $\tilde{s}$ is fixed and shared; making it variable opens
up richer analyses.

### Theme 2: orbits as both leakage and structure

Ideas 2 (XOR-orbit iterators) and 3 (selector TMs with random
orbits) both treat orbits constructively. Idea 2 designs the orbit
to encode data; idea 3 randomizes the orbit to obscure access
patterns. Together with the destructive use of orbits in
`algebraic-cipher-types/` §5, they suggest a unified framework:

- Designed orbits: data structures
- Random orbits: access-pattern obfuscation
- Adversarial orbits: leakage measure

A future paper on "orbit calculus" could formalize all three under
one heading.

### Theme 3: levels of obfuscation

The notebook's "obfuscation hierarchy" (value, function, type,
pair, full black box) was explicitly flagged in the 2026-03-19
review for inclusion in `algebraic-cipher-types/` but did not make
it. Ideas 1 (type-level), 4 (workload-level), and 5
(secret-level) all add levels to that hierarchy. A unified
treatment would give:

- Level 0: plaintext
- Level 1: value obfuscation (cipher values)
- Level 2: function obfuscation (cipher maps)
- Level 3: type obfuscation (cipher tags) ← idea 1
- Level 4: workload obfuscation (local homophonic) ← idea 4
- Level 5: secret obfuscation (rekeying) ← idea 5
- Level 6: full black-box (no observable structure)

Each level is a separate axis of confidentiality, and they compose.
A single paper enumerating these and their composition rules would
strengthen the entire framework's positioning.

---

## Prioritization

If picking one to develop first: **idea 5 (cipher rekeying)**. It's
substantial enough for a standalone paper, it has direct application
relevance (key rotation, multi-tenant systems), it's the cleanest
place to introduce the closures-as-data-structures abstraction (see
`papers/cipher-rekeying/`), and the natural-transformation framing
lets it benefit from category-theoretic exposition without requiring
heavy machinery.

If picking two: add **idea 1 (cipher type tags)**. It's a clean
PLAS-positioning addition to `algebraic-cipher-types/` that
strengthens the type-theoretic story without requiring a new paper.

If picking three: add **idea 3 (selector cipher TMs)**, because it
directly closes open question 3 in `algebraic-cipher-types/` §8.

Idea 2 (XOR-orbit iterators) is the most ambitious: it could
become a separate paper on cipher data structures, but it needs the
foundational ideas 1, 3, and 5 to be in place first to give it the
right context.

Idea 4 (local homophony) is the smallest: a 3-5 day refinement to
existing papers. It can happen any time; it doesn't need a separate
artifact.

---

## Status legend

| Idea | Effort | Artifact form | Priority |
|---|---|---|---|
| 1. Cipher type tags | 2-3 weeks | Subsection of algebraic-cipher-types or short note | Medium |
| 2. XOR-orbit iterators | 4-6 weeks | Standalone paper | Medium-low |
| 3. Selector cipher TMs | 2-3 weeks | Subsection of algebraic-cipher-types | Medium |
| 4. Local homophony | 3-5 days | Remark in cipher-maps | Low |
| 5. Cipher rekeying | 6-10 weeks | Standalone paper at papers/cipher-rekeying/ | **High** |

---

## Notes for the Python transition

The user is moving from C++ to Python (the `~/github/cipher-maps`
library). For each idea, the relevant Python implementation work:

| Idea | Python module |
|---|---|
| 1 | `cipher_maps.types`: cipher type tags + registry, FPR-bounded type-equality |
| 2 | `cipher_maps.structures.list`, `cipher_maps.structures.map`: XOR-orbit data structures |
| 3 | `cipher_maps.tm.selector`: pluggable selectors for the cipher TM module |
| 4 | `cipher_maps.uniformity`: local homophony measurement and certification |
| 5 | `cipher_maps.rekey`: rekeying functor + cipher-map-mediated rekeying construction |

The library should grow these modules incrementally; ideas 1, 2, 3
all depend on idea 5's clean treatment of the secret as data, so
implementing rekeying first is also right from the library's
perspective.
