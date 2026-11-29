PYTHON ?= python3
TEMPLATE = build/vendor/oup-authoring-template/oup-authoring-template.cls

.PHONY: paper test reproduce coverage

$(TEMPLATE): vendor/oup-authoring-template-1.5.zip
	mkdir -p build/vendor
	$(PYTHON) -m zipfile -e $< build/vendor

paper: $(TEMPLATE)
	TEXINPUTS="./build/vendor/oup-authoring-template//:" latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build paper.tex
	cp build/paper.pdf paper.pdf

test:
	$(PYTHON) -m pytest -q reproduction/test_codec_geometry.py

reproduce:
	mkdir -p reproduction/output
	$(PYTHON) reproduction/run.py --max-depth 4 --output reproduction/output/results.json
	cmp reproduction/results.json reproduction/output/results.json
	$(PYTHON) reproduction/independent_checks.py > reproduction/output/independent-checks.txt

coverage:
	mkdir -p reproduction/output
	$(PYTHON) -m coverage run --branch --source=reproduction --omit='*/test_*.py,*/independent_checks.py' --data-file=reproduction/output/.coverage -m pytest -q reproduction/test_codec_geometry.py
	$(PYTHON) -m coverage report --data-file=reproduction/output/.coverage -m
	$(PYTHON) -m coverage json --data-file=reproduction/output/.coverage -o reproduction/output/coverage.json
