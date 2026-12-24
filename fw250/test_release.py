import unittest
import build
import check


class ReleaseTests(unittest.TestCase):
    def test_unknown_binary_rejected(self):
        for value in (b"", bytes(403968), b"MZ"):
            with self.assertRaises(ValueError):
                build.compatibility(value)

    def test_log(self):
        hooks = [f"[Frame Warp] test (+0x{v}) now passes through the add-on" for v in check.HOOKS.values()]
        self.assertEqual(check.inspect(hooks + ["[Frame Warp] warped 12"]), (set(check.HOOKS), False, True))
        self.assertEqual(check.inspect(hooks[:1] + ["[Frame Warp] warped 0", "warped 12"])[0], {"camera"})
        self.assertEqual(check.inspect(["[Frame Warp] camera tracking unavailable", "[Frame Warp] warped 0"]), (set(), True, False))

    def test_consistent_hash(self):
        self.assertEqual(check.ADDON, build.RESULT)


if __name__ == "__main__":
    unittest.main()
