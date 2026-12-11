import unittest
import extgcd as m

class T(unittest.TestCase):
    def test_bezout(self):
        g, x, y = m.extgcd(30, 12)
        self.assertEqual(g, 6)
        self.assertEqual(30 * x + 12 * y, 6)

    def test_coprime(self):
        g, x, y = m.extgcd(7, 3)
        self.assertEqual(g, 1)
        self.assertEqual(7 * x + 3 * y, 1)


    def test_modinv(self):
        self.assertEqual(m.modinv(3, 7), 5)
        self.assertEqual((3 * m.modinv(3, 7)) % 7, 1)

if __name__ == "__main__":
    unittest.main()
