import hashlib
import os
#salt pasw generator
#kysyy salasanan

def hash_password(password, salt):
    return hashlib.sha256(salt + password.encode()).hexdigest()
# Luo satunnainen suola
salt = os.urandom(16)
# Kysy salasana
password = input("Anna salasana: ")
# Hash salasana suolan kanssa
hashed = hash_password(password, salt)
print(f"Suola: {salt.hex()}")
print(f"Hash salasana: {hashed}")
# Tarkistus
check = input("Anna salasana uudelleen tarkistusta varten: ")
check_hash = hash_password(check, salt)
if check_hash == hashed:
    print("Salasana täsmää!")
else:
    print("Salasana ei täsmää.")
