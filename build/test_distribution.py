#!/usr/bin/env python3
"""Check the release boundary using valid and deliberately contaminated archives."""

import hashlib
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from check_distribution import inspect_distribution


class DistributionBoundary(unittest.TestCase):
    def setUp(self):
        self.scratch = tempfile.TemporaryDirectory(prefix="abx2t_distribution_")
        self.addCleanup(self.scratch.cleanup)
        self.folder = Path(self.scratch.name)

    def archive(self, names):
        path = self.folder / "release.zip"
        with ZipFile(path, "w") as zipped:
            for name in names:
                zipped.writestr(name, b"fixture")
        path.with_name(path.name + ".sha256").write_text(
            f"{hashlib.sha256(path.read_bytes()).hexdigest()}  {path.name}\n", encoding="utf-8")
        return path

    def test_single_executable_is_accepted(self):
        for executable in ["Abx2t", "Abx2t.exe"]:
            self.assertEqual(inspect_distribution(self.archive([executable]), executable)["files"], [executable])

    def test_extra_files_are_refused(self):
        for extra in ["testdata/original/sample.docx", "testdata/converted/sample.pdf", "results.json", "Abx2t.pdb", "__MACOSX/._Abx2t"]:
            with self.subTest(extra=extra), self.assertRaises(ValueError):
                inspect_distribution(self.archive(["Abx2t", extra]), "Abx2t")

    def test_wrong_checksum_is_refused(self):
        path = self.archive(["Abx2t"])
        path.with_name(path.name + ".sha256").write_text("0" * 64 + "  release.zip\n", encoding="utf-8")
        with self.assertRaises(ValueError):
            inspect_distribution(path, "Abx2t")

    def test_embedded_test_document_is_refused(self):
        path = self.archive(["Abx2t"])
        assets = self.folder / "assets.zip"
        with ZipFile(assets, "w") as zipped:
            zipped.writestr("testdata/sample.docx", b"fixture")
        with self.assertRaises(ValueError):
            inspect_distribution(path, "Abx2t", assets)


if __name__ == "__main__":
    unittest.main()
