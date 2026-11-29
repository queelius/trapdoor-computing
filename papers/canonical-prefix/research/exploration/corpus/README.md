# Restarting this bounded corpus audit

This directory records the October 15, 2026 increment to
[`research/corpus.json`](../../corpus.json). Read
[`../provenance.md`](../provenance.md) for conclusions and
[`catalog.json`](catalog.json) for version-specific evidence. A capture is not
a reading record; only the recorded lines, blocks and pages count as inspected.

The retained material has several roles:

- `snapshots/`: captured source payloads and original PDF bytes. Four Bernoulli
  sources came from an authorized **private** repository; their presence here
  is not permission to publish them or evidence of earlier public availability.
- `metadata/`: sanitized repository discovery, visibility and commit records;
  public deposit and DOI responses; fetch outcomes. No credentials were retained.
- `extracted/`: derived HTML text, numbered article blocks and PDF text. The
  HTML block extraction omits stand-alone math divs; inspect the raw HTML or
  complete text extraction when formulas matter.
- `preview/`: the three PDF page renders actually inspected visually.
- `local-refresh.json` and `local-new-candidates.json`: bounded local change
  discovery. Their zero-change result applies to the recorded baseline and
  directory/suffix selection, not every file on the machine.

## Refresh procedure

Run this during an active research checkpoint or before a publication claim;
there is no scheduled crawler. Preserve prior snapshots and catalog versions.

1. Read the current research goal, scope review, coverage record and this
   catalog. Identify the claim whose provenance or unread coverage needs work.
   Do not recopy the 1,344-file inventory. Rehash its recorded paths and retain
   only changed, missing or newly relevant candidates. Its `roots` mapping is
   explicit; do not silently replace an old root with the current worktree.

2. Prefer structured GitHub MCP reads. Resolve repository visibility and HEAD
   before interpreting source history. For a known path, read the commit
   collection (`/repos/{owner}/{repo}/commits?path={path}&per_page=100`), follow
   pagination, and inspect relevant parent trees. An empty path history may
   reflect a move or subtree import. Follow known old paths; do not infer a
   creation date from absence. Pin new source captures to a commit and preserve
   the Git blob ID when available. For public files, an unauthenticated raw
   download is a useful independent byte check. Do not clone or modify live
   sibling repositories to obtain history.

3. The public Pages paths currently providing the three selected versions are
   `post/entropy-map/index.html`, `post/trapdoor-boolean-model/index.html`,
   and `post/rank-ordered-encrypted-search/index.html` in
   `queelius/queelius.github.io`; use the exact catalog URLs if a path changes.
   Discover links from the captured research hub/publications pages with an
   HTML parser. Recheck direct `metafunctor.com` routes only when useful: the
   recorded 503 responses are route failures, not evidence that a work is
   unavailable from its public mirror. Keep displayed original/modified dates,
   Git author/committer dates and retrieval dates in separate fields.

4. For a DOI, resolve the publisher or repository record and compare the title
   and authors; a plausible DOI string is insufficient. The corrected 2016
   record is `https://api.crossref.org/works/10.1109/CLOUDCOM.2016.0066`.
   Zenodo records are available at `/api/records/{record_id}`; verify the
   downloaded PDF against the returned checksum before recording a public
   version. Record record-creation, publication-date and PDF CreationDate
   separately. A deposited manuscript does not establish journal acceptance.

5. Save exact bytes, compute SHA-256 and deduplicate against both catalogs.
   Source, HTML and PDF variants remain separate unless their bytes match.
   A normalized article-text hash is an additional comparison aid, not proof
   that two works or their formulas are identical. Never normalize a raw
   snapshot in place. Preserve a failed route's URL, status and retrieval date
   rather than treating an error page as research content.

6. Read the specific gap. Record exact passages with line/block/PDF-page
   locators and a short interpretation. State untouched pages or sections.
   Check the historical version before crediting a passage to a page's old
   header date. Search findings against the current mathematical assumptions:
   distinct leaves versus merged output labels, fixed versus expected cost,
   fixed artifact versus independently sampled stages, and public disclosure
   versus private manuscript history are material differences here.

7. Add structured changed/new/unread/blocked records and update the narrative
   only for new evidence. Validate hashes and locators before claiming the
   increment complete. Leave the historical inventory and original sources
   unchanged; do not publish, push, contact authors or schedule background work.

## Lightweight integrity check

Run from the repository root. This checks retained snapshot bytes and the
historical inventory identity; it does not fetch sources or certify dates.

```bash
python3 - <<'PY'
import hashlib
import json
from pathlib import Path

root = Path('research/exploration/corpus')
catalog = json.loads((root / 'catalog.json').read_text())
baseline = root / catalog['baseline_inventory']
assert hashlib.sha256(baseline.read_bytes()).hexdigest() == catalog['baseline_inventory_sha256']
for version in catalog['versions']:
    payload = (root / version['snapshot']).read_bytes()
    assert len(payload) == version['bytes'], version['id']
    assert hashlib.sha256(payload).hexdigest() == version['sha256'], version['id']
print(f"Verified {len(catalog['versions'])} version snapshots and baseline inventory identity")
PY
```

For PDF extraction, `pdftotext -layout input.pdf output.txt` preserves the page
separators used in the recorded locators. Check a rendered page if the extracted
math is ambiguous. No implementation or theorem is validated merely by this
corpus integrity check.
