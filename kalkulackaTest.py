import unittest
from kalkulacka import add, subtract, multiply, divide


class TestKalkulacka(unittest.TestCase):
    def test_add(self):
        assert add(1, 2) == 3

    def test_subtract(self):
        assert subtract(5, 2) == 3

    def test_multiply(self):
        assert multiply(10, 20) == 200

    def test_divide(self):
        assert divide(8, 2) == 4

    def test_divide_by_zero(self):
        assert divide(10, 0) == "Nelze dělit nulou!"


if __name__ == '__main__':
    unittest.main()
