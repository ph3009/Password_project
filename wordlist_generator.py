base_words = []

base_words.append(input("Enter your first name: "))
base_words.append(input("Enter your pet's name: "))
base_words.append(input("Enter your favorite color: "))

years = ["", "123", "2023", "2024", "2025"]
symbols = ["", "!", "@", "#"]

wordlist = []

for word in base_words:
    for year in years:
        for symbol in symbols:
            wordlist.append(f"{word}{year}{symbol}")

with open("custom_wordlist.txt", "w") as f:
    for word in wordlist:
        f.write(word + "\n")

print("Wordlist saved as custom_wordlist.txt")
