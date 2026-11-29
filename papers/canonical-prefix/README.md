# Linear Sources for Prefix Decoders: Leaf Laws and Grouped Outputs

This is the permanent working directory for Alexander Richard Towell's paper.
Resume here rather than in the former Codex worktree.

## Publication checkpoint

The Computer Journal, manuscript **COMPJ-2026-10-1485**. Resubmitted on
20 October 2026 after the institutional-email correction. The last verified
state is receipt confirmed, awaiting editorial processing; no newer venue check
was made during the 11 November relocation.

- [Editable journal source and submitted PDF](paper/)
- [Submission history, declarations, receipts and validation](research/journal-submission-2026-10-16/README.md)
- [Integrated scientific review and claim-to-evidence map](research/paper-integration-2026-10-15/)
- [Grouped-label investigation](research/grouped-labels-2026-10-15/)
- [Portable reproducibility instructions](paper/supplement/README.md)

The portal is <https://mc.manuscriptcentral.com/compj>. Correspondence uses
`atowell@siue.edu`; the submitted manuscript lists `lex@metafunctor.com`.
Continue the existing manuscript record. The lifecycle tracker is
`~/github/pubs/papers/canonical-prefix.yaml`.

## Work locally

From this directory, build with `make -C paper paper` (LaTeX and latexmk required).
The `paper/vendor/` archive supplies the pinned OUP template locally.
The original submitted PDF and source archives remain unchanged under
`research/papers/canonical-prefix/submission-comjnl-2026-10-16/`.

Run the portable checks from `paper/supplement/`:

```sh
sha256sum -c SHA256SUMS
python3 -m pytest research/experiments/codec-geometry research/experiments/inverse-prefix research/experiments/grouped-labels -q
python3 -m unittest discover -s research/grouped-labels-2026-10-15/reviews/reproduction -p test_reproduce.py -v
```

## Provenance and preservation

`research/` preserves every tracked research file from commit
`17415b4431979a0909f938707f3155611af226b2` on
`codex/finite-trapdoor-framework`, including broader investigations, prior art,
negative findings, and earlier paper revisions. `MIGRATION.json` records hashes
and the single build-path adjustment in the editable copy. Frozen historical
records retain their original paths and dates; interpret their repository-root
paths relative to this directory. Older pre-submission statements are superseded
by the journal records above.

The source commit is retained by Git tag
`archive/canonical-prefix-submitted-2026-10-20`. History resides in this
repository, independently of the worktree directory. Substantive Codex assistance
is disclosed in the manuscript. Historical priority remains unresolved.
