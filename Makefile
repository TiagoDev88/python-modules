# Uso: make lint M=00
M ?= 00
PY = $(CURDIR)/.venv/bin/python

install:
	python3 -m venv .venv
	.venv/bin/python -m pip install flake8 mypy

lint:
	cd module-$(M) && $(PY) -m flake8 --exclude .venv . && $(PY) -m mypy .

.PHONY: install lint
