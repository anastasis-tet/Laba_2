def count_vowels(text):
    vowels = "аеёиоуыэюяaeiou"  # Строка гласных (русские и английские)
    return sum(1 for letter in text.lower() if letter in vowels)

if __name__ == "__main__":
    
    text = input("Введите текст: ")
    result = count_vowels(text)
    print(f"Количество гласных букв: {result}")
