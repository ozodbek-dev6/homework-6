def count_words(text):
    sozlar = text.split()
    return len(sozlar)


print(count_words("Salom dunyo"))
print(count_words("Bugun juda yaxshi kun."))