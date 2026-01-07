
# decrypt_visual.py
# Projet Decryptia  Étape 2 : Visualisation 2D du réseau (Lattice)


import numpy as np
import matplotlib.pyplot as plt
from decrypt_lattice import gram_schmidt, lll_reduce, babai_closest_vector


def lattice_points(B, coeff_range=range(-5, 6)):
   
    pts = []
    for i in coeff_range:
        for j in coeff_range:
            pt = i * B[0] + j * B[1]
            pts.append(pt)
    return np.array(pts)


def plot_basis(ax, B, origin=(0, 0), label_prefix='b'):
    
    o = np.array(origin)
    for idx, v in enumerate(B):
        ax.arrow(o[0], o[1], v[0], v[1],
                 head_width=0.25, length_includes_head=True, color='black')
        ax.text(v[0] * 1.05, v[1] * 1.05,
                f'{label_prefix}{idx + 1}={np.round(v, 2)}',
                fontsize=9, color='blue')


def visualize_2d_example():
    
    B = np.array([
        [4.0, 1.0],  
        [1.0, 3.0]   
    ])

    print("\n=== DECRYPTIA — ÉTAPE 2 : VISUALISATION DU LATTICE ===")
    print("\nBase originale (lignes) :")
    print(B)

    B_red = lll_reduce(B.copy(), delta=0.99)
    print("\nBase après réduction LLL (lignes) :")
    print(B_red)

    # le points du réseau pour affichage
    pts_orig = lattice_points(B, coeff_range=range(-6, 7))
    pts_red = lattice_points(B_red, coeff_range=range(-6, 7))

    cible = np.array([9.2, 6.7])

    v_babai_orig, coeffs_orig = babai_closest_vector(B, cible)
    v_babai_red, coeffs_red = babai_closest_vector(B_red, cible)

    print("\nVecteur cible :", cible)
    print("Babai (base originale) -> vecteur :", v_babai_orig, "coeffs :", coeffs_orig)
    print("Babai (base réduite)  -> vecteur :", v_babai_red, "coeffs :", coeffs_red)
    print("Norme résiduelle (orig) :", np.linalg.norm(cible - v_babai_orig))
    print("Norme résiduelle (red)  :", np.linalg.norm(cible - v_babai_red))

    fig, axes = plt.subplots(1, 2, figsize=(12, 5))


    ax = axes[0]
    ax.set_title("Base originale et points du réseau")
    ax.axhline(0, linewidth=0.5)
    ax.axvline(0, linewidth=0.5)
    ax.scatter(pts_orig[:, 0], pts_orig[:, 1], s=10, alpha=0.6)
    plot_basis(ax, B, label_prefix='b')
    ax.scatter([cible[0]], [cible[1]], color='red', label='Cible', zorder=5)
    ax.scatter([v_babai_orig[0]], [v_babai_orig[1]],
               color='orange', label='Babai (orig)', zorder=5)
    ax.plot([cible[0], v_babai_orig[0]], [cible[1], v_babai_orig[1]],
            '--', linewidth=1)
    ax.legend()
    ax.set_aspect('equal', adjustable='box')

    ax = axes[1]
    ax.set_title("Base LLL-réduite et points du réseau")
    ax.axhline(0, linewidth=0.5)
    ax.axvline(0, linewidth=0.5)
    ax.scatter(pts_red[:, 0], pts_red[:, 1], s=10, alpha=0.6)
    plot_basis(ax, B_red, label_prefix='b_red')
    ax.scatter([cible[0]], [cible[1]], color='red', label='Cible', zorder=5)
    ax.scatter([v_babai_red[0]], [v_babai_red[1]],
               color='orange', label='Babai (red)', zorder=5)
    ax.plot([cible[0], v_babai_red[0]], [cible[1], v_babai_red[1]],
            '--', linewidth=1)
    ax.legend()
    ax.set_aspect('equal', adjustable='box')

    plt.tight_layout()
    plt.show()

if __name__ == "__main__" : 
    visualize_2d_example()
