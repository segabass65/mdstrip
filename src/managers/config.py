# pyright: reportAny=false

from collections import defaultdict
from copy import deepcopy
from os import environ
from pathlib import Path
from typing import Any, cast

from beartype.door import is_bearable
from pyjson5 import load

from src.managers.repo import RepoManager


class ConfigManager:
    _DEFAULT_CONFIG: dict[str | None, dict[str, str]] = {
        "github.com": {
            "blob": "{url}/blob/{branch}/{path}",
            "tree": "{url}/tree/{branch}/{path}",
            "content": "https://raw.githubusercontent.com{url_path}/{branch}/{path}"
        }
    }
    _DEFAULT_CONFIG[None] = _DEFAULT_CONFIG["github.com"]

    _DEFAULT_PATH: Path = Path("mdstrip.jsonc")
    _DEFAULT_DIR_PATHS: tuple[Path, Path, Path] = (
        Path(), Path("{XDG_CONFIG_HOME}"), Path("{APPDATA}")
    )

    def __init__(
        self,
        path: Path = _DEFAULT_PATH,
        dir_paths: tuple[Path, ...] = _DEFAULT_DIR_PATHS
    ) -> None:

        self._path: Path = path
        self._dir_paths: tuple[Path, ...] = dir_paths

        self._config: dict[str | None, dict[str, str]] = deepcopy(
            self._DEFAULT_CONFIG
        )

    @property
    def path(self) -> Path:
        return self._path

    @path.setter
    def path(self, path: Path) -> None:
        self._path = path

    @property
    def dir_paths(self) -> tuple[Path, ...]:
        return self._dir_paths

    @dir_paths.setter
    def dir_paths(self, dir_paths: tuple[Path, ...]) -> None:
        self._dir_paths = dir_paths

    def get_config(self, repo_manager: RepoManager) -> dict[str, str] | None:
        url_netloc = repo_manager.url_netloc
        config = self._config.get(url_netloc)

        if not config:
            config = self._config.get(None)

            if not config:
                return

        return {
            key: value.format(
                branch=repo_manager.branch,
                url=repo_manager.url,
                url_path=repo_manager.url_path,
                path="{path}"
            )
            for key, value in config.items()
        }

    def load(self) -> bool:
        default_environ = defaultdict(str, environ)
        formatted_path = Path(str(self._path).format_map(default_environ))

        for path in self._dir_paths:
            final_path = (
                Path(str(path).format_map(default_environ)) / formatted_path
            )

            if not final_path.is_file():
                continue

            with open(final_path, "r") as file:
                config = load(cast(Any, file))    # pyright: ignore[reportExplicitAny]

            if not is_bearable(config, dict[str | None, dict[str, str]]):
                continue

            merged_config = deepcopy(self._DEFAULT_CONFIG)

            for url_netloc, netloc_config in config.items():
                merged_config.setdefault(url_netloc, {}).update(
                    netloc_config
                )

            self._config = merged_config

            return True

        return False
