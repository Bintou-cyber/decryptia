
# dcryp_ecrypt_sms.py
import numpy as np
import secrets

N = 8
M = 64
Q = 2 ** 13
SIGMA = 1.0

def sample_small_vector(length, bound=3):
    return np.array([secrets.randbelow(2 * bound + 1) - bound for _ in range(length)], dtype=int)

def sample_error_vector(length, sigma=SIGMA):
    vals = np.random.normal(loc=0.0, scale=sigma, size=length)
    return np.rint(vals).astype(int)

class LWE_Toy:
    def __init__(self, n=N, m=M, q=Q, sigma=SIGMA):
        self.n = int(n)
        self.m = int(m)
        self.q = int(q)
        self.sigma = float(sigma)

    def keygen(self):
        s = sample_small_vector(self.n, bound=2) % self.q
        A = np.array([[secrets.randbelow(self.q) for _ in range(self.m)] for _ in range(self.n)])
        e = sample_error_vector(self.m, sigma=self.sigma)
        b = (A.T.dot(s) + e) % self.q
        return (A % self.q, b.astype(int) % self.q), s.astype(int) % self.q

    def encrypt_bit(self, pk, bit):
        A, b = pk
        x = np.array([secrets.randbelow(2) for _ in range(self.m)], dtype=int)
        u = (A.dot(x)) % self.q
        v = (int(np.dot(b, x)) + (self.q // 2 if bit else 0)) % self.q
        return (u.astype(int) % self.q, int(v) % self.q), x

    def decrypt_bit(self, sk, ct):
        u, v = ct
        prod = int(np.dot(sk, u))
        res = (int(v) - prod) % self.q
        adjusted = res - self.q if res > self.q // 2 else res
        return 0 if abs(adjusted) <= self.q // 4 else 1

def encrypt_message(lwe, pk, message):
    ciphertexts = []
    for bit in message:
        ct, _ = lwe.encrypt_bit(pk, bit)
        ciphertexts.append(ct)
    return ciphertexts

def decrypt_message(lwe, sk, ciphertexts):
    message_rec = []
    for ct in ciphertexts:
        message_rec.append(lwe.decrypt_bit(sk, ct))
    return message_rec

if __name__ == "__main__":
    print("=== Decryptia : LWE toy message encryption ===\n")

    lwe = LWE_Toy()
    pk, sk = lwe.keygen()
    print("Secret key s:", sk)

    message = [1, 0, 1, 1, 0]  # le message à chiffrer
    print("\nOriginal message:", message)

    ciphertexts = encrypt_message(lwe, pk, message)
    print("Message chiffré (u,v) exemples:", ciphertexts[:2])  # juste 2 pour l'affichage

    decrypted = decrypt_message(lwe, sk, ciphertexts)
    print("Message déchiffré:", decrypted)

    print("\nVérification:", "Succès" if message == decrypted else "Erreur")
