a = int(input("Enter a number for the longest 1 using binary representation: "))

# Convert to binary (without the '0b' prefix)
binary = bin(a)[2:]
print(f"Binary representation: {binary}")

# Find the longest sequence of 1s
max_length = 0
current_length = 0

for bit in binary:
    if bit == '1':
        current_length += 1
        max_length = max(max_length, current_length)
    else:
        current_length = 0

print(f"Longest sequence of 1s: {max_length}")

