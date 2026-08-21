import unittest


def square(value):
    return value * value


class BasicsTests(unittest.TestCase):
    def test_square(self):
        self.assertEqual(square(5), 25)

    def test_negative_square(self):
        self.assertEqual(square(-3), 9)


if __name__ == "__main__":
    unittest.main()
