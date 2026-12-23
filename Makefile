PROJECT_FILE ?= pyproject.toml

DESTDIR ?=
PKG_TYPE ?= deb
PREFIX ?= /usr/local

override _get = $(shell tomlq -r "$(1)" "$(PROJECT_FILE)")

PROJECT_NAME := $(call _get,.project.name)

ASSETS_DIR := $(call _get,.tool.mdstrip.dirs.assets)
BUILD_DIR := $(call _get,.tool.mdstrip.dirs.build)
SRC_DIR := $(call _get,.tool.mdstrip.dirs.src)

BIN_FILE := $(BUILD_DIR)/$(PROJECT_NAME)
INSTALLED_FILE := $(DESTDIR)/$(PREFIX)/bin/$(PROJECT_NAME)


.PHONY: all build diagrams

all: build

diagrams:
	@uv run pyreverse $$(find "$(SRC_DIR)" -type f -name "*.py") -o png \
	--source-roots "$(SRC_DIR)" -d "$(ASSETS_DIR)"

build:
	@uv run nuitka "$(SRC_DIR)/$(PROJECT_NAME).py" --onefile \
	--output-dir="$(BUILD_DIR)" --output-filename="$(PROJECT_NAME)"

install:
	@[ -f "$(BIN_FILE)" ] || $(MAKE)
	install "$(BIN_FILE)" "$(INSTALLED_FILE)" -D -m 755

uninstall:
	rm -f "$(INSTALLED_FILE)"
