print("\n-----  MULTIPLICATION TABLES  -----")
print()
print(" |", end="")
for col in range(1, 11):
    print(f"{col:4}", end="")
print()
print("---+" + "-" * 40)
for row in range(1, 11):
    print(f"{row:2} |", end="")
    for col in range(1, 11):
        print(f"{row * col:4}", end="")
    print()