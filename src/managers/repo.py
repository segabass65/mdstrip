from pathlib import Path
from urllib.parse import urlparse

from git import Repo


class RepoManager:
    def __init__(self, path: Path | None = None) -> None:
        self._path: Path | None = path

        self._branch: str | None = None
        self._url: str | None = None

        self._url_netloc: str | None = None
        self._url_path: str | None = None

    @property
    def path(self) -> Path | None:
        return self._path

    @property
    def branch(self) -> str | None:
        return self._branch

    @property
    def url(self) -> str | None:
        return self._url

    @property
    def url_netloc(self) -> str | None:
        return self._url_netloc

    @property
    def url_path(self) -> str | None:
        return self._url_path

    def load(self) -> None:
        with Repo(self._path) as repo:
            branch = repo.active_branch.name
            url = repo.remotes.origin.url.removesuffix(".git")

        parse_result = urlparse(url)

        self._branch = branch
        self._url = url
        self._url_netloc = parse_result.netloc
        self._url_path = parse_result.path

    @path.setter
    def path(self, path: Path | None) -> None:
        self._path = path
