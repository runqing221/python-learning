size = int(input("Enter the table size: "))

if size < 1:
    print("The size must be at least 1.")
else:
    for row in range(1, size + 1):
        line = []
        for column in range(1, size + 1):
            product = row * column
            line.append(f"{product:4}")
        print("".join(line))
