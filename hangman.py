

import os
os.system("color 0B")
os.system("cls")
bosluk = "\t\t"  # Tam ekran için 5 veya 6 tane \t idealdir

word_list = [ "tilki", "flamingo", "penguen" , "kertenkele", "istiridye" ]



import random




lives = 6

stages = [r'''
  +---+
  |   |
  O   |
 /|\  |
 / \  |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
 /    |
      |
=========
''', r'''
  +---+
  |   |
  O   |
 /|\  |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
 /|   |
      |
      |
=========''', '''
  +---+
  |   |
  O   |
  |   |
      |
      |
=========
''', '''
  +---+
  |   |
  O   |
      |
      |
      |
=========
''', '''
  +---+
  |   |
      |
      |
      |
      |
=========
''']



from os import write
import random
chosen_word = random.choice(word_list)

#print(chosen_word)




# for letter in chosen_word:
#     if letter == guess:
#         print("right")
#     else:
#         print("wrong")



placeholder = ""
world_length = len(chosen_word)
for position in range(world_length):
    placeholder += "_"
print(bosluk + " ".join(placeholder))

correct_letters = []
#correct letters kodun dışında olmalı

display = ""




print(bosluk + stages[lives].replace("\n", "\n" + bosluk))

while display != chosen_word:

    guess = input(bosluk + "guess a letter: ").lower() 
    os.system("cls")


    if guess not in chosen_word:
        lives -= 1
    



    display=""
    for letter in chosen_word:
        if letter == guess:
            display += letter
            correct_letters.append(letter)
        elif letter in correct_letters:
            display += letter
        else:
            display += "_"
    print(bosluk + " ".join(display))
    print(bosluk + stages[lives].replace("\n", "\n" + bosluk))

    if display == chosen_word:
        print(bosluk + " you win")

    elif lives == 0:
        print(bosluk + " you lose")
        break



input("")

    






