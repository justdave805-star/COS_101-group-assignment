import tkinter as tk
from tkinter import ttk
from tkinter import messagebox

# My dictionaries
# French dictionary
french = {'water': 'eau', 'love': 'amour', 'book': 'livre', 'food': 'nourriture', 'hello': 'bonjour', 'mother': 'mère', 'father': 'père', 'school': 'école', 'friend': 'ami', 'money': 'argent', 'house': 'maison', 'sun': 'soleil', 'moon': 'lune', 'dog': 'chien', 'cat': 'chat', 'king': 'roi', 'life': 'vie', 'time': 'temps', 'family': 'famille', 'child': 'enfant'}

# Spanish dictionary
spanish = {'water': 'agua', 'love': 'amor', 'book': 'libro', 'food': 'comida', 'hello': 'hola', 'mother': 'madre', 'father': 'padre', 'school': 'escuela', 'friend': 'amigo', 'money': 'dinero', 'house': 'casa', 'sun': 'sol', 'moon': 'luna', 'dog': 'perro', 'cat': 'gato', 'king': 'rey', 'life': 'vida', 'time': 'tiempo', 'family': 'familia', 'child': 'niño'}

# Hausa dictionary
hausa = {'water': 'ruwa', 'love': 'so', 'book': 'littafi', 'food': 'abinci', 'hello': 'sannu', 'mother': 'uwa', 'father': 'uba', 'school': 'makaranta', 'friend': 'aboki', 'money': 'kudi', 'house': 'gida', 'sun': 'rana', 'moon': 'wata', 'dog': 'kare', 'cat': 'kura', 'king': 'sarki', 'life': 'rayuwa', 'time': 'lokaci', 'family': 'iyali', 'child': 'yaro'}

# Yoruba dictionary
yoruba = {'water': 'omi', 'love': 'ife', 'book': 'iwe', 'food': 'ounje', 'hello': 'enle', 'mother': 'iya', 'father': 'baba', 'school': 'ile-iwe', 'friend': 'ore', 'money': 'owo', 'house': 'ile', 'sun': 'oorun', 'moon': 'osupa', 'dog': 'aja', 'cat': 'ologbo', 'king': 'oba', 'life': 'aye', 'time': 'akoko', 'family': 'ebi', 'child': 'omo'}

# Igbo dictionary
igbo = {'water': 'mmiri', 'love': 'ihunanya', 'book': 'akwukwo', 'food': 'nri', 'hello': 'ndewo', 'mother': 'nne', 'father': 'nna', 'school': 'ulo akwukwo', 'friend': 'enyi', 'money': 'ego', 'house': 'ulo', 'sun': 'anyanwu', 'moon': 'onwa', 'dog': 'nkita', 'cat': 'nwamba', 'king': 'eze', 'life': 'ndu', 'time': 'oge', 'family': 'ezinulo', 'child': 'nwata'}

# Put all 5 languages in one dictionary
dictionaries = {"French": french, "Spanish": spanish, "Hausa": hausa, "Yoruba": yoruba, "Igbo": igbo}

# Create window
window = tk.Tk()
window.title("Dictionary Translator")
window.geometry("450x400")

# Label for language
label1 = tk.Label(window, text="Select Language:")
label1.pack(pady=5)

# Dropdown to select language
language = tk.StringVar()
combo = ttk.Combobox(window, textvariable=language, values=["French", "Spanish", "Hausa", "Yoruba", "Igbo"], state="readonly")
combo.pack(pady=5)
combo.set("French")

# Label for word
label2 = tk.Label(window, text="Enter English word:")
label2.pack(pady=5)

# Box to type word
entry = tk.Entry(window, width=30)
entry.pack(pady=5)

# Where result will show
result = tk.Label(window, text="", font=("Arial", 12, "bold"))
result.pack(pady=10)

# Show available words
label3 = tk.Label(window, text="Available words: water, love, book, food, hello, mother, father, school, friend, money, house, sun, moon, dog, cat, king, life, time, family, child", wraplength=400)
label3.pack(pady=5)

# Function for translate button
def translate_word():
    lang = language.get()
    word = entry.get().lower().strip()
    my_dict = dictionaries[lang]

    if word in my_dict:
        result.config(text=word + " in " + lang + " is: " + my_dict[word])
    else:
        messagebox.showinfo("Not found", "Word not found, try another word")

# Translate button
button = tk.Button(window, text="Translate", command=translate_word)
button.pack(pady=10)

window.mainloop()