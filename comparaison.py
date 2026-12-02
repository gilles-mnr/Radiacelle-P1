#
# Superposition des courbes simulées et des mesures réelles, puis sauvegarde des graphiques en PNG
#
# Ce fichier a été partiellement généré par IA, afin d'améliorer les résultats et réduire le bruit
# L'IA a également été utilisée pour gagner du temps dans les taches "bulk" ou répétitives:
# (e.g. générer les graphs à la fin, changer la couleurs des courbes)
import os

import matplotlib.pyplot as plt
import numpy as np

# Importer simulation lance les calculs et crée les figures matplotlib de base
import simulation as sim

# Ce fichier n'est pas fourni dans le rapport, car il n'est pas intéressant
# il sert uniq. à importer les valeurs de Trackerepuis un fichier .csv
from donnees_reelles import charger_donnees_reelles


def couleur_simu(fig, index, defaut):
    """
    Récupère la couleur d'une courbe de la simulation pour tracer la courbe réelle de la même couleur.
    @pre: fig est une figure matplotlib, index est un entier >= 0 (numéro de la courbe),
          defaut est une couleur utilisée si la courbe n'est pas trouvée.
    @post: retourne la couleur de la courbe demandée, ou defaut si elle n'existe pas.
    """
    if fig.axes and index < len(fig.axes[0].lines):
        return fig.axes[0].lines[index].get_color()
    return defaut


# Chargement des données réelles avec les mêmes paramètres que la simulation
reel = charger_donnees_reelles(
    nom_fichier="data/26-11-18-positions.csv",
    d=sim.d,
    h_1=sim.h_1,
    h_2=sim.h_2,
    alpha=sim.alpha,
    m=sim.m,
    g=sim.g
)

# Ajout des courbes réelles (en pointillés avec des points) sur chaque graphique de la simulation

# Cinématique le long de l'axe u (courbes : Position, Vitesse, Accélération)
fig = plt.figure("Cinématique de l'axe u")
plt.plot(reel["t"], reel["u"], '--o', markersize=3, color=couleur_simu(fig, 0, "tab:blue"), label="Position (Réel)")
plt.plot(reel["t"], reel["ud"], '--o', markersize=3, color=couleur_simu(fig, 1, "tab:orange"), label="Vitesse (Réel)")
plt.plot(reel["t"], reel['udd'], '--o', markersize=3, color=couleur_simu(fig, 2, "tab:green"), label="Accélération (Réel)")
plt.legend()

# Vitesse et accélération totales (courbes : Vitesse, Accélération)
fig = plt.figure("Cinématique")
plt.plot(reel["t"], reel["vitesse"], '--o', markersize=3, color=couleur_simu(fig, 0, "tab:blue"), label="Vitesse (Réel)")
plt.plot(reel["t"], reel["accel"], '--o', markersize=3, color=couleur_simu(fig, 1, "tab:orange"), label="Accélération (Réel)")
plt.legend()

# Trajectoire dans le plan (x, y) (courbes : Ellipse complète, Trajectoire simulée)
fig = plt.figure("Trajectoire")
plt.plot(reel["x"], reel["y"], '--o', markersize=4, color=couleur_simu(fig, 1, "tab:blue"), label="Trajectoire (Réel)")
plt.legend(loc="upper left", bbox_to_anchor=(1.02, 1))


# Énergies potentielle, cinétique et mécanique (courbes : Ep, Ec, Em)
fig = plt.figure("Énergie")
plt.plot(reel["t"], reel["ep"], '--o', markersize=3, color=couleur_simu(fig, 0, "tab:blue"), label="Énergie potentielle (Réel)")
plt.plot(reel["t"], reel["ec"], '--o', markersize=3, color=couleur_simu(fig, 1, "tab:orange"), label="Énergie cinétique (Réel)")
plt.plot(reel["t"], reel["em"], '--o', markersize=3, color=couleur_simu(fig, 2, "tab:green"), label="Énergie mécanique (Réel)")
plt.legend()

# Rendement énergétique instantané
fig = plt.figure("Rendement")
plt.ylim(-1.5, 1.5)  # limite l'axe vertical pour que les pics isolés n'écrasent pas la courbe

# Moyenne glissante sur 9 points pour lisser le bruit sur le rendement réel
fenetre = 9
r_lisse = np.convolve(reel["r"], np.ones(fenetre) / fenetre, mode="valid")
t_lisse = reel["t"][:-1][fenetre // 2 : -(fenetre // 2)]

plt.plot(t_lisse, r_lisse, '--o', label="Rendement (Réel)", color='darkorange', markersize=3)
plt.legend()

# Vitesses horizontale et verticale en fonction de x (courbes : Vitesse en x, Vitesse en y)
fig = plt.figure("Vitesse (x, y)")
plt.plot(reel["x"], reel["xd"], '--o', markersize=3, color=couleur_simu(fig, 0, "tab:blue"), label="Vitesse en x (Réel)")
plt.plot(reel["x"], reel["yd"], '--o', markersize=3, color=couleur_simu(fig, 1, "tab:orange"), label="Vitesse en y (Réel)")
plt.legend()

# Sauvegarde de tous les graphiques dans le dossier graphs/
dossier_sortie = "graphs"
os.makedirs(dossier_sortie, exist_ok=True)

for fig_num in plt.get_fignums():
    fig = plt.figure(fig_num)
    fig_name = fig.get_label() or f"graphique_{fig_num}"
    chemin_fichier = os.path.join(dossier_sortie, f"{fig_name}.png")
    fig.savefig(chemin_fichier, dpi=300, bbox_inches='tight')
    plt.close(fig)

# Calcul des rendements moyens en ne gardant que les valeurs comprises entre 0 et 1
r_simu_valide = sim.r[(sim.r >= 0) & (sim.r <= 1)]
r_reel_valide = reel["r"][(reel["r"] >= 0) & (reel["r"] <= 1)]

print(f"Rendement moyen (Simulation) : {np.mean(r_simu_valide):.2f}")
print(f"Rendement moyen (Réel)       : {np.mean(r_reel_valide):.2f}")