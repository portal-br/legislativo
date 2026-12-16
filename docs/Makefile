# Makefile for Sphinx documentation
.DEFAULT_GOAL   = help
SHELL           = bash

# You can set these variables from the command line.
SPHINXOPTS      ?=
PAPER           ?=

# Internal variables.
GREEN=`tput setaf 2`
RESET=`tput sgr0`
# The documentation shares the virtual environment at the root of the
# repository with the backend: its dependencies are the `docs` group of
# backend/pyproject.toml, installed by default.
REPOSITORY_FOLDER := $(realpath ..)
BACKEND_FOLDER  := $(REPOSITORY_FOLDER)/backend
VENV_FOLDER     := $(REPOSITORY_FOLDER)/.venv
BIN_FOLDER      := $(VENV_FOLDER)/bin
export UV_PROJECT_ENVIRONMENT := $(VENV_FOLDER)
export VIRTUAL_ENV := $(VENV_FOLDER)
SPHINXBUILD     = $(BIN_FOLDER)/sphinx-build
DOCS_DIR        = ./docs/
BUILDDIR        = ./_build
PAPEROPT_a4     = -D latex_paper_size=a4
PAPEROPT_letter = -D latex_paper_size=letter
ALLSPHINXOPTS   = -d $(BUILDDIR)/doctrees $(PAPEROPT_$(PAPER)) $(SPHINXOPTS) $(DOCS_DIR)
VALEFILES       := $(shell find $(DOCS_DIR) -type f -name "*.md" -print)
VALEOPTS        ?=

# Add the following 'help' target to your Makefile
# And add help text after each target name starting with '\#\#'
.PHONY: help
help:  # This help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'


# environment management
$(SPHINXBUILD):
	@uv sync --project $(BACKEND_FOLDER)

.PHONY: install
install:  ## Create the virtual environment at the root of the repository and sync the backend and docs requirements
	@uv sync --project $(BACKEND_FOLDER)


.PHONY: init
init: clean install  ## Clean docs build directory and sync the Python virtual environment

.PHONY: clean
clean:  ## Clean docs build directory
	cd $(DOCS_DIR) && rm -rf $(BUILDDIR)/
# /environment management


# documentation builders
.PHONY: html
html: $(SPHINXBUILD)  ## Build html
	@$(BIN_FOLDER)/sphinx-build -b html $(ALLSPHINXOPTS) $(BUILDDIR)/html
	@echo
	@echo "Build finished. The HTML pages are in $(BUILDDIR)/html."

.PHONY: livehtml
livehtml: $(SPHINXBUILD)  ## Rebuild Sphinx documentation on changes, with live-reload in the browser
	@$(BIN_FOLDER)/sphinx-autobuild \
		--ignore "*.swp" \
		--port 8050 \
		-b html $(DOCS_DIR) "$(BUILDDIR)/html" $(SPHINXOPTS) $(O)

.PHONY: dirhtml
dirhtml: $(SPHINXBUILD)
	@$(BIN_FOLDER)/sphinx-build -b dirhtml $(ALLSPHINXOPTS) $(BUILDDIR)/dirhtml
	@echo
	@echo "Build finished. The HTML pages are in $(BUILDDIR)/dirhtml."

.PHONY: singlehtml
singlehtml: $(SPHINXBUILD)
	@$(BIN_FOLDER)/sphinx-build -b singlehtml $(ALLSPHINXOPTS) $(BUILDDIR)/singlehtml
	@echo
	@echo "Build finished. The HTML page is in $(BUILDDIR)/singlehtml."

.PHONY: text
text: $(SPHINXBUILD)
	@$(BIN_FOLDER)/sphinx-build -b text $(ALLSPHINXOPTS) $(BUILDDIR)/text
	@echo
	@echo "Build finished. The text files are in $(BUILDDIR)/text."

.PHONY: changes
changes: $(SPHINXBUILD)
	@$(BIN_FOLDER)/sphinx-build -b changes $(ALLSPHINXOPTS) $(BUILDDIR)/changes
	@echo
	@echo "The overview file is in $(BUILDDIR)/changes."

.PHONY: rtd-prepare
rtd-prepare:  ## Prepare environment on Read the Docs
	asdf plugin add uv
	asdf install uv latest
	asdf global uv latest

.PHONY: rtd-pr-preview  ## Build pull request previews on Read the Docs
rtd-pr-preview: rtd-prepare $(SPHINXBUILD) ## Build pull request preview on Read the Docs
	$(SPHINXBUILD) -b html $(ALLSPHINXOPTS) ${READTHEDOCS_OUTPUT}/html/

.PHONY: build
build: html  ## Build documentation in HTML format

# /documentation builders


# test
.PHONY: linkcheck
linkcheck: $(SPHINXBUILD)  ## Run linkcheck
	@$(BIN_FOLDER)/sphinx-build -b linkcheck $(ALLSPHINXOPTS) $(BUILDDIR)/linkcheck
	@echo
	@echo "Link check complete; look for any errors in the above output " \
		"or in $(BUILDDIR)/linkcheck/ ."

.PHONY: linkcheckbroken
linkcheckbroken: $(SPHINXBUILD)  ## Run linkcheck and show only broken links
	@$(BIN_FOLDER)/sphinx-build -b linkcheck $(ALLSPHINXOPTS) $(BUILDDIR)/linkcheck | GREP_COLORS='0;31' grep -wi "broken\|redirect" --color=always | GREP_COLORS='0;31' grep -vi "https://github.com/plone/volto/issues/" --color=always && if test $$? = 0; then exit 1; fi || test $$? = 1
	@echo
	@echo "Link check complete; look for any errors in the above output " \
		"or in $(BUILDDIR)/linkcheck/ ."

.PHONY: doctest
doctest: $(SPHINXBUILD)  ## Test snippets in the documentation
	@$(BIN_FOLDER)/sphinx-build -b doctest $(ALLSPHINXOPTS) $(BUILDDIR)/doctest
	@echo "Testing of doctests in the sources finished, look at the " \
	      "results in $(BUILDDIR)/doctest/output.txt."

.PHONY: vale
vale: $(SPHINXBUILD)  ## Run Vale style, grammar, and spell checks
	@$(BIN_FOLDER)/vale sync
	@$(BIN_FOLDER)/vale --no-wrap $(VALEOPTS) $(VALEFILES)
	@echo "Vale is finished; look for any errors in the above output."
	@echo

.PHONY: test
test: clean vale linkcheckbroken doctest  ## Clean docs build, then run vale, linkcheckbroken, and doctest

.PHONY: all
all: clean vale linkcheckbroken html  ## Clean docs build, then run linkcheckbroken, and build html
# /test
