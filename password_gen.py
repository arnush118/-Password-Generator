import random

print("Let's create a new password")

small = 'abcdefghijklmnopqrstuvwxyz'
capital = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'
numbers = '0123456789'
special = '/.$#!*&@'


all_chars = small + capital + numbers + special


password = [
    random.choice(capital),
    random.choice(small),
    random.choice(numbers),
    random.choice(special)
]

for _ in range(4):
    password.append(random.choice(all_chars))
    
random.shuffle(password)
password = ''.join(password)

print("Your password is:")
print(password)