# Program to print multiplication tables from 1 to 10

for i in range(1, 11):
    print("\nMultiplication table of", i)

    for j in range(1, 11):
        print(i, "x", j, "=", i * j)