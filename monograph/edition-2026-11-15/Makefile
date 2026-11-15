.PHONY: all clean
.DELETE_ON_ERROR:
all: build/main.pdf

build/main.pdf: main.tex notation.sty references.bib
	mkdir -p build
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex > build/pass1.txt
	cd build && BIBINPUTS=..: bibtex main > bibtex.txt
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex > build/pass2.txt
	pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex > build/pass3.txt

clean:
	rm -rf build
