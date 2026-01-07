
# decrypt_experiments.py
# Decryptia — Étape 5 : Expérimentations LWE — Influence du bruit (sigma)
# Ce script permet d'observer comment le bruit (sigma) influe sur le taux
# d'erreur du schéma LWE pédagogique implémenté dans decrypt_lwe.py.

import numpy as np
import matplotlib.pyplot as plt
from decrypt_lwe import LWE_Toy

def test_lwe_params(n=8, m=64, q=2**13, sigma=1.0, trials=50):
    
    lwe = LWE_Toy(n=n, m=m, q=q, sigma=sigma)
    pk, sk = lwe.keygen()
    errors = 0

    for _ in range(trials):
        bit = np.random.randint(0, 2)
        ct, _ = lwe.encrypt_bit(pk, bit)
        rec = lwe.decrypt_bit(sk, ct)
        if rec != bit:
            errors += 1

    return errors / trials

if __name__ == "__main__":
    print(" Decryptia : Étape 5 — Expérimentations LWE \n")
    print("Test de l'influence du bruit (sigma) sur la précision du déchiffrement...\n")

    sigmas = [0.1, 0.5, 1.0, 2.0, 3.0, 4.0]
    error_rates = []

    for sigma in sigmas:
        taux = test_lwe_params(sigma=sigma, trials=50)
        print(f"σ = {sigma:<3} → Taux d'erreur : {taux * 100:.1f}%")
        error_rates.append(taux)

    plt.figure(figsize=(8, 5))
    plt.plot(sigmas, [t * 100 for t in error_rates], marker="o", color="blue")
    plt.title("Impact du bruit (σ) sur le taux d'erreur de déchiffrement (LWE)")
    plt.xlabel("σ (niveau de bruit)")
    plt.ylabel("Taux d'erreur (%)")
    plt.grid(True)
    plt.tight_layout()
    plt.show()
