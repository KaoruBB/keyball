"""Verify every Keyball61 layer against the Keyball44 behavior and unused keys."""
import runpy, struct, unittest
from pathlib import Path

shared = runpy.run_path(str(Path(__file__).resolve().parents[3]/'keyball44/keymaps/kaorubb/verify_firmware.py'))
ProfileSelectionTest = shared['ProfileSelectionTest']


class FirmwareTest(shared['FirmwareTest']):
    keyboard = 'keyball61'
    matrix_size = 80
    # Physical 61 matrix indices in the canonical 44 matrix order (including gaps).
    positions = (8,9,10,12,13,14, 16,17,18,20,21,22, 24,25,26,28,29,30,
                 None,34,36,37,38,39,
                 48,49,50,52,53,54, 56,57,58,60,61,62, 64,65,66,68,69,70,
                 None,73,None,None,78,79)

    @classmethod
    def read_keymaps(cls):
        addr,sz = cls.symbols['kaorubb_keymaps']
        data = bytes(cls.memory[i] for i in range(addr,addr+sz))
        layers = list(struct.iter_unpack('<44H', data))
        addr,sz = cls.symbols['kaorubb_key_positions']
        positions = bytes(cls.memory[i] for i in range(addr,addr+sz))
        return [tuple(layer[pos-1] if pos else 0 for pos in positions) for layer in layers]

    def test_compact_storage_fits_all_layers(self):
        self.assertEqual(self.symbols['kaorubb_keymaps'][1], 13*44*2)
        self.assertEqual(self.symbols['kaorubb_key_positions'][1], 80)
        self.assertNotIn('keymaps', self.symbols, 'Unused introspection array must be removed by LTO')

    def test_all_additional_keys_are_disabled(self):
        # Left: row 1, row 4 col 7, row 5 cols 1/2. Right: row 1, row 4 col 1, row 5 col 7.
        extra = (0,1,2,4,5,6,31,32,33, 40,41,42,44,45,46,71,72)
        active = set(self.positions) - {None}
        self.assertEqual(len(active), 44)
        for layer in self.physical_keys:
            for pos,key in enumerate(layer):
                if pos not in active: self.assertEqual(key, 0, f'Unused matrix position {pos}')
            for pos in extra: self.assertEqual(layer[pos], 0)

    def test_no_keys_require_disabled_features(self):
        for layer in self.physical_keys:
            for key in layer:
                self.assertFalse(0x5280 <= key <= 0x52bf, 'One Shot is disabled to save flash')

    def test_usb_identity_is_keyball61(self):
        addr,sz = self.symbols['DeviceDescriptor']
        data = bytes(self.memory[i] for i in range(addr,addr+sz))
        self.assertEqual(data[8:12], bytes.fromhex('57590001'))


if __name__ == '__main__': unittest.main()
