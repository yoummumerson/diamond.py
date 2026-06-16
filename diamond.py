n = int(input("Rows: "))
h = n // 2 + n % 2

for i in range(1, h + 1):
        print(" "* (h - i) + "".join(str(j) for j in range(1, 2 * i)))

for i in range(h - 1, 0, -1):
        print(" " * (h - i) + "".join(str(j) for j in range(1, 2 * i)))