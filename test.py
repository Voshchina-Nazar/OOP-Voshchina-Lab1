import unittest
from clas import *

import unittest

class TestMatrix(unittest.TestCase):

    def test_init_valid_data(self):
        m = Matrix([[1, 2], [3, 4]])
        self.assertEqual(m.rows, 2)
        self.assertEqual(m.cols, 2)
        self.assertEqual(m.data, [[1, 2], [3, 4]])

    def test_init_not_a_list(self):
        with self.assertRaises(ValueError):
            Matrix("це рядок")

    def test_init_row_not_a_list(self):
        with self.assertRaises(ValueError):
            Matrix([1, 2, 3])

    def test_init_different_row_lengths(self):
        with self.assertRaises(ValueError):
            Matrix([[1, 2], [3, 4, 5]])

    def test_init_invalid_element_type(self):
        with self.assertRaises(TypeError):
            Matrix([[1, 2], [3, "4"]])

    def test_xor_valid_operation(self):
        m1 = Matrix([[12, 5], [2, 14]])
        m2 = Matrix([[9, 2], [4, 7]])
        m3 = m1.xor(m2)
        self.assertEqual(m3.data, [[5, 7], [6, 9]])

    def test_xor_different_sizes(self):
        m1 = Matrix([[1, 2]])
        m2 = Matrix([[1, 2], [3, 4]])
        with self.assertRaises(ValueError):
            m1.xor(m2)

    def test_sum_of_max_in_rows_positive_numbers(self):
        m = Matrix([
            [5, 7, 8],
            [6, 9, 6],
            [9, 6, 1]
        ])
        self.assertEqual(m.sum_of_max_in_rows(), 26)

    def test_sum_of_max_in_rows_negative_numbers(self):
        m = Matrix([
            [-5, -1, -10],
            [-3, -8, -2]
        ])
        self.assertEqual(m.sum_of_max_in_rows(), -3)


if __name__ == '__main__':
    unittest.main()