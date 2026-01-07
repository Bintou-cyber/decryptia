# decrypt_visual_game.py
# Cryptris-like est  version graphique minimaliste (Matplotlib)
# Déplacement dans un réseau 2D pour résoudre un CVP bruité

import numpy as np
import matplotlib.pyplot as plt
from decrypt_lattice import lll_reduce

NOISE_LEVEL = 0.8     
WIN_THRESHOLD = 2  

B = np.array([
    [4.0, 1.0],
    [1.0, 3.0]
])

B_red = lll_reduce(B.copy(), delta=0.99)

true_target = np.array([8.0, 6.0])
noise = np.random.normal(0, NOISE_LEVEL, size=2)
cible = true_target + noise

coeffs = np.array([0, 0], dtype=int)

def lattice_point(c):
    return c[0] * B_red[0] + c[1] * B_red[1]

def lattice_points(B, r=range(-6, 7)):
    pts = []
    for i in r:
        for j in r:
            pts.append(i * B[0] + j * B[1])
    return np.array(pts)

pts = lattice_points(B_red)

fig, ax = plt.subplots(figsize=(7, 7))
ax.scatter(pts[:, 0], pts[:, 1], s=15, alpha=0.4)
ax.axhline(0, linewidth=0.5)
ax.axvline(0, linewidth=0.5)

origin = np.array([0, 0])
for i, v in enumerate(B_red):
    ax.arrow(0, 0, v[0], v[1],
             head_width=0.25, length_includes_head=True, color="black")
    ax.text(v[0] * 1.05, v[1] * 1.05,
            f"b{i+1}", color="blue")

ax.scatter(cible[0], cible[1], color="red", s=80, label="Cible")

player_point = lattice_point(coeffs)
player_plot = ax.scatter(player_point[0], player_point[1],
                          color="green", s=80, label="Joueur")

ax.set_aspect("equal", adjustable="box")
ax.legend()
ax.set_title("Cryptris — Déplace-toi avec les flèches")

def on_key(event):
    global coeffs

    if event.key == "left":
        coeffs[0] -= 1
    elif event.key == "right":
        coeffs[0] += 1
    elif event.key == "down":
        coeffs[1] -= 1
    elif event.key == "up":
        coeffs[1] += 1
    else:
        return

    new_point = lattice_point(coeffs)
    player_plot.set_offsets(new_point)

    dist = np.linalg.norm(cible - new_point)
    ax.set_title(f"Distance à la cible : {dist:.2f}")

    if dist <= WIN_THRESHOLD:
        ax.set_title("✅ Déchiffrement réussi — TU AS GAGNÉ")
        fig.canvas.mpl_disconnect(cid)

    fig.canvas.draw_idle()

cid = fig.canvas.mpl_connect("key_press_event", on_key)

plt.show()
