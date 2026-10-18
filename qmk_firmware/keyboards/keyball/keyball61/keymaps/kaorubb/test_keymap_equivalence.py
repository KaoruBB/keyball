"""Compare all compiled keycodes after building both kaorubb firmwares."""
import runpy, unittest
from pathlib import Path


class KeymapEquivalenceTest(unittest.TestCase):
    def test_every_layer_matches_keyball44(self):
        here = Path(__file__).resolve().parent
        original = runpy.run_path(str(here.parents[2]/'keyball44/keymaps/kaorubb/verify_firmware.py'))['FirmwareTest']
        ported = runpy.run_path(str(here/'verify_firmware.py'))['FirmwareTest']
        original.setUpClass()
        ported.setUpClass()
        self.assertEqual(len(ported.keys), 13)
        for layer,(expected,actual) in enumerate(zip(original.keys,ported.keys,strict=True)):
            with self.subTest(layer=layer): self.assertEqual(actual, expected)


if __name__ == '__main__': unittest.main()
