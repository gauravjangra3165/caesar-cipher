
import unittest
import g
from unittest.mock import patch
from io import StringIO
from contextlib import redirect_stdout



class TestCaesarCipher(unittest.TestCase):

    # 1. Basic encryption
    def test_encrypt(self):
        self.assertEqual(g.Encrypt("abc", 1), "bcd")

    # 2. Basic decryption
    def test_decrypt(self):
        self.assertEqual(g.Decrypt("bcd", 1), "abc")

    # 3. Uppercase encryption
    def test_encrypt_uppercase(self):
        self.assertEqual(g.Encrypt("ABC", 1), "BCD")

    # 4. Mixed case encryption
    def test_mixed_case(self):
        self.assertEqual(g.Encrypt("AbC", 1), "BcD")

    # 5. Special characters
    def test_special_characters(self):
        self.assertEqual(g.Encrypt("hello!", 1), "ifmmp!")

    # 6. Large key
    def test_large_key(self):
        self.assertEqual(g.Encrypt("abc", 27), "bcd")

    # 7. Key 26
    def test_key_26(self):
        self.assertEqual(g.Encrypt("abc", 26), "abc")

    # 8. Negative key
    def test_negative_key(self):
        self.assertEqual(g.Encrypt("abc", -1), "zab")

    # 9. Empty string
    def test_empty_string(self):
        self.assertEqual(g.Encrypt("", 3), "")

    # 10. Encryption and decryption round trip
    def test_encrypt_decrypt_roundtrip(self):
        original = "Hello World!"
        encrypted = g.Encrypt(original, 5)
        decrypted = g.Decrypt(encrypted, 5)
        self.assertEqual(decrypted, original)

    # 11. Valid key input
    def test_get_key_valid(self):
        with patch("builtins.input", return_value="5"):
            self.assertEqual(g.get_key(), 5)

    # 12. Invalid non-numeric key input
    def test_get_key_invalid_input(self):
        with patch("builtins.input", side_effect=["abc", "5"]):
            self.assertEqual(g.get_key(), 5)

    # 13. Out-of-range key input
    def test_get_key_out_of_range(self):
        with patch("builtins.input", side_effect=["0", "26", "5"]):
            self.assertEqual(g.get_key(), 5)

    # 14. Main menu quit option
    def test_main_quit(self):
        with patch("builtins.input", return_value="q"):
            with redirect_stdout(StringIO()):
                g.main()

    # 15. Invalid menu option
    def test_main_invalid_option(self):
        with patch("builtins.input", side_effect=["x", "q"]):
            with redirect_stdout(StringIO()):
                g.main()

    # 16. Main menu encryption
    def test_main_encrypt(self):
        inputs = ["e", "3", "abc", "q"]
        with patch("builtins.input", side_effect=inputs):
            output = StringIO()
            with redirect_stdout(output):
                g.main()
        self.assertIn("RESULT: def", output.getvalue())

    # 17. Main menu decryption
    def test_main_decrypt(self):
        inputs = ["d", "3", "def", "q"]
        with patch("builtins.input", side_effect=inputs):
            output = StringIO()
            with redirect_stdout(output):
                g.main()
        self.assertIn("RESULT: abc", output.getvalue())


if __name__ == "__main__":
    unittest.main()
