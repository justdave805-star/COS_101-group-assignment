
# FRENCH DICTIONARY
french = {
    'water': 'eau',
    'love': 'amour',
    'book': 'livre',
    'food': 'nourriture',
    'hello': 'bonjour',
    'mother': 'mère',
    'father': 'père',
    'school': 'école',
    'friend': 'ami',
    'money': 'argent',
    'house': 'maison',
    'sun': 'soleil',
    'moon': 'lune',
    'dog': 'chien',
    'cat': 'chat',
    'king': 'roi',
    'life': 'vie',
    'time': 'temps',
    'family': 'famille',
    'child': 'enfant'
}

# SPANISH DICTIONARY
spanish = {
    'water': 'agua',
    'love': 'amor',
    'book': 'libro',
    'food': 'comida',
    'hello': 'hola',
    'mother': 'madre',
    'father': 'padre',
    'school': 'escuela',
    'friend': 'amigo',
    'money': 'dinero',
    'house': 'casa',
    'sun': 'sol',
    'moon': 'luna',
    'dog': 'perro',
    'cat': 'gato',
    'king': 'rey',
    'life': 'vida',
    'time': 'tiempo',
    'family': 'familia',
    'child': 'niño'
}

# HAUSA DICTIONARY
hausa = {
    'water': 'ruwa',
    'love': 'soyayya',
    'book': 'littafi',
    'food': 'abinci',
    'hello': 'sannu',
    'mother': 'uwa',
    'father': 'uba',
    'school': 'makaranta',
    'friend': 'aboki',
    'money': 'kudi',
    'house': 'gida',
    'sun': 'rana',
    'moon': 'wata',
    'dog': 'kare',
    'cat': 'mage',
    'king': 'sarki',
    'life': 'rayuwa',
    'time': 'lokaci',
    'family': 'iyali',
    'child': 'yaro'
}

# YORUBA DICTIONARY
yoruba = {
    'water': 'omi',
    'love': 'ife',
    'book': 'iwe',
    'food': 'ounje',
    'hello': 'e kaaro',
    'mother': 'iya',
    'father': 'baba',
    'school': 'ile-iwe',
    'friend': 'ore',
    'money': 'owo',
    'house': 'ile',
    'sun': 'oorun',
    'moon': 'osupa',
    'dog': 'aja',
    'cat': 'ologbo',
    'king': 'oba',
    'life': 'aye',
    'time': 'akoko',
    'family': 'ebi',
    'child': 'omo'
}

# IGBO DICTIONARY
igbo = {
    'water': 'mmiri',
    'love': 'ihunanya',
    'book': 'akwukwo',
    'food': 'nri',
    'hello': 'ndewo',
    'mother': 'nne',
    'father': 'nna',
    'school': 'ulo akwukwo',
    'friend': 'enyi',
    'money': 'ego',
    'house': 'ulo',
    'sun': 'anyanwu',
    'moon': 'onwa',
    'dog': 'nkita',
    'cat': 'nwamba',
    'king': 'eze',
    'life': 'ndu',
    'time': 'oge',
    'family': 'ezinulo',
    'child': 'nwa'
}

# LANGUAGE MENU
print("===== ENGLISH TRANSLATOR =====")
print("1 - French")
print("2 - Spanish")
print("3 - Hausa")
print("4 - Yoruba")
print("5 - Igbo")

choice = input("Select a language: ")

# SELECT LANGUAGE
if choice == '1':
    selected_language = french
    language_name = "French"

elif choice == '2':
    selected_language = spanish
    language_name = "Spanish"

elif choice == '3':
    selected_language = hausa
    language_name = "Hausa"

elif choice == '4':
    selected_language = yoruba
    language_name = "Yoruba"

elif choice == '5':
    selected_language = igbo
    language_name = "Igbo"

else:
    print("Invalid choice")
    input("Press Enter to close...")
    exit()

# DISPLAY AVAILABLE ENGLISH WORDS
print("\n===== AVAILABLE WORDS =====")

for word in selected_language:
    print(word)

# ASK USER FOR A WORD
word = input("\nEnter the English word you want to translate: ").lower().strip()

# DISPLAY TRANSLATION
if word in selected_language:
    print("\nEnglish word:", word)
    print(language_name, "translation:", selected_language[word])

else:
    print("Word not found in dictionary.")

# PREVENT PROGRAM FROM CLOSING
input("\nPress Enter to close the program...")
