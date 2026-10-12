PYTHON ?= .venv/bin/python
NATIVE_BUILD ?= build/native
RIBBON_HELPER = $(abspath $(NATIVE_BUILD)/ribbon_bridge)

.PHONY: test native coverage demo ensemble-demo

native:
	cmake -S native -B $(NATIVE_BUILD)
	cmake --build $(NATIVE_BUILD) -j 4

test: native
	TRAPDOOR_RIBBON_BRIDGE="$(RIBBON_HELPER)" $(PYTHON) -m pytest

coverage: native
	TRAPDOOR_RIBBON_BRIDGE="$(RIBBON_HELPER)" $(PYTHON) -m pytest --cov=trapdoor_framework --cov-report=term-missing --cov-report=json:build/coverage.json --cov-report=html:build/coverage-html

demo: native
	TRAPDOOR_RIBBON_BRIDGE="$(RIBBON_HELPER)" $(PYTHON) -m trapdoor_framework.demo

ensemble-demo:
	$(PYTHON) -m trapdoor_framework.ensemble_demo
