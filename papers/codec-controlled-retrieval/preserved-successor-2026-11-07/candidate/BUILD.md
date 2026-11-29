# Build the revised manuscript

Run from this directory with TeX Live, latexmk and Poppler installed:

```bash
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=_build manuscript.tex
cp _build/manuscript.pdf manuscript.pdf
pdftoppm -scale-to 1600 -png manuscript.pdf _build/page
```

This is a 7 November 2026 author-review candidate based on the preserved 5 November revision of the separate
20 October candidate. Its identity with the exact submitted manuscript has not
been verified. Author declarations previously supplied are retained; approval of
this new version and portal resubmission are separate pending steps.
