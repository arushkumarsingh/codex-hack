from __future__ import annotations

import argparse
import sys


def _add_scan(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("scan", help="Scan a repo for references")
    p.add_argument("repo", help="Path to repo")
    p.add_argument("--lang", choices=["python", "js", "ts", "auto"], default="auto")
    p.add_argument("--out", required=True, help="Output JSON path")
    p.set_defaults(func=_cmd_scan)


def _add_analyze(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("analyze", help="Analyze scan output")
    p.add_argument("repo", help="Path to repo")
    p.add_argument("--in", dest="input_path", required=True, help="Input JSON path")
    p.add_argument("--out", required=True, help="Output JSON path")
    p.set_defaults(func=_cmd_analyze)


def _add_validate(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("validate", help="Validate a deletion plan")
    p.add_argument("repo", help="Path to repo")
    p.add_argument("--plan", required=True, help="Plan JSON path")
    p.add_argument("--cmd", required=True, help="Command to run (quoted)")
    p.set_defaults(func=_cmd_validate)


def _add_apply(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("apply", help="Apply or dry-run a deletion plan")
    p.add_argument("repo", help="Path to repo")
    p.add_argument("--plan", required=True, help="Plan JSON path")
    p.add_argument("--mode", choices=["dry-run", "apply"], default="dry-run")
    p.set_defaults(func=_cmd_apply)


def _add_report(subparsers: argparse._SubParsersAction) -> None:
    p = subparsers.add_parser("report", help="Render a report from a plan")
    p.add_argument("--plan", required=True, help="Plan JSON path")
    p.add_argument("--format", choices=["text", "json"], default="text")
    p.set_defaults(func=_cmd_report)


def _cmd_scan(args: argparse.Namespace) -> int:
    return 0


def _cmd_analyze(args: argparse.Namespace) -> int:
    return 0


def _cmd_validate(args: argparse.Namespace) -> int:
    return 0


def _cmd_apply(args: argparse.Namespace) -> int:
    return 0


def _cmd_report(args: argparse.Namespace) -> int:
    return 0


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="sdx", description="Safe delete workflow CLI")
    subparsers = parser.add_subparsers(dest="command")

    _add_scan(subparsers)
    _add_analyze(subparsers)
    _add_validate(subparsers)
    _add_apply(subparsers)
    _add_report(subparsers)

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)

    if not getattr(args, "command", None):
        parser.print_help()
        return 2

    return int(args.func(args))


if __name__ == "__main__":
    raise SystemExit(main())
