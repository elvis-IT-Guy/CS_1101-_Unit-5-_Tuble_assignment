borrower = ("John Doe", "B1023", "2025-10-15")

try:
    borrower[0] = "Jane Doe"
except TypeError as error:
    print("Error:", error)

print("Number of fields:", len(borrower))
for item in borrower:
    print(item)
