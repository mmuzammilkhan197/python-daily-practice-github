# import day17_calculator

# print(day17_calculator.add(100, 5))
# print(day17_calculator.multiply(200, 5))
# print(day17_calculator.subtract(300, 5))
# print(day17_calculator.divide(400, 5))

n = 7

for i in range(1, n + 1):
    print(" ", end="")

    for j in range(n - i):
        print(" ", end="")

    for j in range(2 * i - 1):
        print("8", end="")

    for j in range(2 * (n - i) + 1):
        print(" ", end="")

    for j in range(2 * i - 1):
        print("8", end="")

    print()