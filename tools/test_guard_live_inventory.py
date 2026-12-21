import io
import tempfile
import unittest
from pathlib import Path
from zipfile import ZipFile

from guard_live_inventory import ARM, BASE, bounded, inspect


def apk(name, data):
    buf = io.BytesIO()
    with ZipFile(buf, "w") as archive:
        archive.writestr(name, data)
        archive.writestr("assets/help.txt", b"PoePortStatus")
    return buf.getvalue()


class InventoryTests(unittest.TestCase):
    def test_matches_by_component_and_ignores_help(self):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "test.xapk"
            with ZipFile(path, "w") as bundle:
                bundle.writestr(BASE, apk("classes6.dex", b"/PTZ/Presets"))
                bundle.writestr(
                    ARM, apk("lib/arm64-v8a/libNetDEVSDK.so", b"LongHaulEnabled")
                )
            result = inspect(path)
            matches = result["literal_substrings"]
            self.assertEqual(matches["/PTZ/Presets"], ["classes6.dex"])
            self.assertEqual(
                matches["LongHaulEnabled"], ["lib/arm64-v8a/libNetDEVSDK.so"]
            )
            self.assertEqual(matches["PoePortStatus"], [])
            self.assertEqual(set(result["apk_sha256"]), {BASE, ARM})

    def test_size_limit(self):
        with ZipFile(io.BytesIO(apk("classes.dex", b"abcd"))) as archive:
            with self.assertRaises(ValueError):
                bounded(archive, "classes.dex", 3)
