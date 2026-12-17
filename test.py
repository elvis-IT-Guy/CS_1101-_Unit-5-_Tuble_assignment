books = ["The Alchemist", "1984", "Moby Dick", "Pride and Prejudice"]
print("Starting list:", books)

books.append("Things Fall Apart")
books.append("Half of a Yellow Sun")
print("After adding two books:", books)

if "Moby Dick" in books:
    books.remove("Moby Dick")  # this copy is damaged
print("After removing the damaged book:", books)

books.sort()
print("Final list (A to Z):", books)


borrower = ("John Doe", "B1023", "2025-10-15")

try:
    borrower[0] = "Jane Doe"
except TypeError as error:
    print("Error:", error)

print("Number of fields:", len(borrower))
for item in borrower:
    print(item)







book_info = ("The Alchemist", "Paulo Coelho", 1988)  # packing

(title, author, year) = book_info  # unpacking
print("Title:", title)
print("Author:", author)
print("Year:", year)
