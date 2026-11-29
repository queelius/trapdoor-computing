PYTHON ?= python3

.PHONY: paper reproduce test coverage

paper:
	latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build paper.tex
	cp build/paper.pdf paper.pdf

reproduce:
	mkdir -p reproduction/output
	$(PYTHON) reproduction/run.py --max-depth 4 --output reproduction/output/results.json
	cmp reproduction/results.json reproduction/output/results.json
	$(PYTHON) reproduction/independent_checks.py > reproduction/output/independent-checks.txt

test:
	$(PYTHON) -m pytest -q reproduction/test_codec_geometry.py

coverage:
	mkdir -p reproduction/output
	$(PYTHON) -m coverage run --branch --source=reproduction --omit='*/test_*.py,*/independent_checks.py' --data-file=reproduction/output/.coverage -m pytest -q reproduction/test_codec_geometry.py
	$(PYTHON) -m coverage report --data-file=reproduction/output/.coverage -m
	$(PYTHON) -m coverage json --data-file=reproduction/output/.coverage -o reproduction/output/coverage.json
