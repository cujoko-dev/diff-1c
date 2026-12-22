import sys
from pathlib import Path
from unittest.mock import patch

from diff_1c.cli import get_argparser
from diff_1c.main import run


def test_run(tmp_path, monkeypatch):
    source = str(Path(__file__).parent / "data" / "test.epf")
    args = get_argparser().parse_args([source, source])
    monkeypatch.setattr("tempfile.tempdir", str(tmp_path))
    settings = {"tools": {"kdiff3": sys.executable}}
    monkeypatch.setattr("diff_1c.main.get_settings", lambda *a, **kw: settings)
    with patch("diff_1c.main.subprocess.check_call") as launch:
        run(args)

    launch.assert_called_once()
    command = launch.call_args[0][0]
    left, right = Path(command[3]), Path(command[6])
    assert left != right
    assert any(left.iterdir())
    assert any(right.iterdir())
