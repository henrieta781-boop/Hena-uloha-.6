books = [
    {
    "name": "Pán prstenů: Společenstvo prstenu",
    "price": 500,
    "author": "J.R.R. Tolkien",
    "publication_year": 1954
}
]
books.append({
        "name": "Kod",
        "price": 28,
        "author": "Petzold",
        "publication_year": 2025
 })
books.append({
    "name": "Reality",
    "price": 17,
    "author": "Samuel Kovacik",
    "publication_year": 2025
})
print(books)

for book in books:
    if book["name"] == "Reality":
        book["price"] = 20
print(f"{book['name']},{book['price']},{book['author']},{book['publication_year']}")

books.pop(2)

for book in books:
    print(f"{book['name']},{book['price']},{book['author']},{book['publication_year']}")

print(len(books))

#https://www.w3schools.com/python/ref_func_input.asp





# 1: Přidej do proměnné 'books' 2 libovolné knihy, údaje mohou být libovolné. Vypiš list.

# 2. Změň cenu jedné libovolné knihy. Vypiš list.

# 3. Odstraň nějakou knihu. Vypiš list.

# 4. Vypiš celkový počet knih v listu.

# Bonusový úkol (dobrovolné): Přidej 1 knihu pomocí uživatelského vstupu (https://www.w3schools.com/python/ref_func_input.asp)
