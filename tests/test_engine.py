import unittest
import numpy as np
from matrix_engine import MatrixEngine


class TestMatrixEngine(unittest.TestCase):

    def setUp(self):
        self.A = np.array([[1, 2], [3, 4]])
        self.B = np.array([[5, 6], [7, 8]])

    def test_add(self):
        expected = np.array([[6, 8], [10, 12]])
        self.assertTrue(
            np.array_equal(MatrixEngine.add(self.A, self.B), expected)
        )

    def test_subtract(self):
        expected = np.array([[-4, -4], [-4, -4]])
        self.assertTrue(
            np.array_equal(MatrixEngine.subtract(self.A, self.B), expected)
        )

    def test_multiply(self):
        expected = np.array([[19, 22], [43, 50]])
        self.assertTrue(
            np.array_equal(MatrixEngine.multiply(self.A, self.B), expected)
        )


if __name__ == "__main__":
    unittest.main()