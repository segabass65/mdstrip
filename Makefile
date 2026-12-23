PROJECT_FILE ?= pyproject.toml

override get = $(shell tomlq -r '$(1)' '$(PROJECT_FILE)')

PROJECT_NAME := $(call get,.project.name)

ASSETS_DIR := $(call get,.tool.mdstrip.dirs.assets)
BUILD_DIR := $(call get,.tool.mdstrip.dirs.build)
SRC_DIR := $(call get,.tool.mdstrip.dirs.src)


.PHONY: all build diagrams

all: build

diagrams:
	@uv run pyreverse $$(find '$(SRC_DIR)' -type f -name "*.py") -o png \
	--source-roots '$(SRC_DIR)' -d '$(ASSETS_DIR)'

build:
	@uv run nuitka '$(SRC_DIR)/$(PROJECT_NAME).py' --onefile \
	--output-dir='$(BUILD_DIR)' --output-filename='$(PROJECT_NAME)'
