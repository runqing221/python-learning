count = int(input("How many Fibonacci numbers? "))
sequence = []
first = 0
second = 1

for _ in range(count):
    sequence.append(first)
    next_number = first + second
    first = second
    second = next_number

print("Fibonacci sequence:")
print(sequence)
