ASSETS_DIR = assets
SRC_DIR = src


diagrams:
	@uv run pyreverse -o png --source-roots $(SRC_DIR) \
	$(SRC_DIR)/*.py $(SRC_DIR)/managers/*.py -d $(ASSETS_DIR)
