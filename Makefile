PROJECT_FILE ?= pyproject.toml

DESTDIR ?=
PKG_TYPE ?= deb
PREFIX ?= /usr/local

override _get = $(shell tomlq -r "$(1)" "$(PROJECT_FILE)")

PROJECT_NAME := $(call _get,.project.name)
DESCRIPTION := $(call _get,.project.description)
VERSION := $(call _get,.project.version)

LICENSE := $(call _get,.project.license)

AUTHOR_NAME := $(call _get,.project.authors[0].name)
AUTHOR_EMAIL := $(call _get,.project.authors[0].email)

REPOSITORY_URL := $(call _get,.project.urls.Repository)

ASSETS_DIR := $(call _get,.tool.mdstrip.dirs.assets)
BUILD_DIR := $(call _get,.tool.mdstrip.dirs.build)
DIST_DIR := $(call _get,.tool.mdstrip.dirs.dist)
PKGS_DIR := $(call _get,.tool.mdstrip.dirs.pkgs)
SRC_DIR := $(call _get,.tool.mdstrip.dirs.src)

MAINTAINER ?= $(AUTHOR_NAME) <$(AUTHOR_EMAIL)>

BIN_FILE := $(BUILD_DIR)/$(PROJECT_NAME)
INSTALLED_FILE := $(DESTDIR)/$(PREFIX)/bin/$(PROJECT_NAME)


.PHONY: all diagrams build install uninstall package release

all: build

diagrams:
	@uv run pyreverse $$(find "$(SRC_DIR)" -type f -name "*.py") -o png \
	--source-roots "$(SRC_DIR)" -d "$(ASSETS_DIR)"

build:
	@uv run nuitka "$(SRC_DIR)/$(PROJECT_NAME).py" --onefile \
	--output-dir="$(BUILD_DIR)" --output-filename="$(PROJECT_NAME)"

install:
	@[ -f "$(BIN_FILE)" ] || $(MAKE)
	install -D -m 755 "$(BIN_FILE)" "$(INSTALLED_FILE)"

uninstall:
	rm -f "$(INSTALLED_FILE)"

package:
	@$(MAKE) install DESTDIR="$(DIST_DIR)" PREFIX=usr

	@fpm \
		--description "$(DESCRIPTION)" \
		--license "$(LICENSE)" \
		--url "$(REPOSITORY_URL)" \
		--vendor "$(AUTHOR_NAME)" \
		-C "$(DIST_DIR)" \
		-f \
		-m "$(MAINTAINER)" \
		-n "$(PROJECT_NAME)" \
		-p "$(PKGS_DIR)" \
		-s dir \
		-t "$(PKG_TYPE)" \
		-v "$(VERSION)" \
		-x .gitignore \
		.

release:
	@$(MAKE) package
	@$(MAKE) package PKG_TYPE=pacman
	@$(MAKE) package PKG_TYPE=rpm
