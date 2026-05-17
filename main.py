from clas import *

# Створення об'єктів матриць
matrix_a = Matrix([
    [12, 5, 9],
    [2, 14, 4],
    [8, 3, 11]
])

matrix_b = Matrix([
    [9, 2, 1],
    [4, 7, 2],
    [1, 5, 10]
])

matrix_a.display("Матриця A")
matrix_b.display("Матриця B")

# Виконання дії C = A XOR B
matrix_c = matrix_a.xor(matrix_b)
matrix_c.display("Матриця C (результат A XOR B)")

# Обчислення суми найбільших елементів рядків матриці C
print("Процес знаходження суми найбільших елементів кожного рядка:")
total = matrix_c.sum_of_max_in_rows()
print("\nЗагальна сума: " + str(total))