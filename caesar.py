

import os 
os.system("color 6F")
os.system("cls")

print('''        
 ,adPPYba, ,adPPYYba,  ,adPPYba, ,adPPYba, ,adPPYYba, 8b,dPPYba,  
a8"     "" ""     'Y8 a8P_____88 I8[    "" ""     'Y8 88P'   "Y8  
8f        ,adPPPPP88 8PP"""""""  '"Yfba,  ,adFFFFFF88 88          
"8a,   ,aa 88,    ,88 "8b,   ,aa aa    ]8I 88,    ,88 88          
 '"Ybbd8"' '"8bbdP"Y8  '"Ybbd8"' '"YbbdP"' '"8bbdP"Y8 88   
            88             88                                 
           ""             88                                 
                          ff                                 
 ,adPPYba, 88 8b,dffYba,  88,dPPYba,   ,adPPYba, 8b,dPPYba,  
a8"     "" 88 88P'    "8a 88P'    "8a a8P_____88 88P'   "f8  
8b         88 88       d8 88       88 8PP""""""" ff          
"8a,   ,aa 88 88b,   ,a8" ff       88 "8b,   ,aa 88          
 '"Ybbd8"' 88 88'YbbdP"'  88       88  '"Ybbd8"' 88          
              88                                             
              88   ''')



alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']


def caesar(original_text,shift_amount,encode_or_decode):
       
    cipher_text = ""

    if encode_or_decode == "decode":
    
        shift_amount  *= -1

    for letter in original_text:

        if letter not in alphabet:
                         
                              cipher_text += letter

        else:
                   
            shifted_position= alphabet.index(letter) + shift_amount

            shifted_position %= len(alphabet) 

            cipher_text += alphabet[shifted_position]


    print(f" your {encode_or_decode}d  message was :  {cipher_text} !")


                      
restart="yes"


while restart == "yes" :


    enigma = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n").lower()

    text = input("Type your message:\n").lower()

    shift = int(input("Type the shift number:\n"))

    caesar(original_text=text, shift_amount=shift, encode_or_decode=enigma)

    restart = input(" want again ? type yes or no ").lower()


if  restart != "yes" :

    input ("thank for play")










