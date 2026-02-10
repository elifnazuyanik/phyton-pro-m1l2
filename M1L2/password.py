import random

chars ="+-/*!&$#?=@abcdefghijklnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890"
password_length = int(input("Parolanizin uzunlugunu giriniz"))

my_pass = ""


for i in range(password_length):
    my_pass += random.choice(chars)
print(my_pass)

