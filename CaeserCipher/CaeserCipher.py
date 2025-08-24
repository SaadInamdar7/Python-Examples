alphabet = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z', 'a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']

direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
text = input("Type your message:\n").lower()
shift = int(input("Type the shift number:\n"))
# if shift number increases from more than the list alphabet can handle
shift = shift % 26

def encrypt(plain_text, shift_amount):
    cipher_text = ""
    for letter in plain_text:
        position = alphabet.index(letter)
        new_positition = position + shift_amount
        new_letter = alphabet[new_positition]
        cipher_text += new_letter
    print(f"The encoded text is {cipher_text}")

# encrypt(plain_text = text, shift_amount = shift)

def decrypt(plain_text, shift_amount):
    decipher_text = ""
    for i in plain_text:
        position = alphabet.index(i)
        decipher_postition = position - shift_amount
        new_letter = alphabet[decipher_postition]
        decipher_text += new_letter
    print(f"The decoded text is {decipher_text}")

# decrypt(plain_text = text, shift_amount = shift)

if direction == "encode":
    encrypt(plain_text = text, shift_amount = shift)
elif direction == "decode":
    decrypt(plain_text = text, shift_amount = shift)


# Another method of doing the above but in an optimised code and using a single function

def cipher(plain_text, shift_amount, direction_way):
    if direction_way == "encode":
        cipher_text = ""
        for letter in plain_text:
            position = alphabet.index(letter)
            new_positition = position + shift_amount
            new_letter = alphabet[new_positition]
            cipher_text += new_letter
        print(f"The encoded text is {cipher_text}")
    elif direction_way == "decode":
        decipher_text = ""
        for i in plain_text:
            position = alphabet.index(i)
            decipher_postition = position - shift_amount
            new_letter = alphabet[decipher_postition]
            decipher_text += new_letter
        print(f"The decoded text is {decipher_text}")

cipher(plain_text = text, shift_amount = shift, direction_way = direction)
      
#  Final and optimised code
def cipher2(plain_text, shift_amount, direction_way):
    end_text = ""
    if direction == "decode":
        shift_amount *= -1
    for char in plain_text:
        if char in alphabet:
            position = alphabet.index(char)
            new_position = shift_amount + position
            end_text += alphabet[new_position]
        else:
            end_text += char
    print(f"Your {direction} text is {end_text}")

import art
print(art.logo)
# cipher2(plain_text = text, shift_amount = shift, direction_way = direction)


go_again = True
while go_again:
    direction = input("Type 'encode' to encrypt, type 'decode' to decrypt:\n")
    text = input("Type your message:\n").lower()
    shift = int(input("Type the shift number:\n"))
    # if shift number increases from more than the list alphabet can handle
    shift = shift % 26
    cipher2(plain_text = text, shift_amount = shift, direction_way = direction)
    result = input("Type 'yes' if you want to go again, Otherwise type 'no'\n")
    if result == "no":
        go_again = False
        print("GoodBye")



# def cipher2(plain_text, shift_amount, direction_way):
#     go_again = "no" 
#     while not go_again :
#         end_text = ""
#         if direction == "decode":
#             shift_amount *= -1
#         for char in plain_text:
#             if char in alphabet:
#                 position = alphabet.index(char)
#                 new_position = shift_amount + position
#                 end_text += alphabet[new_position]
#             else:
#                 end_text += char
#         print(f"Your {direction} text is {end_text}"(input("Type 'yes' if you want to go again, Otherwise type 'no'")))
#         # go_again = input("Type 'yes' if you want to go again, Otherwise type 'no'")

# cipher2(plain_text = text, shift_amount = shift, direction_way = direction)
            