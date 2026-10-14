# Bounded paper venue assessment

Checked 2026-10-14 against publisher and journal sources. This assessment concerns
one peer-reviewed research paper, not a preprint, poster, software release or
institutional-credit determination. No submission, account access, contact or
spending occurred. Structured evidence and access limits are in
[paper-venue-records.json](paper-venue-records.json).

**Selected paper:** *Canonical Realizations of Prefix-Decoded Linear Sources*.
The [contribution gate](2026-10-14-paper-contribution-gate.md) gives a bounded go
to this theory note and rejects the native-rebuilding study as the lead. The
note concerns a decoder-preserving linear map, sharp realization dimension and
a polynomial construction from an explicit witness. It is a structural normal
form, with distinct leaves and a uniform linear source; it is not an inverse-law
synthesis algorithm, native-retrieval speedup or security theorem. Its precise
relationship to coding/matroid results must remain explicit; historical priority
is unresolved.

**Decision:** Information Processing Letters (IPL) remains the best concise
format/scope target. RAIRO — Theoretical Informatics and Applications is now a
stronger subject-matched alternative, conditional on its narrower AI-writing
policy and missing journal instructions. The Computer Journal, Section A,
remains a broader ordinary-paper fallback with the clearest accessible submission
instructions. These are scope judgments, not predictions of acceptance or review
speed. No current dedicated short-paper category was verified for the latter
two journals. The gate justifies preparing one modest paper, not a guarantee
that an editor will consider the contribution sufficiently substantial.

| Route | Verified scope and format | Decision-specific assessment |
| --- | --- | --- |
| **IPL** | Original fundamental computing research; rigorous experimental work may be considered when sufficiently broadly interesting; normally at most **nine printed pages**. | First target for the compact normal-form theorem and witness construction. Nine printed pages is not a verified nine-page submission-file rule. |
| **RAIRO ITA** | Original high-level theoretical computer science and applications, including algorithms and cryptography. Numeric length cap and separate short-communication type not verified. | Direct theory alternative for the selected note. Free publishing is verified; AI-writing-policy fit and initial submission rules still need resolution. |
| **The Computer Journal, Section A** | Theory, software/systems methods, algorithm design and analysis, and discrete mathematics. Ordinary research paper; current short-note category and numeric length cap not found in inspected guidance. | Broader theory/algorithm fallback. State the normal form and constructive value clearly; avoid an unsupported security framing. Section D excludes fundamental cryptography. |

Scope sources: [IPL publisher description](https://shop.elsevier.com/journals/information-processing-letters/0020-0190),
[Computer Journal scope](https://academic.oup.com/comjnl/pages/About),
[RAIRO ITA editorial system](https://ita.nestor-edp.org/).

## IPL: useful target, incomplete submission audit

The publisher describes a reviewing process for its short research papers.
The journal-specific guide, including the alternate ISSN-form URL, could not
be retrieved in this pass; the journal insights page returned HTTP 403. Thus
the exact review/anonymity model, initial file requirements, compulsory
declarations and any supplementary-material/page-count rules remain unresolved.
Subscription availability is verified, but this does **not** establish a
zero-charge author route. Current journal-specific APC and other charges were
not verified. No numerical price or turnaround estimate is asserted.
[Publisher description](https://shop.elsevier.com/journals/information-processing-letters/0020-0190)
and [unretrieved author guide](https://www.sciencedirect.com/journal/information-processing-letters/publish/guide-for-authors).

One bounded follow-up verified that the official pricing page links an APC
workbook. A normal HTTPS download of that workbook returned HTTP 403 before any
bytes could be parsed into rows. The IPL record for ISSN 0020-0190 therefore
could not be extracted; no price or zero-charge author route is inferred.
The page also warns that listed prices may change.
[Publisher pricing page](https://www-prod.elsevier.com/about/policies-and-standards/pricing/journals)
and [unretrieved APC workbook](https://legacyfileshare.elsevier.com/els_com_pricing/article-publishing-charge.xlsx).

Elsevier's current publisher policy permits supportive AI assistance with human
oversight, verification and responsibility. Manuscript assistance requires a
separate declaration naming the tool, use and oversight; AI-assisted research
and code development belong in Methods. AI cannot be an author, and generated
text must reflect the human author's actual intellectual contribution. This
project needs substantive disclosure, not a grammar-only statement.
[Elsevier AI policy](https://www.elsevier.com/about/policies-and-standards/generative-ai-policies-for-journals)

Elsevier generally allows preprints anywhere at any time, but its sharing page
explicitly identifies journal-specific exceptions, including some double-anonymous
journals. IPL-specific confirmation remains open because its guide was not
retrieved. No preprint has been posted.
[Elsevier sharing policy](https://www.elsevier.com/about/policies-and-standards/sharing)

## The Computer Journal: clearest verified fallback

Peer review is explicit: handling editors select reviewers, whose identities
are withheld from authors. Author instructions require names and affiliations
in the manuscript; together these support preparing a named submission, though
the page does not label the model with the phrase “single anonymous.” Reviewer
criteria include originality, interest and a significant contribution; this is
not a venue for a merely correct reapplication of known methods.
[Reviewer guidelines](https://academic.oup.com/comjnl/pages/reviewer_guidelines)

Initial preparation: use the journal LaTeX template plus PDF, or a single-column,
double-spaced manuscript with 25 mm margins; include author details, full/short
titles, figures/tables and references. ORCID is required; the guide permits a
personal address with a valid ORCID. Include funding/conflict disclosures, a
data-availability statement and figure alt text. AI use, including code/data
work, is disclosed in both the cover letter and Methods or Acknowledgements;
AI tools cannot be authors. Preprints do not prevent submission, and their
status/DOI must be updated after acceptance. Standard and paid open-access
licences are available: the standard route avoids the optional OA purchase,
but an all-inclusive zero-cost guarantee was not established. Extensive proof
changes can incur charges. Concurrent submission and resubmission of previously
rejected papers are disallowed. The inspected guide states no numeric research
paper limit; absence of a limit here is not evidence of an unlimited format.
[Author instructions](https://academic.oup.com/comjnl/pages/Manuscript_Preparation_Submission)

## RAIRO ITA: theory fit, free publishing, narrower AI wording

The publisher's active Nestor system states that articles currently appear
under Subscribe to Open, open access at no author charge, with CC BY 4.0.
[Editorial system](https://ita.nestor-edp.org/)
The publisher explicitly calls Nestor the journal's submission and peer-review
system, migrated on July 1, 2025. This supports the peer-reviewed-paper route,
not any particular review speed.
[Publisher migration notice](https://articlestatus.edpsciences.org/is/ita/home.php)

The journal instructions remain inaccessible. Initial package, anonymity and
article-length rules are **unverified**. The free S2O statement is current
evidence, not a perpetual fee promise.

The accessible central EDP policy, marked updated September 2025, permits
AI-writing assistance to improve language, grammar or clarity under human
oversight. Authors remain responsible; AI is not an author or a cited source.
Any writing use must be disclosed at submission with tool, version and role.
The policy says it does not cover research/data-analysis uses. Consequently,
substantive agent drafting is not expressly authorized by this wording; disclosure
alone does not establish compliance. This is a real policy-fit check for the
present workflow, not a finding that AI-assisted research is forbidden. Central
review policy confirms expert peer review but leaves single/double anonymity
to journals.
[EDP publishing and AI policy](https://www.edpsciences.org/fr/politique-de-publication-et-ethique)

EDP's central policy permits repository deposit of all versions of open-access
articles, including the submitted manuscript, without embargo, and tells
authors to check journal-specific policies. This establishes a publisher
archiving route. A RAIRO-specific statement about preprints during review and
any anonymity conditions remains unverified.
[EDP copyright and self-archiving policy](https://www.edpsciences.org/fr/authors/copyright-and-licensing)

## Remaining decision and preparation gates

All three routes are regular journals rather than dated conference tracks.
No special-issue deadline was identified in the inspected general pages;
no claim of a guaranteed rolling window or rapid decision is needed. There is
no reason to select an unverified poster/workshop route merely for a date.

Prepare the selected concise theorem note around the map, sharp count, witness
construction and fixed-label obstructions, keeping the native study outside the
main paper. Then finish **only the chosen venue's** missing checks: IPL's
guide/anonymity/fees first; RAIRO's guide/anonymity/length and AI-writing fit if
that route is selected; or the Computer Journal's article-type and length
selection. The bounded access pass above is complete; unresolved fields stay
explicit rather than prompting an expanded venue search. Do not pay for optional
open access or assume an SIUE publishing agreement or doctoral-credit rule.

JOSS is not added as a fourth route: the prior triage's software-development
eligibility issue remains, and this task concerns a research-result paper.
Neither a DOI nor an ePrint deposit substitutes for the requested peer review.
