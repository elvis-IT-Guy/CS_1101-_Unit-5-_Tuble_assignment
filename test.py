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


