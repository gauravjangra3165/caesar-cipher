
import unittest
import g



class TestCaesarCipher(unittest.TestCase):

    # Basic encryption
    def test_encrypt_lowercase(self):
        self.assertEqual(g.Encrypt("abc", 3), "def")

    # Basic decryption
    def test_decrypt_lowercase(self):
        self.assertEqual(g.Decrypt("def", 3), "abc")

    # Uppercase letters
    def test_uppercase(self):
        self.assertEqual(g.Encrypt("HELLO", 3), "KHOOR")

    # Mixed uppercase and lowercase
    def test_mixed_case(self):
        self.assertEqual(g.Encrypt("Hello World", 3), "Khoor Zruog")

    # Spaces and special characters
    def test_special_characters(self):
        self.assertEqual(
            g.Encrypt("Hello, World! 123", 3),
            "Khoor, Zruog! 123"
        )

    # Key greater than 26
    def test_large_key(self):
        self.assertEqual(g.Encrypt("abc", 29), "def")

    # Key of 26 should return the original text
    def test_key_26(self):
        self.assertEqual(g.Encrypt("hello", 26), "hello")

    # Negative key
    def test_negative_key(self):
        self.assertEqual(g.Encrypt("def", -3), "abc")

    # Empty string
    def test_empty_string(self):
        self.assertEqual(g.Encrypt("", 3), "")
        self.assertEqual(g.Decrypt("", 3), "")

    # Encryption followed by decryption
    def test_encrypt_decrypt_roundtrip(self):
        original = "Hello World 123!"
        encrypted = g.Encrypt(original, 7)
        decrypted = g.Decrypt(encrypted, 7)

        self.assertEqual(decrypted, original)


if __name__ == "__main__":
    unittest.main()
