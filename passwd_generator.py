import random
import string

signs = string.ascii_letters + string.digits + string.punctuation
list_signs = []
length = int(input("Type in length of passwd u want to generate: "))

for sign in range(length):
    drawn_sign = random.choice(signs)
    list_signs.append(drawn_sign)

final_sign = ''.join(list_signs)
print(final_sign)