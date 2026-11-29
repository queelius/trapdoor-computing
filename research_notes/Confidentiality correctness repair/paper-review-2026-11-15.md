# Independent bounded review of the paper amendments

Date: 15 November 2026. Reviewed the working-tree amendments listed in `/tmp/paper-amendments-owned.json` against checkpoint `110e762`, with the preexisting untracked rekey manuscript compared against its preserved baseline. This is independent AI review, not formal verification, human peer review, a whole-corpus audit, or release approval. No manuscript, historical source, submission, or build product was changed by this reviewer.

## Result

The corrected Cipher Maps support-entropy theorem and coupling proof are sound. The Entropy Ratio paper's corrected common-support KL identity and continuity argument are sound. The notices consistently distinguish marginal flatness, complete observations, and semantic uncertainty; the nine opening notices expressly withdraw the affected legacy claims without claiming a full manuscript rewrite.

One retained hypothesis gap inside the Entropy Ratio theorem needs the small explicit correction below. No other consequential error was found in the specific replacement arguments or withdrawal notices reviewed here.

## Finding requiring a targeted correction

**Medium: one representation per value does not establish injectivity.** In `papers/maximizing-confidentiality/main.tex`, theorem `thm:entropy-decomposition`, part (2) and its proof infer that enc is injective merely from `K(x)=1`. The imported cipher-map tuple defines enc as a function and does not impose this injectivity. Correct computation of a noninjective latent function does not force it either. For uniform X on three elements, map two inputs to token 0 and the third to token 1. With a constant latent function, a constant exact evaluator and its decoder, K=1 and the populated support has size two, yet `H(Q)=h2(1/3)` differs from `H(D)=log2(3)`. The part-(2) displayed ratio would incorrectly equal one. Require K=1 **and an injective encoder** in this part and carry that hypothesis into its proof. This preserves the intended simple-substitution special case without changing the general corrected KL identity.

## Arguments and scope checked

- Cipher Maps defines the ratio using `N=|im(enc)|>1`, handles singleton support as undefined, states the full continuity inequality using actual TV distance d, and restricts substitution of an upper bound delta to the increasing branch. Its displayed simpler bound assumes delta at most one half, which is sufficient for every N at least two. The maximal-coupling argument correctly bounds conditional entropy by `h2(d)+d log2(N-1)`.
- The replacement operational section removes the invalid data-processing inference from token entropy to semantic leakage. Its visible-tag witness, balanced binary accuracy formula, distinction between actual hypothesis laws and a pooled uniform comparator, and conditional observer notation are correct. The replacement rekeying discussion correctly withdraws the token-count chain bound and distinguishes correlated from independently sampled keys.
- The Entropy Ratio theorem now consistently uses the populated image in its KL identity and part-(1) proof. Its part-(3) continuity proof uses delta at most one half and a common alphabet, so the upper-bound substitution is valid. The injective special case needs the explicit hypothesis identified above; it is distinct from the support repair itself.
- The common conditional transcript-support inequality is valid for the finite/discrete observations intended in these manuscripts, with finite expected log-support. An orbit in a realized execution is not the alphabet of complete observations. The notices do not represent this elementary inequality as a replacement construction-specific security theorem.
- The algebraic-types, closures, rekeying, security-model, program-construction, adaptive-allocation and paradigm notices accurately delimit the relevant withdrawals. Inline annotations identify the central orbit, tag-hiding, semantic-recovery, repeated-payload and chain claims. The repeated-payload XOR cancellation and correlated-key qualifications agree with the previously reproduced dossier witnesses.

## Notice and preservation checks

I checked that each of the nine changed manuscript sources contains exactly one dated opening notice before its abstract. Each explicitly says unrevised claims in withdrawn categories remain as draft history, rather than established results. The Markdown correction notices say their scope includes abstracts and conclusions and require further claim-level review. Updated local guidance/state files direct resumption to those amendments, superseding earlier readiness claims.

The codec correction notice links to the existing `preserved-successor-2026-11-07/` directory. I read that packet's README: it identifies the November 7 candidate/upload boundary, owning editable source and lifecycle record, and its preservation-only scope. The directory contains its manifest and source/upload material. I did not independently rehash the entire successor packet, verify a portal status, or validate its experiments in this review. The notice correctly avoids treating local June native uniform-span claims as current results.

The preserved rekey baseline exists and its SHA-256 is `b200ae4d7292308fbb116e59315ccaeb6d4266d18cffe9ca6536d5b39109b54d`, matching its README. The current rekey source contains the front notice and targeted chain/randomization annotations. This review verifies the preserved bytes against the recorded hash; it does not claim a Git history for the formerly untracked source.

## Remaining known release work

Legacy assertions remain printed under explicit supersession notices, including semantic interpretations of entropy, unsupported joint recovery and some stronger totality/privacy language. This is acceptable for the requested bounded amendment and does not make those assertions valid. A clean public edition still needs claim-by-claim rewrite or removal, consistent support and observation models throughout, construction/dependency review, verified bibliography and empirical pins, human author review, and complete build/layout validation. The old description of the continuity bound as simply “linear” also remains imprecise where it ignores the binary-entropy term; the corrected formulas themselves are valid.

I did not rebuild papers while the amendment worker was validating them, rerun unchanged witnesses, or assess unrelated composition, optimality, novelty, or venue claims. No new code feature is involved, so no new test suite was introduced. Build and visual results must be read from the worker's separate amendment report. Approval here is limited to the replacement mathematics and the accuracy of the explicit withdrawal/preservation boundaries, with disposition of the injectivity finding recorded below when fixed.

## Final disposition

The worker added injectivity as an explicit additional hypothesis in part (2), used it explicitly in the proof, and recorded the distinction in the Entropy Ratio correction notice. I checked all three changes; the finding is resolved. The adjacent entropy-ratio discussion now conditions the ratio on positive normalizing entropy, handles the singleton, and correctly states that neither endpoint alone establishes semantic confidentiality. Cipher Maps' untrusted-machine definition now describes access to encodings and filler without assuming their indistinguishability; it expressly says totality does not supply that assumption. These targeted follow-up changes are mathematically sound.

Final reviewed source SHA-256 values:

- `papers/maximizing-confidentiality/main.tex`: `5806995c4b28eea0248f92b130c8f0638e1d1e6dd9da5b738016ac653b0b9728`
- `papers/cipher-maps/paper/cipher_maps.tex`: `2d671796ffafd0c7aa58bbb8c87c7c6a5ee2e54df4cb007d299be88b20e7f7ab`

**Scoped approval:** no unresolved consequential error was found in the reviewed replacement arguments or the dated withdrawal/preservation notices. This approves the bounded amendment, not the legacy claims still printed beneath notices or an eventual public release. The known release work above remains outstanding.
