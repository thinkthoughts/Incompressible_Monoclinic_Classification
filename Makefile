PYTHON ?= python
export PYTHONDONTWRITEBYTECODE=1
export OPENBLAS_NUM_THREADS=1
.PHONY: paper exact figures check supplement lines orbit final-contact check-pdf contacts audit-figures manifest review replay preview

exact: BUILD_FLAGS = --exact
exact: paper

paper:
	$(PYTHON) scripts/build.py $(BUILD_FLAGS)
	$(PYTHON) scripts/registers.py
	$(PYTHON) scripts/inspect_pdf.py
	$(PYTHON) scripts/check_bookends.py
	$(PYTHON) scripts/object_inventory.py

figures:
	$(PYTHON) scripts/placement_grid.py
	$(PYTHON) scripts/illustrate.py
	$(PYTHON) scripts/isothermic_figures.py
	$(PYTHON) scripts/draw_atlas.py
	$(PYTHON) scripts/sections.py
	$(PYTHON) scripts/algebra_plates.py
	$(PYTHON) scripts/rigid_atlas.py
	$(PYTHON) scripts/render_case_figures.py

manifest:
	$(PYTHON) scripts/manifest.py

preview:
	$(PYTHON) scripts/preview.py

review: check-pdf citations lean-index
	$(PYTHON) scripts/check_package.py
	$(PYTHON) scripts/check_comparison.py
	$(PYTHON) scripts/check_review.py
	$(PYTHON) scripts/check_routes.py
	$(PYTHON) scripts/check_style.py
	$(PYTHON) scripts/check_navigation.py
	$(PYTHON) scripts/check_opening.py
	$(PYTHON) scripts/check_bridge.py
	$(PYTHON) scripts/check_algebra.py
	$(PYTHON) scripts/check_assembly.py
	$(PYTHON) research/check_tests.py
	$(PYTHON) research/check_force.py

replay:
	$(PYTHON) scripts/replay.py

check: review
	$(PYTHON) scripts/replay.py check

supplement:
	$(PYTHON) verification/supplement.py

lines:
	$(PYTHON) verification/lines.py

orbit:
	cd verification/H && $(PYTHON) -Bu verify.py

final-contact:
	cd verification/U && $(PYTHON) -Bu verify.py

check-pdf:
	$(PYTHON) scripts/inspect_pdf.py
	$(PYTHON) scripts/check_bookends.py

audit-figures:
	$(PYTHON) scripts/figure_checks.py

contacts:
	mkdir -p docs/contact
	$(PYTHON) scripts/contact.py release/Monoclinic.pdf docs/contact/pages- 36 157

ASSETS ?= assets
.PHONY: citations lean-index lean-source lean-unpack lean-cache lean lean-full verify-full evidence
citations:
	$(PYTHON) scripts/check_citations.py
lean-index:
	$(PYTHON) lean/check.py
lean-source:
	$(PYTHON) lean/check.py --source --assets "$(ASSETS)"
lean-unpack:
	$(PYTHON) lean/check.py --extract --assets "$(ASSETS)"
evidence:
	$(PYTHON) lean/check.py --evidence --assets "$(ASSETS)"
lean-cache: lean-unpack
	$(PYTHON) lean/run.py cache
lean: lean-unpack
	$(PYTHON) lean/run.py build
lean-full: lean-unpack
	$(PYTHON) lean/run.py full
verify-full: review replay
