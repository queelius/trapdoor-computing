# Trapdoor-Computing Notation

**Status**: conventions guide for the trapdoor-computing paper family.
**Authority**: the canonical *symbol registry* is the table in
`cipher-map-formalism.md` Section 8 ("Canonical Notation"). This
document explains the *conventions* behind those symbols: the three
notational levels (value, function, type), the cipher functor that
unifies them, and the rule for which form to write where. If this
document and the spine table ever disagree on a symbol, the spine
table wins; record the drift in `cross-paper-consistency.md`.

The categorical language below is an organizing device, not a
load-bearing part of any proof (per the provenance note in the root
`CLAUDE.md`). It earns its place by making the notation regular.

---

## 0. The three levels, at a glance

The trusted machine works with three kinds of latent object. Each has
a cipher counterpart, and each counterpart has its own default
notation:

| Latent object (trusted) | Cipher counterpart | Default notation | What it is |
|---|---|---|---|
| type `X` | cipher space | `C_s(X)` | a SET of bit strings (a subset of `{0,1}^n`) |
| function `f : X -> Y` | cipher map | `f-hat` | a total function `{0,1}^n -> {0,1}^n` |
| value `x in X` | cipher value | `enc_s(x, k)` | one bit string in `C_s(X)` |

"Default notation" is the form you should write unless you have a
reason to deviate. The rest of this document says why the three forms
differ and when to switch.

(Throughout, `f-hat` is the ASCII rendering of the LaTeX `\hat f`.)

---

## 1. One operator underneath: the cipher functor `C_s`

The three rows are the same operation at different levels. The cipher
functor `C_s` sends each latent object to its cipher counterpart:

- on a type `X`: `C_s(X)` is the cipher space (the image of `enc_s`, a
  set of bit strings);
- on a function `f : X -> Y`: `C_s(f)` is the cipher map realizing
  `f`, written `f-hat`. So `C_s(f) = f-hat`;
- on a value `x in X` (seen as a point `x : 1 -> X`): `C_s(x)` is a
  point of `C_s(X)`, that is, a cipher value of `x`.

This is the unity worth seeing: `C(X)`, `C(f)`, `C(x)` are all "apply
the cipher functor." The surface notation is *not* uniform (`C_s(X)`,
but `f-hat`, but `enc_s(x,k)`) for the two reasons in Section 2; that
is a choice about which data to keep visible, not a sign that the
three are different operations.

---

## 2. Two facts that shape the surface notation

**(a) The hat marks a cipher MAP, because only maps are approximate.**
A cipher map carries a correctness parameter `eta`: `dec(f-hat(enc(x,k)))`
equals `f(x)` only up to error `eta`. The hat is the standard
"approximate realization" decoration (as in an estimator
`theta-hat`). Cipher values and cipher spaces carry no such error:
`enc_s(x,k)` is an *exact* encoding and `C_s(X)` is an *exact* set. So
the hat belongs on `f` and nowhere else. Do not write `x-hat` for a
cipher value or `X-hat` for a cipher space; there is nothing
approximate there to mark.

**(b) Cipher-ification is one-to-many (homophonic), and the
multiplicity is surfaced where it is operationally load-bearing.** A
value `x` has `K(x) >= 1` distinct encodings; they COEXIST in `C_s(X)`
at run time, and which one you hold matters (homophonic uniformity,
randomized rekeying, and noise injection all turn on the
representation index). So the value-level notation exposes the index:
`enc_s(x, k)`, with `k` in `{0, ..., K(x)-1}`. A function `f` also has
many cipher-map realizations, but those are build-time ALTERNATIVES:
the trusted machine constructs one `f-hat` and the tuple fixes it. So
the map-level notation suppresses the realization choice: just
`f-hat`.

The asymmetry in Section 0 is the product of (a) and (b): the hat is
the map-only approximation mark, and the visible index is the
value-only homophonic enumerator.

---

## 3. Cipher values: `enc`, representations, fibers

`enc_s : X x {0, ..., K(x)-1} -> {0,1}^n` is the value encoder (a named
component of the cipher-map tuple `(f-hat, enc, dec, s)`).

- `enc_s(x, k)`: ONE cipher value, the `k`-th encoding of `x`.
- fiber of `x`: `{ enc_s(x, k) : 0 <= k < K(x) } = dec_s^{-1}(x)`, the
  set of all encodings of `x` (this is `C_s` applied to the point
  `x`); it has `K(x)` elements.
- `C_s(X)`: the union of all fibers,
  `{ enc_s(x,k) : x in X, 0 <= k < K(x) } = im(enc_s)`, the whole
  cipher space.

`dec_s : {0,1}^n -> Y u {bot}` runs the other way, collapsing every
encoding back to its value (up to `eta`): `dec_s(enc_s(x,k)) = x`. So
`enc_s` introduces values into `C_s(X)`, `dec_s` eliminates them, and
`C_s(X)` is the space they bridge.

In one line: `enc_s(x,k)` is a point; the fiber is the `K(x)` points
that share a value; `C_s(X)` is all points.

---

## 4. Cipher maps: `f-hat` and its subscripts

`f-hat : {0,1}^n -> {0,1}^n` is the cipher map for `f` (the function
component of the tuple), equivalently `C_s(f)`.

A subscript on the hat names WHICH LATENT FUNCTION, under one fixed
secret: `f-hat_1, ..., f-hat_m` are the cipher maps for distinct
functions `f_1, ..., f_m` (as in a composition chain
`f-hat_m . ... . f-hat_1`). Do not also push a SECRET index onto the
hat. When the same `f` is realized under several secrets (rekeying),
the secret belongs on the functor, not the hat:

> same `f`, secrets `s_1, s_2`: write `C_{s_1}(f)` and `C_{s_2}(f)`,
> not `f-hat_1` and `f-hat_2`.

This keeps each row of a rekeying diagram self-consistent (the secret
subscript matches across `C_{s_i}(X)`, `C_{s_i}(f)`, `C_{s_i}(Y)`) and
avoids colliding with the function-index use of `f-hat_i`. Realization
freedom of a single map (rare, e.g. comparing two seeds) takes a
superscript `f-hat^{(i)}` and a word of prose, never an overloaded
`enc`; see Section 6.

---

## 5. The exponential coherence: `C(A -> B)`

Function types are objects too, so `C_s(A -> B)` is a cipher space.
The cipher exponential identity (algebraic-cipher-types, Prop 4.3)
says it is exactly the space of cipher maps:

> `C_s(A -> B) = { cipher maps C_s(A) -> C_s(B) }`.

So a single cipher map `f-hat` wears two hats at once: it is the
functor's value `C_s(f)` (the action on the arrow `f`) AND a point of
the cipher type `C_s(A -> B)` (an inhabitant of the exponential
object). The bit-string function `f-hat : {0,1}^n -> {0,1}^n` is the
concrete presentation common to both readings. Slogan
(algebraic-cipher-types): the cipher exponential is the cipher map
abstraction itself.

This is why `C(f) = f-hat` is consistent with `C(A -> B)` being a
type: `f-hat` is an element of that type.

---

## 6. The `enc(f, i)` question, resolved

It is tempting to unify by writing `enc_s(f, i) = f-hat_i`, paralleling
`enc_s(x, k)` for values: a function would have indexed cipher-map
realizations the way a value has indexed encodings. The *instinct* is
correct (cipher-ification is one-to-many at every level), and it is
already captured by the functor `C_s`. But do not adopt `enc(f, i)` as
notation, for three concrete reasons:

1. **`enc` is the value encoder**, a fixed component of the tuple
   `(f-hat, enc, dec, s)`. Overloading it onto functions conflates it
   with `f-hat`, a different component of the same tuple.
2. **The index does not mean the same thing.** Value encodings
   `enc(x,k)` coexist in `C_s(X)` at run time; map realizations are
   build-time alternatives (the tuple fixes one `f-hat`). One
   enumerates coexisting points; the other would enumerate
   constructions you did not build.
3. **The slot `f-hat_i` is already taken**, for "the cipher map of the
   `i`-th function `f_i`" (composition chains, naturality). Repurposing
   it for "the `i`-th realization of one `f`" collides.

Resolution: keep `enc_s(x,k)` for values and `f-hat` for maps; let
`C_s(.)` be the single conceptual unifier across levels; index map
realizations, on the rare occasion you must, with `f-hat^{(i)}` and
prose, never by overloading `enc`.

---

## 7. Secrets, subscripts, abbreviations

- The secret `s` parameterizes everything: `C_s(X)`, `enc_s`, `dec_s`,
  and `f-hat` (derived from `s`). Drop the subscript (`C(X)`, `enc`,
  ...) when one secret is fixed and clear from context.
- With two or more secrets `s_1, s_2, ...` (rekeying), abbreviate the
  encoder and decoder at `s_i` to `enc_i, dec_i` (that is,
  `enc_i := enc_{s_i}`). Keep the secret explicit on cipher spaces and
  on the functor-applied-to-a-function: `C_{s_1}(X)`, `C_{s_1}(f)`.
- Rekeying map between secrets: `r_{s_1 -> s_2}` (macro `\rekey`).

---

## 8. Canonical symbols and LaTeX macros

The authoritative symbol registry (`eta`, `epsilon`, `mu`, `delta`,
`K(x)`, `p`, `D`, `Q`, the measures M1/C1/...) is the table in
`cipher-map-formalism.md` Section 8. Do not restate it here; match it.

Shared macros (every paper's preamble): `\fhat` (`f-hat`), `\ghat`,
`\rhat` (`r-hat`), `\enc`, `\dec`, `\B` (`{0,1}`), `\cipher{X}`
(`C(X)`), `\cipherS{X}{s}` (`C_s(X)`), `\rekey{s_1}{s_2}`
(`r_{s_1 -> s_2}`), `\orbitF` (`orbit_F`). A future shared
`trapdoor-macros.sty` would remove per-paper drift; see the
reconciliation report.

---

## 9. Do-not-write list

- `X-hat` for a cipher space: write `C_s(X)`. (Types are not
  approximated.)
- `x-hat` for a cipher value: write `enc_s(x, k)`. (Values are exact;
  surface the index `k`.)
- `enc_s(f, i)` for a cipher map: write `f-hat` (or `C_s(f)`). See
  Section 6.
- `f-hat_i` to mean "the `i`-th realization of `f`": the subscript is a
  *function* index. Use `f-hat^{(i)}` if you must index realizations.
- `f-hat_i` to mean "`f` under secret `s_i`": the subscript is a
  *function* index. For a varying secret write `C_{s_i}(f)`.
- "Definition 1.1" when citing the cipher-map tuple from Cipher Maps
  (`towell2026cipher`): in that built paper it is **Definition 3.1**.
  (The spine's own canonical statement of the tuple is its Definition
  1.1; do not confuse the spine's internal number with the cited
  paper's number.)
