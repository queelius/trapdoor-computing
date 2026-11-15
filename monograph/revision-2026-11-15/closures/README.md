# Per-occurrence lists: exact repair and limits

**Recommendation, 15 November 2026:** retain a short worked example as standard linked-list construction and an explicit observer-law lesson. Remove the payload-only XOR construction and its secrecy consequences from the clean edition. Distinct occurrence states repair arbitrary repeated payloads, but the repair is an ordinary linked list with encoded payloads. No new list primitive or hash-based confidentiality result is established.

This bounded investigation completed two substantive rounds. It changes no historical manuscript. The research owner is Alexander Richard Towell (ORCID 0000-0001-6443-9897). Analysis, code, and drafting here received substantial AI assistance. The general statements below have written elementary proofs and finite checks; they have not been formally verified or reviewed by a human. Independent review is for the integrating agent to obtain. Publication is not authorized by this packet.

## Round 1: correctness, state requirements, and construction

The old construction in `papers/cipher-closures/paper/main.tex`, section “Designed Orbits,” uses `k_(i+1) = k_i XOR h(y_i)`. On `[a,a,b]`, with `a != b`, the first two equal increments cancel, so `k_2=k_0`. A deterministic lookup cannot return `a` at the first occurrence and `b` at the third. No choice of hash repairs this cancellation. Publishing the hash and the payload tokens also makes successive keys directly linkable to anyone who sees them; a random-oracle label cannot erase an explicitly evaluable relation.

The successful repair gives each occurrence its own state and stores its successor. Repeated payloads no longer determine state reuse. Competing bounded approaches were considered: adding a fresh nonce to the payload/hash input removes this particular cancellation but does not ensure collision-free states or prove an observer law; a state-only hash chain needs collision handling and still needs a payload table. Neither improves the minimum explanatory example. No further chain design is pursued.

### Trusted builder and public evaluator

Fix positive bit widths `w,b`; put `M=2^b-1`. The latent list is `X=(x_0,...,x_(n-1))`, each payload an integer in `[0,2^w)`, with `0 <= n <= M`. Every finite list over this fixed-width alphabet fits some sufficiently large `b`; a fixed finite state space cannot represent unbounded lengths. General finite payload alphabets first need an injective fixed-width serialization. This packet does not implement variable-width payloads.

The trusted builder receives the plaintext list, distinct labels `r_0,...,r_(n-1)` from `{1,...,M}`, and payload pads `K_0,...,K_(n-1)` in `[0,2^w)`. Set `r_n=0` and `c_i=x_i XOR K_i`. Release a root (`r_0`, or zero for the empty list) and the whole table

`r_i -> Node(c_i,r_(i+1)), 0 <= i < n`.

Retain the pads at the trusted decoder. For canonical serialization, rows are sorted by numeric state, not insertion order. The public evaluator returns that node on a populated query, `End` on zero, and `Noise` on any other state. It is total on its declared finite state domain. The distinguishable response tags are deliberate: they expose membership and termination. Typed totality alone is not the book's full cipher-map contract; no representation-uniformity, same-width output, arbitrary-query hiding, or approximate-retrieval claim is attached to this exact model. A fixed-width encoding of the tagged outputs would not remove their visible meaning.

Starting at the root, emit the token in each node and follow its successor until `End`. An induction gives query state `r_i` at step `i`, output `c_i` for `i<n`, and terminal state zero at step `n`. Distinct nonzero labels prevent an earlier terminal or cycle. Decoding `c_i XOR K_i` gives `x_i`, including repeated values. For `n=0`, the first query returns `End` and no payload is emitted. Payload zero is an ordinary payload and cannot be confused with the terminal state, which has a different type/position.

For any deterministic autonomous traversal with a state-only stopping predicate, all states encountered before its first stop must be distinct: returning to an earlier state repeats the same future and could never reach a new terminal. Thus a length-`n` list requires `n` live states and a distinguishable stopped state. This construction meets that state-count lower bound, `n+1` control states. This is not a bit-optimal storage theorem. An external counter, mutable evaluator, or last-node stopping flag changes the interface and where the stopped control state is represented.

The public table stores `n` payload tokens and `n` successors, plus row labels and a root. In the explicit table representation this is `n(w+2b)+b` bits before framing/header overhead. The secret pads cost `nw` bits; the code additionally indexes them by public labels. The secret storage is linear in the list length. Fresh pads cannot be replaced with a short deterministic seed while retaining the stated information-theoretic law without an additional, different argument.

### Fixed worked instance

Take `w=2`, `b=3`, plaintext list `(1,1,2)`, labels `(5,2,7)`, and pads `(3,0,1)`. These are explicitly selected constants, not a seeded random sample. Public root: 5. Public terminal: 0.

| Public state | Payload token | Next state |
| --- | --- | --- |
| 2 | 1 | 7 |
| 5 | 2 | 2 |
| 7 | 3 | 0 |

The complete traversal is `query 5 -> Node(2,2); query 2 -> Node(1,7); query 7 -> Node(3,0); query 0 -> End`. A query at unused state 1 yields `Noise`. Trusted decoding, in traversal order, is `(2 XOR 3, 1 XOR 0, 3 XOR 1)=(1,1,2)`. The equal first two plaintexts have different states and, in this selected instance, different tokens. Ciphertext collisions are allowed and do not merge states.

These toy pads are printed for reproducibility and therefore provide no secrecy for the printed example. The probability law below describes a fresh run in which the pads remain private. A selected realized table is not itself a random experiment or evidence of payload secrecy.

Round 1 validation: the regression suite checks all 1,365 words of length zero through five over four payloads, distinct occurrence allocation, exact stopping, state-space exhaustion, state collisions, malformed graphs, and the original cancellation for 64 start/hash pairs. The first test-first scaffold failure is preserved in `results/round1-red.txt`; the first completed suite is `results/round1-tests.txt`.

## Round 2: observer law, negative controls, and prior art

### Complete observation and key law

The observer receives `A`: all public configuration, root, and table rows, including tokens and successor labels. It sees every query, response tag, payload token, state equality, chosen operation, and stopping event in `T`. In this model it may inspect every row and make arbitrary adaptive queries from the declared state domain; no access pattern is hidden. `Z` is declared auxiliary information. It may correlate with `X` but must not violate the pad/label law specified next. There is no trusted decoding oracle available to the observer. Observations from repeated builds, key compromise, external timings dependent on plaintext, and plaintext-dependent client query choices require separate laws.

Conditional on every possible `(X=x,Z=z,N=n)`, sample the ordered label sequence `R` uniformly without replacement from `{1,...,M}` and sample the pad vector `K` independently and uniformly from `{0,1}^{wn}`, independently of `R`. `N=|X|`. The pad vector is the secret; labels are public allocation randomness. Label sampling and pads are independent of payload values and auxiliary information conditional on length. No key is stored inside the untrusted evaluator. A source-level closure that captures a key does not protect that key from a machine allowed to inspect its environment.

For any valid canonical artifact `a` of length `n`, let `(M)_n=M!/(M-n)!`, with `(M)_0=1`. Its root and successors uniquely recover the ordered label sequence. For a fixed plaintext list `x`, its tokens uniquely determine the pad vector `K_i=x_i XOR c_i`. Therefore exactly one label/pad pair produces `a`, giving

`P(A=a | X=x,Z=z,N=n) = 1 / ((M)_n 2^(wn))`.

Invalid or differently sized artifacts have probability zero. The artifact support and probability are independent of `x,z` at each length. This is an explicit average-over-fresh-keys law which also supplies the posterior statement at each compatible realized artifact; it is not secrecy conditional on revealing a fixed pad vector.

The table determines `N`, the complete traversal topology, token order, terminal location, and every evaluation response. A query strategy may depend on `(A,Z)` and private randomness independent of `(X,K,R)` conditional on `(A,Z)`; then its additional transcript is conditionally independent of `X` given `(A,Z)`. Consequently, under exactly these assumptions,

`P(X=x | A=a,Z=z,T=t) = P(X=x | Z=z,N=n)`

for positive-probability observations. Equivalently, `H(X | A,Z,T)=H(X | Z,N)` whenever these entropies are defined. This follows directly from the constant artifact likelihood and the declared strategy law. It is the familiar one-time-pad calculation with a public linked topology, not an orbit-cardinality bound. If a trusted client chooses an observed query based on plaintext beyond `(A,Z)`, the strategy assumption fails and the statement need not hold.

What remains visible is substantial: length, the entire pointer graph, order of token occurrences, membership, accesses, equality of states and tokens, and stopping. With independent pads, token equality has the same law for equal and unequal plaintexts: pairwise equality probability is `2^-w`. With deterministic payload encoding, equality may disclose repeated plaintexts; with one reused XOR pad, `c_i XOR c_j=x_i XOR x_j`, including exact equality. The model deliberately permits shared pads as a correctness input so the negative control can exhibit this failure; the positive law separately demands fresh independence.

The graph is isomorphic to a standard singly linked list: rename each public label to a heap address and each row to a pair of encoded payload and next pointer. Conversely, relabel a conventional list's node addresses injectively to obtain this table. Exposing the whole table makes topology visible before any traversal. Random address labels add no payload confidentiality to the pad law; a fixed public allocation independent of payloads has the same payload-secrecy conclusion. No novelty follows from calling the list a “designed orbit” or wrapping lookup in a closure.

Round 2 validation exhausts all 493 `(plaintext,labels,pads)` worlds with `w=1,b=2,n=0..3`. For each fixed length, it compares exact integer laws of the **entire artifact, traversal, and all four possible query responses**, finding identical laws for every plaintext list. Distinct observation counts are 1, 6, 24, and 48; their respective probabilities are 1, 1/6, 1/24, and 1/48. A matched control fixes labels `(1,2)` and compares plaintext hypotheses `(0,0)` and `(0,1)`: independent-pad laws have exact total variation 0; shared-pad laws have disjoint supports, hence total variation 1. Structural validation also rejects cycles, orphan rows, premature terminal roots, missing links, collisions, and out-of-domain fields. A ciphertext-bit change in a structurally valid table changes the plaintext undetected: there is no integrity claim.

### Scope of the decision

Two rounds suffice: correctness is elementary, the positive law is standard, and the representation reduces to ordinary linked storage. Keep the corrected construction for tutorial value. Do not pursue additional repairs in this bounded task. Remove claims of unbounded structures from one finite table, hidden iteration order, hash-chain unlinkability under visible tokens, per-element secrecy from orbit size, or key protection from a closure alone. An existing finite map has only finitely many roots and hence finitely many rooted traversals. Pairs, tagged dispatch, and captured environments may remain as attributed programming analogies, without promoting them to cryptographic guarantees.

A real cipher-map retrieval backend may substitute for exact lookup only after an independent correctness/error analysis, output encoding, complete artifact law, and observer analysis. The example proves nothing about the native Ribbon law, compact seed generation, one-way hashes, or the previously withdrawn claims. It uses no ORAM redesign.

## Reproduce

Python 3.10 or later is sufficient for the standard-library model and tests. Coverage was run with Coverage.py 7.17.0 and Python 3.13.15. From this directory:

```bash
python3 -m unittest discover -v
python3 reproduce.py > results/exact-results.json
python3 -m coverage run --branch --source=model -m unittest discover -v
python3 -m coverage run --append --branch --source=model,reproduce reproduce.py > results/exact-results.json
python3 -m coverage report -m
python3 -m coverage json -o results/coverage.json
```

The final suite has 14 tests including a command-level integration test that parses the reproduction report and checks hand-derived counts and controls. Model coverage: 91/91 statements and all 36 branches, 100%. Combined with the reproduction script: 144/144 statements; 53/54 branch destinations, 99% reported. The only uncovered branch is importing the command script without executing its `__main__` block; it does not guard research logic. Coverage is execution coverage, not proof coverage. No book text, native retrieval backend, or existing artifact code changed, so their suites were not rerun by this subtask.

`results/exact-results.json` stores exact counts/probabilities, configurations, the worked table, and the observed transcript. `results/provenance.json` stores the base commit and hashes of the local sources read; these are working-file hashes because the starting tree contained other changes. `PRIOR-ART.md` supplies primary-source comparisons. The raw test and coverage reports are retained alongside them. No new external dependency, network service, stochastic sample, or seed is needed to reproduce the checks.

## Independent-review fix

The independent review found that the trusted decoder accepted Python numeric aliases such as `True` and `1.0` for integer state 1. The new regression failed for both inputs before the fix. The decoder now validates exact integer state types/ranges before dictionary membership. All 15 tests pass; the model remains at 100% statement/branch coverage, with combined reproduction coverage 99% (only the command entry guard's import branch is uncovered). See `results/review-fix-tests.txt` and `../reviews/closures-and-observer.md` for independent verification. The initial 14-test investigation logs remain unchanged. `results/manifest-before-review-fix.json` preserves the original packet hashes; `manifest.json` describes the revised packet.
