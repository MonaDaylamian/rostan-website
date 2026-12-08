PYTHON ?= python3
.PHONY: build preview test clean
build:
	$(PYTHON) scripts/build.py
preview: build
	$(PYTHON) -m http.server 8000 --bind 127.0.0.1 --directory dist
test:
	$(PYTHON) -m unittest discover -s tests -v
clean:
	rm -rf dist
