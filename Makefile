ASSETS_DIR = assets
BUILD_DIR = build
EXEC_FILE_NAME = mdstrip
SRC_DIR = src


.PHONY: all build diagrams

all: build

diagrams:
	@uv run pyreverse $$(find $(SRC_DIR) -type f -name "*.py") -o png \
	--source-roots $(SRC_DIR) -d $(ASSETS_DIR)

build:
	@uv run nuitka $(SRC_DIR)/$(EXEC_FILE_NAME).py --onefile \
	--output-dir=$(BUILD_DIR) --output-filename=$(EXEC_FILE_NAME)
