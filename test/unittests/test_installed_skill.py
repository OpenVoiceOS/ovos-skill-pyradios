"""The installed package, without the help of the source tree."""
import subprocess
import sys
import tempfile
import unittest


class TestInstalledSkill(unittest.TestCase):
    def test_imports_outside_the_source_tree(self):
        with tempfile.TemporaryDirectory() as empty:
            result = subprocess.run([sys.executable, "-E", "-c", "import ovos_skill_pyradios"],
                                    cwd=empty, capture_output=True, text=True)
        self.assertEqual(result.returncode, 0, result.stderr[-600:])


if __name__ == "__main__":
    unittest.main()
