from typing import cast

from src.managers.config import ConfigManager
from src.managers.markdown import MarkdownManager
from src.managers.repo import RepoManager


class Controller:
    def __init__(
        self,
        repo_manager: RepoManager | None = None,
        config_manager: ConfigManager | None = None,
        markdown_manager: MarkdownManager | None = None
    ) -> None:

        self._repo_manager: RepoManager | None = repo_manager
        self._config_manager: ConfigManager | None = config_manager
        self._markdown_manager: MarkdownManager | None = markdown_manager

    @property
    def repo_manager(self) -> RepoManager | None:
        return self._repo_manager

    @repo_manager.setter
    def repo_manager(self, repo_manager: RepoManager) -> None:
        self._repo_manager = repo_manager

    @property
    def config_manager(self) -> ConfigManager | None:
        return self._config_manager

    @config_manager.setter
    def config_manager(self, config_manager: ConfigManager) -> None:
        self._config_manager = config_manager

    @property
    def markdown_manager(self) -> MarkdownManager | None:
        return self._markdown_manager

    @markdown_manager.setter
    def markdown_manager(self, markdown_manager: MarkdownManager) -> None:
        self._markdown_manager = markdown_manager

    def load(self) -> bool:
        if not (
            self._repo_manager and
            self._config_manager and
            self._markdown_manager
        ):
            return False

        self._repo_manager.load()
        _ = self._config_manager.load()

        return self._markdown_manager.load()

    def dump_markdown(self) -> bool:
        if not self.load():
            return False

        config = cast(ConfigManager, self._config_manager).get_config(
            cast(RepoManager, self._repo_manager)
        )

        if not config:
            return False

        return cast(MarkdownManager, self._markdown_manager).dump(config)
