from pathlib import Path
from re import IGNORECASE, MULTILINE, Match, Pattern
from re import compile as re_compile

from bs4 import BeautifulSoup
from markdown_it import MarkdownIt
from rfc3986 import is_valid_uri    # pyright: ignore[reportMissingTypeStubs, reportUnknownVariableType]


class MarkdownManager:
    _ALERT_PATTERN: Pattern[str] = re_compile(
        r"^\s*>\s*\[!(?P<type>NOTE|TIP|IMPORTANT|WARNING|CAUTION)\]\s*$",
        MULTILINE | IGNORECASE
    )
    _LINK_PATTERN: Pattern[str] = re_compile(
        r"(?P<is_img>!)?\[(?P<text>[^\]]*)\]\((?P<dest>[^)]+)\)"
    )

    def __init__(
        self,
        input_path: Path | None = None,
        output_path: Path | None = None
    ) -> None:

        self._input_path: Path | None = input_path
        self._output_path: Path | None = output_path

        self._md: str | None = None

    @property
    def input_path(self) -> Path | None:
        return self._input_path

    @input_path.setter
    def input_path(self, input_path: Path) -> None:
        self._input_path = input_path

    @property
    def output_path(self) -> Path | None:
        return self._output_path

    @output_path.setter
    def output_path(self, output_path: Path) -> None:
        self._output_path = output_path

    def get_md(self, config: dict[str, str]) -> str | None:
        if self._md is None:
            return

        def is_valid_url(url: str) -> bool:
            return is_valid_uri(
                url,
                require_scheme=True,
                require_authority=True
            )

        def get_key(path: str) -> str:
            return "tree" if Path(path).is_dir() else "blob"

        def rewrite_link(match: Match[str]) -> str:
            dest = match.group("dest")

            if is_valid_url(dest):
                return match.group()

            if match.group("is_img"):
                key = "content"
            else:
                key = get_key(dest)

            return match.expand(
                rf"\g<is_img>[\g<text>]({config[key].format(path=dest)})"
            )

        md = self._ALERT_PATTERN.sub("", self._LINK_PATTERN.sub(
            rewrite_link,
            self._md
        ))

        md_lines = md.splitlines()

        for token in reversed(MarkdownIt("gfm-like").parse(md)):
            if token.type == "html_block":
                if not token.map:
                    continue

                soup = BeautifulSoup(token.content, "html.parser")

                for tag in soup.find_all():
                    if tag.name == "img":
                        src = tag.get("src")

                        if isinstance(src, str) and not is_valid_url(src):
                            tag["src"] = config["content"].format(path=src)

                    elif tag.name == "a":
                        href = tag.get("href")

                        if isinstance(href, str) and not is_valid_url(href):
                            tag["href"] = config[get_key(href)].format(
                                path=href
                            )

                md_lines[token.map[0]:token.map[1]] = (
                    soup.prettify().splitlines()
                )

        return f"{"\n".join(md_lines)}\n"

    def load(self) -> bool:
        if not self._input_path:
            return False

        with open(self._input_path, "r") as file:
            self._md = file.read()

        return True

    def dump(self, config: dict[str, str]) -> bool:
        md = self.get_md(config)

        if not self._output_path or md is None:
            return False

        with open(self._output_path, "w") as file:
            _ = file.write(md)

        return True
