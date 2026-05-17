class Matrix:
    def __init__(self, data):
        if not type(data) is list or not all(type(row) is list for row in data):
            raise ValueError("Матриця повинна бути двовимірним масивом (списком списків).")

        self.rows = len(data)
        self.cols = len(data[0]) if self.rows > 0 else 0

        for row in data:
            if len(row) != self.cols:
                raise ValueError("Рядки матриці повинні мати однакову довжину.")
            for item in row:
                if type(item) is not int:
                    raise TypeError("Усі елементи матриці мають бути цілими числами (int).")

        self.data = data

    def display(self, name):
        print(name + ":")
        for i in range(self.rows):
            row_str = ""
            for j in range(self.cols):
                row_str += str(self.data[i][j]) + "\t"
            print(row_str)
        print()

    def xor(self, other_matrix):
        if self.rows != other_matrix.rows or self.cols != other_matrix.cols:
            raise ValueError("Розміри матриць не збігаються. Операція XOR неможлива.")

        result_data = []
        for i in range(self.rows):
            row_c = []
            for j in range(self.cols):
                row_c.append(self.data[i][j] ^ other_matrix.data[i][j])
            result_data.append(row_c)
        return Matrix(result_data)

    def sum_of_max_in_rows(self):
        total_sum = 0
        for i in range(self.rows):
            max_val = self.data[i][0]
            for j in range(1, self.cols):
                if self.data[i][j] > max_val:
                    max_val = self.data[i][j]
            total_sum += max_val
        return total_sum

