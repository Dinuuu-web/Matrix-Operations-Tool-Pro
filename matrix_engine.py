import numpy as np


class MatrixEngine:

    @staticmethod
    def add(matrix_a, matrix_b):
        return matrix_a + matrix_b

    @staticmethod
    def subtract(matrix_a, matrix_b):
        return matrix_a - matrix_b

    @staticmethod
    def multiply(matrix_a, matrix_b):
        return np.dot(matrix_a, matrix_b)

    @staticmethod
    def transpose(matrix):
        return matrix.T

    @staticmethod
    def determinant(matrix):
        return round(np.linalg.det(matrix), 2)

    @staticmethod
    def validate_same_dimension(matrix_a, matrix_b):
        return matrix_a.shape == matrix_b.shape

    @staticmethod
    def validate_multiplication(matrix_a, matrix_b):
        return matrix_a.shape[1] == matrix_b.shape[0]

    @staticmethod
    def validate_square(matrix):
        return matrix.shape[0] == matrix.shape[1]