# Literature Context Packet, Cipher Closures

**Compiled**: 2026-06-04
**Note**: The orchestrator's environment did not permit spawning separate
literature-scout threads (the Task tool was unavailable inside the review
session). This packet is the area chair's own grounded literature survey,
combining the broad-field and targeted-prior-art passes that the two scouts
were briefed to perform. Canonical works are named with enough metadata for
the citation-verifier to check; novelty-threat assessments are flagged.

---

## A. Hiding data structures from an untrusted evaluator/host (broad axis map)

The paper's claim space is "a data structure realized as a single total
function, with information-theoretic *interface* leakage bounded by orbit
size." The neighbours, and the axis each occupies:

| Approach | Canonical works | Axis | Relation to this paper |
|---|---|---|---|
| Oblivious RAM (ORAM) | Goldreich & Ostrovsky, *JACM* 43(3), 1996; Path ORAM, Stefanov et al., *CCS* 2013 | Access-pattern hiding over untrusted storage | Orthogonal; paper has no storage/access pattern, only function evaluation. Correctly framed as contrast. |
| Oblivious data structures | Wang, Nayak, Liu, Chan, Shi, Stefanov, Huang, *CCS* 2014 | Access-pattern hiding for pointer structures (maps, trees) built atop ORAM | Closest "named" neighbour; same *goal area* (hide a data structure) but different axis (pattern vs value/interface). Paper distinguishes correctly. |
| Searchable / structured encryption (SSE/STE) | Curtmola et al., *CCS* 2006; Cash et al. (dynamic SSE), *NDSS* 2014 / *CCS* 2015; Chase & Kamara (STE), *ASIACRYPT* 2010 | Query/value hiding with explicit leakage profiles | Adjacent; SSE's "leakage function" formalism is the closest *methodological* analogue to the paper's "what the interface leaks." Not cited; see gap G1. |
| Functional/persistent data structures | Okasaki, *Purely Functional Data Structures*, CUP 1998 | Time/space under persistence (no confidentiality) | Cited; correctly positioned as the structural template (cons-list) without the confidentiality dimension. |

**Verdict on positioning:** The ORAM/oblivious-DS contrast (Section 9) is fair
and correct. It is NOT drift. The one *methodological* neighbour the paper does
not engage is the SSE/STE **leakage-function** tradition, which has spent a
decade formalizing exactly "what does the encrypted-structure interface
reveal" (leakage profiles, leakage-abuse attacks). The paper's Section 6 is a
small instance of that genre and would be strengthened by one sentence
locating it there. This is not a novelty threat, only a missing-neighbour
citation.

---

## B. Homoiconicity / code-data duality / reflection lineage

- McCarthy, "Recursive functions of symbolic expressions...", *CACM* 3(4),
  1960. Cited (S-expressions, code=data root). Correct.
- Landin, "The mechanical evaluation of expressions", *Computer Journal*
  6(4), 1964. Cited (SECD, closures as captured environments). Correct.
- Abelson & Sussman (& Sussman), *SICP*, 2nd ed., MIT Press 1996. Cited
  (cons/car/cdr as procedures; data-as-procedures). Correct and load-bearing.
- **Not cited, available if desired**: Reynolds, "Definitional interpreters
  for higher-order programming languages", *ACM '72* (closure conversion and
  defunctionalization, the formal backbone of "a data structure is a
  defunctionalized closure"); B.C. Smith, "Reflection and semantics in Lisp",
  *POPL 1984* and 3-Lisp (procedural reflection). These would deepen the
  "homoiconicity" framing but are optional for a draft.

**Verdict:** "Homoiconicity / closures-as-data **over a secret**" is, to the
best of this survey, a **novel framing**. The classical lineage is correctly
attributed; the contribution is explicitly *instantiation over a trapdoor*,
not rediscovery, and the paper says so (Section 9, "Our contribution is not to
rediscover homoiconicity but to instantiate it over a secret"). No threat.

---

## C. Hash chains as data structures (TARGETED, the designed-orbit core)

This is where a novelty threat, if any, lives. Closest prior art:

1. **Lamport hash chains / S/Key** (Lamport, "Password authentication with
   insecure communication", *CACM* 24(11), 1981; Haller, S/Key, 1994). A
   chain `h^i(seed)` of *one-time passwords*. **Difference:** Lamport chains
   carry no payload. Each link is just `h` of the prior. The paper's chain
   carries an arbitrary cipher *value* `y_i = f-hat(k_i)` at each link, and
   the key advance folds in `h(y_i)` (the hash of the *payload*), not `h` of
   the prior key. The accumulator `k_i = k XOR (XOR_{j<i} h(y_j))` is over the
   **payload history**, which a plain iterated-hash chain does not have.

2. **Hash-chain traversal / fractal traversal** (Jakobsson, "Fractal hash
   sequence representation and traversal", *ISIT 2002*; Coppersmith &
   Jakobsson, *FC 2002*). This is **exactly the paper's checkpoint/skip-list
   idea** for shortening traversal (Section 5, "store at selected stride
   points..."). The paper should cite this: its "checkpoint" optimization is
   the pebbling/fractal-traversal technique, rediscovered. Not a novelty
   threat to the *main* construction, but an un-credited known technique for
   the vector-shortening sub-claim.

3. **Authenticated data structures / Merkle structures** (Merkle, *CRYPTO
   '87*, cited; Naor & Nissim, "Certificate revocation and update", *USENIX
   Sec 1998*; Tamassia, "Authenticated data structures", *ESA 2003*;
   hash-linked lists, blockchains). These hash-link nodes for **integrity**.
   **Difference:** authenticated structures reveal the structure and prove it
   was not tampered; the paper hides the structure's *contents* and makes no
   integrity claim. The "structure as hash links" surface resembles Merkle,
   but the goal (confidentiality-by-opacity vs authentication) is orthogonal.
   The paper cites Merkle in the bib but **does not discuss** authenticated
   data structures in Related Work. A one-line distinction would preempt the
   obvious "isn't this just a hash-linked list?" reviewer reflex. See gap G2.

4. **Functional-graph / Pollard-rho iteration of a single function.** The
   paper notes the chain can become "rho-shaped" on an `h`-collision (Section
   6). That is precisely the functional-graph structure of iterating one map
   (Pollard rho; Flajolet & Odlyzko, "Random mapping statistics",
   *EUROCRYPT '89*). Not a prior-art *threat* (different purpose) but the
   right citation if the rho-shape discussion is kept.

5. **Church/Scott encodings under encryption.** No prior work found that
   encodes `cons` as a *cipher map* (a total function with the four cipher-map
   properties). The closure-as-data move is classical (SICP); doing it with a
   cipher map as the procedure appears novel.

### TARGETED VERDICT (the one question that matters)

**Is "encode a data structure as the orbit of a single function under an
XOR-accumulating hash chain, with information-theoretic per-element leakage
bounded by orbit size" genuinely novel?**

**Yes, with two recommended citations.** No located prior work encodes an
*arbitrary-payload data structure* as the orbit of *one* function under a
*payload-history-accumulating* hash chain, nor frames per-element leakage via
an orbit-size counting bound. The closest constructions (Lamport chains,
Merkle/authenticated structures, hash-chain traversal) differ in either
*payload* (none) or *goal* (integrity, not confidentiality). The overlaps are
**not surface-label collisions on the main claim**. They are genuine
neighbours on *sub-claims*:
  - the **checkpoint/skip optimization** IS the known fractal/pebbling
    traversal technique (Jakobsson 2002): cite it;
  - the **hash-linked-structure** surface invites an authenticated-data-
    structure comparison (Merkle/Naor-Nissim/Tamassia): distinguish it.
Neither sinks the novelty; both should be acknowledged so a hostile reviewer
cannot say "they missed the obvious prior art."

---

## D. Quantitative information flow (QIF), situating the orbit bound

- Shannon, *BSTJ* 27, 1948. Cited (entropy/MI currency). Correct.
- Smith, "On the foundations of quantitative information flow", *FoSSaCS
  2009*. Cited (min-entropy leakage, the move beyond Shannon). Correct.
- **Not cited, the standard modern reference**: Alvim, Chatzikokolakis,
  McIver, Morgan, Palamidessi, Smith, *The Science of Quantitative
  Information Flow*, Springer 2020 (g-leakage, channel-capacity bounds). The
  paper mentions "g-leakage" (Section 9) without a g-leakage citation; Smith
  2009 introduces min-entropy leakage but the g-leakage generalization is
  Alvim et al. (*CSF 2012* and the 2020 book). Minor citation gap G3.

**On the tool itself:** the orbit-closure bound `H(X|V) >= H(X) - log2|orbit|`
is a `log2(support)` bound on mutual information, the most elementary QIF
bound (data-processing plus max-entropy-on-finite-support). It is standard and
correctly applied. The paper *honestly* flags it as loose and notes sharper
min-entropy/g-leakage forms are left open (Section 9), appropriate for a
draft. A reviewer from the QIF community would accept the framing but note
that channel-capacity and min-entropy bounds are the expected next step.

---

## E. Evaluation norms

This is a theory-only paper (no experiments; `experiments: []` in state).
Confidentiality/leakage claims of this kind are normally validated either
(a) by proof (done here for length/order/per-element-counting) or (b) by
leakage-abuse simulation against the stated leakage profile (the SSE/STE
norm). Option (b) is not attempted and is not expected for a first draft, but
is the natural empirical complement, and the cipher-maps library in the
ecosystem already runs comparable experiments, so it is feasible future work.

---

## Gaps to surface to specialists

- **G1 (citation/related-work):** SSE/STE leakage-function tradition (Curtmola
  2006; Cash 2014; Chase-Kamara 2010) is the closest methodological neighbour
  to Section 6 and is uncited. *Suggestion-level.*
- **G2 (related-work, higher priority):** Authenticated data structures
  (Naor-Nissim 1998; Tamassia 2003) and hash-linked lists are the obvious
  "isn't this a Merkle list?" comparison; Merkle is in the bib but never
  discussed. Add a one-line integrity-vs-confidentiality distinction. *Minor.*
- **G3 (citation):** "g-leakage" named without its citation (Alvim et al.
  CSF 2012 or 2020 book). *Suggestion-level.*
- **G4 (citation, targeted):** The checkpoint/skip-list traversal optimization
  is the known fractal-traversal technique (Jakobsson, ISIT 2002;
  Coppersmith-Jakobsson, FC 2002) and should be credited. *Minor.*

None of these is a novelty threat to the central contributions. The core
claims (designed orbits as a construction primitive; the code-data duality
over a secret; the orbit-as-leakage-to-orbit-as-construction inversion) are
novel against the surveyed literature.
