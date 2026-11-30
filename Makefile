PYTHON ?= python3
.PHONY: check test
check:
	$(PYTHON) scripts/check_public_boundary.py
test:
	$(PYTHON) -m unittest discover -s tests -v
