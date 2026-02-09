import hashlib
import os

password = input("Inserisci password: ")

salt = os.urandom(16)  # 16 byte casuali
hash_password = hashlib.sha256(salt + password.encode()).hexdigest()

print("Salt:", salt)
print("Hash:", hash_password)

with open("credenziali.txt", "a") as f:
    f.write(f"{salt.hex()}:{hash_password}\n")

print("Credenziali salvate in modo sicuro")

import hashlib

password_inserita = input("inserisci password: ")

with open("credenziali.txt", "r") as f:
    riga = f.readline().strip()


salt_hex, hash_salvato = riga.split(":")

salt = bytes.fromhex(salt_hex)

hash_input = hashlib.sha256(salt + password_inserita.encode()).hexdigest


if hash_input == hash_salvato:
    print("Accesso consentito")

else:
    print("Accesso negato")
