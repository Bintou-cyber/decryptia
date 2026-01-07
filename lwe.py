#interface CLI pour LWE toy

import lwe  

A = ...  
b = ...  
s = ...  


bit = int(input("Entrez un bit (0 ou 1) : "))
ct, _ = lwe.encrypt_bit((A, b), bit)
rec = lwe.decrypt_bit(s, ct)
print("Déchiffrement :", rec)
