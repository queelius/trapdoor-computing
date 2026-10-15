PYTHON ?= python3
TEMPLATE = build/vendor/oup-authoring-template/oup-authoring-template.cls

.PHONY: paper

$(TEMPLATE): ../submission/vendor/oup-authoring-template-1.5.zip
	mkdir -p build/vendor
	$(PYTHON) -m zipfile -e $< build/vendor

paper: $(TEMPLATE)
	TEXINPUTS="./build/vendor/oup-authoring-template//:" latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build paper.tex
	cp build/paper.pdf paper.pdf
