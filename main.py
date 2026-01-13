"""
První projekt Engeto - Textový analyzátor
author: Kvetoslav Leidorf
email: k.leidorf@gmail.com
discord: kvetos_95684
"""

TEXTS = [
    '''Situated about 10 miles west of Kemmerer,
    Fossil Butte is a ruggedly impressive
    topographic feature that rises sharply
    some 1000 feet above Twin Creek Valley
    to an elevation of more than 7500 feet
    above sea level. The butte is located just
    north of US 30 and the Union Pacific Railroad,
    which traverse the valley.''',
    '''At the base of Fossil Butte are the bright
    red, purple, yellow and gray beds of the Wasatch
    Formation. Eroded portions of these horizontal
    beds slope gradually upward from the valley floor
    and steepen abruptly. Overlying them and extending
    to the top of the butte are the much steeper
    buff-to-white beds of the Green River Formation,
    which are about 300 feet thick.''',
    '''The monument contains 8198 acres and protects
    a portion of the largest deposit of freshwater fish
    fossis in the world. The richest fossil fish deposits
    are found in multiple limestone layers, which lie some
    100 feet below the top of the butte. The fossils
    represent several varieties of perch, as well as
    other freshwater genera and herring similar to those
    in modern oceans. Other fish such as paddlefish,
    garpike and stingray are also present.'''
]

# 1. Registrovaní uživatelé
users = {
    "bob": "123",
    "ann": "pass123",
    "mike": "password123",
    "liz": "pass123"
}

# 2. Vyžádání vstupu
username = input("username:")
password = input("password:")
separator = "-" * 40

# 3. Kontrola uživatele
if users.get(username) == password:
    print(separator)
    print(f"Welcome to the app, {username}")
    print(f"We have {len(TEXTS)} texts to be analyzed.")
    print(separator)
else:
    print("unregistered user, terminating the program..")
    quit()

# 4. Výběr textu
selection = input(f"Enter a number btw. 1 and {len(TEXTS)} to select: ")

if not selection.isdigit():
    print("Invalid input, terminating the program..")
    quit()

selection = int(selection)
if not (1 <= selection <= len(TEXTS)):
    print("Number out of range, terminating the program..")
    quit()

# 5. Analýza textu
chosen_text = TEXTS[selection - 1]
words = chosen_text.split()

clean_words = []
titlecase = 0
uppercase = 0
lowercase = 0
numeric = []

for word in words:
    clean_word = word.strip(",.:;()\"")
    clean_words.append(clean_word)
    
    if clean_word.istitle():
        titlecase += 1
    elif clean_word.isupper() and clean_word.isalpha():
        uppercase += 1
    elif clean_word.islower():
        lowercase += 1
    elif clean_word.isdigit():
        numeric.append(int(clean_word))

# 6. Výpis výsledků
print(separator)
print(f"There are {len(clean_words)} words in the selected text.")
print(f"There are {titlecase} titlecase words.")
print(f"There are {uppercase} uppercase words.")
print(f"There are {lowercase} lowercase words.")
print(f"There are {len(numeric)} numeric strings.")
print(f"The sum of all the numbers {sum(numeric)}")
print(separator)

# 7. Graf četnosti délek
# Zjistíme četnost délek slov
lengths = {}
for word in clean_words:
    length = len(word)
    lengths[length] = lengths.get(length, 0) + 1

# Výpis tabulky/grafu
print(f"{'LEN':>3}|{'OCCURRENCES':^15}|{'NR.':<3}")
print(separator)

for length in sorted(lengths.keys()):
    count = lengths[length]
    stars = "*" * count
    print(f"{length:>3}|{stars:<15}|{count:<3}")
