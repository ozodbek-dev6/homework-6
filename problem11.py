def add_book(library, title, author, year):
    for book in library:
        if book["title"] == title:
            return

    book = {
        "title": title,
        "author": author,
        "year": year,
        "available": True
    }

    library.append(book)


def remove_book(library, title):
    for book in library:
        if book["title"] == title:
            library.remove(book)
            return True

    return False


def search_book(library, keyword):
    natija = []

    for book in library:
        if keyword.lower() in book["title"].lower() or keyword.lower() in book["author"].lower():
            natija.append(book)

    return natija


library = []

n = int(input("Kitoblar soni: "))

for i in range(n):
    title = input("Kitob nomi: ")
    author = input("Muallif: ")
    year = int(input("Yili: "))

    add_book(library, title, author, year)


print("Kutubxonadagi kitoblar:", library)

keyword = input("Qidiriladigan so'z: ")
print("Qidiruv natijasi:", search_book(library, keyword))

title = input("O'chiriladigan kitob nomi: ")
print("Natija:", remove_book(library, title))

print("Yakuniy kutubxona:", library)