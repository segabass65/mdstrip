#!/usr/bin/env python3

from argparse import ArgumentParser
from pathlib import Path
from sys import exit as sys_exit
from typing import cast

from src.controller import Controller
from src.managers.config import ConfigManager
from src.managers.markdown import MarkdownManager
from src.managers.repo import RepoManager


if __name__ == "__main__":
    arg_parser = ArgumentParser(description="")

    _ = arg_parser.add_argument("md_path", type=Path, help="")
    _ = arg_parser.add_argument("output_path", type=Path, help="")

    _ = arg_parser.add_argument("-r", "--repo-path", type=Path, help="")
    _ = arg_parser.add_argument("-c", "--config-path", type=Path, help="")
    _ = arg_parser.add_argument(
        "-p", "--config-dir-paths", type=Path, nargs="+", help=""
    )

    args = arg_parser.parse_args()

    md_path = cast(Path, args.md_path)
    output_path = cast(Path, args.output_path)

    repo_path = cast(Path | None, args.repo_path)
    config_path = cast(Path | None, args.config_path)
    config_dir_paths = cast(list[Path] | None, args.config_dir_paths)

    markdown_manager = MarkdownManager(md_path, output_path)
    repo_manager = RepoManager(repo_path)
    config_manager = ConfigManager()

    if not config_path is None:
        config_manager.path = config_path

    if not config_dir_paths is None:
        config_manager.dir_paths = tuple(config_dir_paths)

    controller = Controller(repo_manager, config_manager, markdown_manager)

    sys_exit(not controller.dump_markdown())
