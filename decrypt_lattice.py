

import numpy as np

#permet d'eviter les divisions par 0
EPS = 1e-12


def gram_schmidt(B):
    
    B = B.astype(float)
    m = B.shape[0]
    U = np.zeros_like(B)
    mu = np.zeros((m, m))
    norm2 = np.zeros(m)

    for i in range(m):
        u = B[i].copy()
        for j in range(i):
            denom = np.dot(U[j], U[j]) + EPS
            mu[i, j] = np.dot(B[i], U[j]) / denom
            u -= mu[i, j] * U[j]
        U[i] = u
        norm2[i] = np.dot(U[i], U[i])

    return U, mu, norm2


def lll_reduce(B, delta=0.99):
   
    B = B.copy().astype(float)
    m = B.shape[0]
    U, mu, norm2 = gram_schmidt(B)
    k = 1

    while k < m:
        
        for j in range(k - 1, -1, -1):
            q = int(round(mu[k, j]))
            if q != 0:
                B[k] -= q * B[j]
                U, mu, norm2 = gram_schmidt(B)

        
        if norm2[k] + EPS >= (delta - mu[k, k - 1] ** 2) * norm2[k - 1]:
            k += 1
        else:
            B[[k, k - 1]] = B[[k - 1, k]]
            U, mu, norm2 = gram_schmidt(B)
            k = max(k - 1, 1)

    return B


def babai_closest_vector(B, t):
    
    B = B.copy().astype(float)
    m = B.shape[0]
    U, mu, norm2 = gram_schmidt(B)

    y = t.copy().astype(float)
    coeffs = np.zeros(m, dtype=int)

    for i in range(m - 1, -1, -1):
        denom = norm2[i] + EPS
        tcoef = np.dot(y, U[i]) / denom
        ci = int(round(tcoef))
        coeffs[i] = ci
        y = y - ci * B[i]

    v = np.sum(coeffs[:, None] * B, axis=0)
    return v, coeffs


if __name__ == "__main__":
    print("===  Decryptia : Partie 1 — Réseaux Euclidiens (LLL, Babai) ===")

    B = np.array([
        [10.0, 1.0, 3.0],
        [3.0, 7.0, 2.0],
        [6.0, 2.0, 9.0]
    ])

    print("\nBase originale (lignes) :\n", B)

    # La réduction LLL
    B_red = lll_reduce(B, delta=0.99)
    print("\nBase réduite après LLL :\n", B_red)

    # le vecteur cible
    cible = np.array([46.2, 12.1, 33.7])
    v_approx, coeffs = babai_closest_vector(B_red, cible)

    print("\nVecteur cible :", cible)
    print("Vecteur du réseau approximé (Babai) :", v_approx)
    print("Coefficients entiers :", coeffs)
    print("Erreur (distance cible - approx) :", np.linalg.norm(cible - v_approx))
    print("\n Fin de la démonstration Decryptia — Partie 1.")
