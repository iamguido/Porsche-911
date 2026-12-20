"""Synthetic test vectors only; no vehicle measurements are claimed."""

import unittest

from brake_pressure_can106 import decode_brake_pressure_kpa


class BrakePressureCAN106Tests(unittest.TestCase):
    def test_synthetic_vectors(self):
        for payload, expected in (
            ("0000000000000000", -3000),
            ("0000640000000000", 0),
            ("0000650000000000", 30),
            ("0000C80000000000", 3000),
            ("0000000100000000", 4680),
            ("0000FF0300000000", 27690),
            ("FFFF64FCFFFFFFFF", 0),
        ):
            with self.subTest(payload=payload):
                self.assertEqual(decode_brake_pressure_kpa(0x106, bytes.fromhex(payload)), expected)

    def test_reject_other_id(self):
        with self.assertRaises(ValueError):
            decode_brake_pressure_kpa(0x107, bytes(8))

    def test_reject_short_or_oversized_frame(self):
        for length in (0, 3, 9):
            with self.subTest(length=length), self.assertRaises(ValueError):
                decode_brake_pressure_kpa(0x106, bytes(length))


if __name__ == "__main__":
    unittest.main()
