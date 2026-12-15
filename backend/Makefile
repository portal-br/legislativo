### Defensive settings for make:
#     https://tech.davis-hansson.com/p/make/
SHELL:=bash
.ONESHELL:
.SHELLFLAGS:=-eu -o pipefail -c
.SILENT:
.DELETE_ON_ERROR:
MAKEFLAGS+=--warn-undefined-variables
MAKEFLAGS+=--no-builtin-rules

# We like colors
# From: https://coderwall.com/p/izxssa/colored-makefile-for-golang-projects
RED=`tput setaf 1`
GREEN=`tput setaf 2`
RESET=`tput sgr0`
YELLOW=`tput setaf 3`

# Python checks
UV?=uv

# installed?
ifeq (, $(shell which $(UV) ))
  $(error "UV=$(UV) not found in $(PATH)")
endif

# Settings of the repository, from repository.toml
include ../repoplone.mk
# This folder is the `backend` app
APP := .apps[] | select(.name == "backend")
# The add-on the app installs
ADDON := .packages[] | select(.apps | index("backend"))

IMAGE_TAG=latest
IMAGE_NAME := $(call setting,$(APP) | .image_name)
IMAGE_NAME_PREFIX := $(call setting,.container_images_prefix)

BACKEND_FOLDER=$(shell dirname $(realpath $(firstword $(MAKEFILE_LIST))))
REPOSITORY_FOLDER=$(realpath $(BACKEND_FOLDER)/..)

# The settings give absolute paths
ADDON_NAME := $(call setting,$(ADDON) | .name)
ADDON_FOLDER := $(call setting,$(ADDON) | .path)

PLONE_SITE_ID=Plone
PYTHON_VERSION := $(call setting,$(ADDON) | .python_version)
PLONE_VERSION := $(call setting,$(APP) | .base_package_version)
BASE_CONTENT_FOLDER := $(call setting,$(ADDON) | .code_path)/setuphandlers/basecontent
EXAMPLE_CONTENT_FOLDER := $(call setting,$(ADDON) | .code_path)/distributions/legislativo/content
PACKAGE_NAME := $(call setting,$(ADDON) | .name)

# The virtual environment is at the root of the repository, so the tests of
# the add-on and of the backend project run in the same environment
VENV_FOLDER=$(REPOSITORY_FOLDER)/.venv
export UV_PROJECT_ENVIRONMENT=$(VENV_FOLDER)
export VIRTUAL_ENV=$(VENV_FOLDER)
BIN_FOLDER=$(VENV_FOLDER)/bin

# Environment variables to be exported
export ALLOWED_DISTRIBUTIONS := portalmodelo
export PYTHONWARNINGS := ignore
export DOCKER_BUILDKIT := 1

all: build

# Add the following 'help' target to your Makefile
# And add help text after each target name starting with '\#\#'
.PHONY: help
help: ## This help message
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | sort | awk 'BEGIN {FS = ":.*?## "}; {printf "\033[36m%-30s\033[0m %s\n", $$1, $$2}'

.PHONY: debug-settings
debug-settings:  ## Debug settings
	@echo "Virtual Environment: $(VENV_FOLDER)"
	@echo "PYTHON_VERSION: $(PYTHON_VERSION)"
	@echo "PLONE_VERSION: $(PLONE_VERSION)"
	@echo "PACKAGE_NAME: $(PACKAGE_NAME)"
	@echo "ADDON_FOLDER: $(ADDON_FOLDER)"
	@echo "EXAMPLE_CONTENT_FOLDER: $(EXAMPLE_CONTENT_FOLDER)"
	@echo "BASE_CONTENT_FOLDER: $(BASE_CONTENT_FOLDER)"
	@echo "IMAGE_NAME: $(IMAGE_NAME)"

############################################
# Config
############################################
instance/etc/zope.ini instance/etc/zope.conf: instance.yaml ## Create instance configuration
	@echo "$(GREEN)==> Create instance configuration$(RESET)"
	@uvx cookiecutter -f --no-input -c 2.4.1 --config-file instance.yaml gh:plone/cookiecutter-zope-instance

.PHONY: config
config: instance/etc/zope.ini

############################################
# Installation / Cleanup
############################################
.PHONY: update-constraints
update-constraints: ## Update backend constraints
	@echo "$(GREEN)==> Update backend constraints$(RESET)"
	@$(REPOPLONE) deps constraints

.PHONY: sync
sync: update-constraints ## Sync project dependencies
	@echo "$(GREEN)==> Sync project dependencies$(RESET)"
	@uv sync

.PHONY: install
install: sync config ## Install Plone and dependencies

.PHONY: clean
clean: ## Clean installation and instance
	@echo "$(RED)==> Cleaning environment and build$(RESET)"
	@rm -rf $(VENV_FOLDER) pyvenv.cfg .installed.cfg instance/etc .pytest_cache .ruff_cache constraints* requirements*

.PHONY: remove-data
remove-data: ## Remove all content
	@echo "$(RED)==> Removing all content$(RESET)"
	rm -rf $(VENV_FOLDER) instance/var

############################################
# Server Actions
############################################
.PHONY: start
start: $(VENV_FOLDER) instance/etc/zope.ini ## Start a Plone instance on localhost:8080
	@uv run runwsgi instance/etc/zope.ini

.PHONY: console
console: $(VENV_FOLDER) instance/etc/zope.ini ## Start a console into a Plone instance
	@uv run zconsole debug instance/etc/zope.conf

.PHONY: create-site
create-site: $(VENV_FOLDER) instance/etc/zope.ini ## Create a new site from scratch
	@uv run zconsole run instance/etc/zope.conf ./scripts/create_site.py

############################################
# Example Content
############################################
.PHONY: update-base-content
update-base-content: $(VENV_FOLDER) ## Export base content inside package
	@echo "$(GREEN)==> Export base content into $(BASE_CONTENT_FOLDER) $(RESET)"
	if [ -d $(BASE_CONTENT_FOLDER)/content ]; then rm -r $(BASE_CONTENT_FOLDER)/* ;fi
	@uv run plone-exporter instance/etc/zope.conf $(PLONE_SITE_ID) $(BASE_CONTENT_FOLDER)

.PHONY: update-example-content
update-example-content: $(VENV_FOLDER) ## Export example content inside package
	@echo "$(GREEN)==> Export example content into $(EXAMPLE_CONTENT_FOLDER) $(RESET)"
	if [ -d $(EXAMPLE_CONTENT_FOLDER)/content ]; then rm -r $(EXAMPLE_CONTENT_FOLDER)/* ;fi
	@uv run plone-exporter instance/etc/zope.conf $(PLONE_SITE_ID) $(EXAMPLE_CONTENT_FOLDER)

############################################
# QA
############################################
.PHONY: lint
lint: ## Check and fix code base according to Plone standards
	@echo "$(GREEN)==> Lint codebase$(RESET)"
	@for folder in $(BACKEND_FOLDER) $(ADDON_FOLDER); do \
		(cd $$folder && \
			uvx ruff@latest check --fix . && \
			uvx ruff@latest format --check .) || exit 1; \
	done
	@cd $(ADDON_FOLDER) && uvx pyroma@latest -d . && uvx check-python-versions@latest . && uvx zpretty@latest --check src && $(BIN_FOLDER)/mypy src

.PHONY: format
format: ## Check and fix code base according to Plone standards
	@echo "$(GREEN)==> Format codebase$(RESET)"
	@for folder in $(BACKEND_FOLDER) $(ADDON_FOLDER); do \
		(cd $$folder && \
			uvx ruff@latest check --select I --fix . && \
			uvx ruff@latest format .) || exit 1; \
	done
	@cd $(ADDON_FOLDER) && uvx zpretty@latest -i src

############################################
# i18n
############################################
.PHONY: i18n
i18n: $(VENV_FOLDER) ## Update locales
	@echo "$(GREEN)==> Updating locales$(RESET)"
	@cd $(ADDON_FOLDER) && $(BIN_FOLDER)/python -m $(PACKAGE_NAME).locales

############################################
# Tests
############################################
.PHONY: test
test: test-addon test-project ## Run the tests of the add-on and of the backend project

.PHONY: test-addon
test-addon: $(VENV_FOLDER) ## Run the tests of the add-on
	@echo "$(GREEN)==> Test $(ADDON_NAME)$(RESET)"
	@cd $(ADDON_FOLDER) && $(BIN_FOLDER)/pytest

.PHONY: test-project
test-project: $(VENV_FOLDER) ## Run the tests of the backend project
	@echo "$(GREEN)==> Test the backend project$(RESET)"
	@cd $(BACKEND_FOLDER) && $(BIN_FOLDER)/pytest

.PHONY: test-coverage
test-coverage: $(VENV_FOLDER) ## Run the tests of the add-on with coverage
	@cd $(ADDON_FOLDER) && $(BIN_FOLDER)/pytest --cov=$(PACKAGE_NAME) --cov-report term-missing

############################################
# Container images
############################################
# The images build from the repository root, which holds the add-on in packages/
.PHONY: build-image
build-image:  ## Build Docker Images
	@echo "$(GREEN)==> Building $(IMAGE_NAME_PREFIX)-backend:$(IMAGE_TAG) $(RESET)"
	@docker build $(REPOSITORY_FOLDER) --platform linux/amd64 -t $(IMAGE_NAME_PREFIX)-backend:$(IMAGE_TAG) --progress plain -f $(BACKEND_FOLDER)/Dockerfile --build-arg PYTHON_VERSION=$(PYTHON_VERSION)
	@echo "$(GREEN)==> Building $(IMAGE_NAME_PREFIX)-demo:$(IMAGE_TAG) $(RESET)"
	@docker build $(REPOSITORY_FOLDER) --platform linux/amd64 --pull=false -t $(IMAGE_NAME_PREFIX)-demo:$(IMAGE_TAG) -f $(BACKEND_FOLDER)/Dockerfile.demo --build-arg IMAGE_TAG=$(IMAGE_TAG) --build-arg SEED=$(SEED)


############################################
# Acceptance Tests
############################################
.PHONY: acceptance-backend-start
acceptance-backend-start: ## Start backend acceptance server
	ZSERVER_HOST=0.0.0.0 ZSERVER_PORT=55001 LISTEN_PORT=55001 APPLY_PROFILES="$(PACKAGE_NAME):default" CONFIGURE_PACKAGES="plone.restapi,plone.volto,plone.volto.cors,$(PACKAGE_NAME)" $(BIN_FOLDER)/robot-server plone.app.robotframework.testing.VOLTO_ROBOT_TESTING

.PHONY: acceptance-image-build
acceptance-image-build:  ## Build Docker Images
	@docker build $(REPOSITORY_FOLDER) -t $(IMAGE_NAME_PREFIX)-backend-acceptance:$(IMAGE_TAG) -f $(BACKEND_FOLDER)/Dockerfile.acceptance --build-arg PLONE_VERSION=$(PLONE_VERSION) --build-arg PYTHON_VERSION=$(PYTHON_VERSION)

############################################
# Plone CLI
############################################
add: $(VENV_FOLDER)
	@uvx plonecli add $(filter-out $@,$(MAKECMDGOALS))
