import sys
import tempfile
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parent))

import build_live_zip_and_import as build


def test_find_importer_uses_explicit_path_without_spotlight():
    with tempfile.TemporaryDirectory() as temporary:
        app = Path(temporary) / "fixture.app"
        binary = app / "Contents/MacOS/LivePhotoImporter"
        binary.parent.mkdir(parents=True)
        binary.write_text("", encoding="utf-8")

        with patch.object(
            build.subprocess,
            "run",
            side_effect=AssertionError("mdfind should not run when explicit importer is valid"),
        ):
            assert build.find_importer(app) == app.resolve()
