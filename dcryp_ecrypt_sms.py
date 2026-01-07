
# dcryp_ecrypt_sms.py
# Étape 6 : chiffrer et déchiffrer un message court


def encrypt_message(lwe, pk, message):
    """Chiffre une liste de bits (message)"""
    ciphertexts = []
    for bit in message:
        ct, _ = lwe.encrypt_bit(pk, bit)
        ciphertexts.append(ct)
    return ciphertexts

def decrypt_message(lwe, sk, ciphertexts):
    """Déchiffre une liste de ciphertexts"""
    message_rec = []
    for ct in ciphertexts:
         message_rec.append(lwe.decrypt_bit(sk, ct))
    return message_rec
if __name__ == "__main__":
    message = [1, 0, 1, 1, 0]  # on a un message à chiffrer ici
    ciphertexts = encrypt_message(lwe, pk, message)
    print("Message chiffré :", ciphertexts)

    message_rec = decrypt_message(lwe, sk, ciphertexts)
    print("Message déchiffré :", message_rec)

    
    if message == message_rec:
        print("Succès : le message a été correctement déchiffré !")
    else:
        print("Erreur : le message déchiffré ne correspond pas à l'original.")
