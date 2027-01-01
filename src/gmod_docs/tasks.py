"""Console commands used by uv for local documentation workflows."""

from __future__ import annotations

import subprocess
import sys


def build() -> None:
  """Build the static Zensical site."""
  raise SystemExit(_run_zensical(["build", *sys.argv[1:]]))


def serve() -> None:
  """Run the local Zensical development server."""
  raise SystemExit(_run_zensical(["serve", "-a", "localhost:44", *sys.argv[1:]]))


def _run_zensical(args: list[str]) -> int:
  return subprocess.call([sys.executable, "-m", "zensical", *args])
