"""Smoke test: run the docformatter command with a TOML configuration file."""

import subprocess
import tempfile
from pathlib import Path

CONFIG = "[tool.docformatter]\npre-summary-space = true\n"
SOURCE = 'def f():\n    """\n    return nothing\n    """\n'
EXPECTED = 'def f():\n    """ Return nothing."""\n'


def run(*args, cwd):
    return subprocess.run(["docformatter", *args], cwd=cwd).returncode


with tempfile.TemporaryDirectory() as tmp:
    Path(tmp, "pyproject.toml").write_text(CONFIG)
    module = Path(tmp, "module.py")
    module.write_text(SOURCE)

    # 3 is docformatter's "format required" exit code
    assert run("--check", "module.py", cwd=tmp) == 3
    run("--in-place", "module.py", cwd=tmp)
    # the space after the opening quotes comes from pyproject.toml
    assert module.read_text() == EXPECTED, module.read_text()
    assert run("--check", "module.py", cwd=tmp) == 0
