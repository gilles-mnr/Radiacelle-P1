#
# Simulation : un téléphérique glissant le long d'un câble attaché à deux extrémités
#
# NOTATIONS :
#   xp == x'  (dérivée spatiale par rapport à u)
#   xd == ẋ   (dérivée temporelle par rapport à t)
#   xdd == ẍ  (dérivée seconde temporelle par rapport à t)


import math
import os

import matplotlib.pyplot as plt
import numpy as np

### Constantes physiques

g = 9.81  # accélération de la pesanteur [m/s²]

### Paramètres du système

m = 1.059    # masse du téléphérique [kg]
f_d = 0.35   # coefficient de frottement dynamique linéaire

### Paramètres de la simulation

step = 0.0001  # pas de temps dt pour la méthode d'Euler [s], si bas pour être sûr de pas louper la cheminée
end = 20.0     # durée maximale simulée [s]

# Hauteurs des deux points d'accroche du câble [m]
h_2 = 3    # hauteur de l'attache d'arrivée (en x = d) [m]
h_1 = h_2 + 2.75          # hauteur de l'attache de départ (en x = 0) [m]
h = h_2 - h_1      # dénivelé entre l'arrivée et le départ (négatif car ça descend) [m]

# Géométrie globale du câble
d = 15                      # distance horizontale entre les deux poteaux [m]
f = math.sqrt(h**2 + d**2)  # distance directe entre les deux points d'accroche (distance focale) [m]
L = 15.5 - 0.1              # longueur totale du câble tendu [m]

# Angle d'inclinaison de la droite reliant les deux attaches par rapport à l'horizontale [rad]
alpha = math.atan(h / d)

# Conditions initiales dans le repère (u, v) aligné avec le câble :
# le téléphérique part au repos depuis le point d'accroche de départ (-f/2, 0)
u_0 = -f / 2  # position initiale en u [m]
ud_0 = 0.0    # vitesse initiale en u [m/s]
v_0 = 0.0     # position initiale en v [m]

# Positions (x, y) des sommets des 6 cheminées [m] : hauteurs décroissantes de 100 cm à 80 cm
#  (on nous a dit que les hauteurs variaient entre 1 et 0.8)
cheminees = [
    (2.5, 1.00),
    (4.5, 0.96),
    (6.5, 0.92),
    (8.5, 0.88),
    (10.5, 0.84),
    (12.5, 0.80),
]

# Tableau des instants simulés
t = np.arange(0, end, step)

# Le câble de longueur constante L = l_1 + l_2 contraint la nacelle sur une ellipse
# dont les deux attaches sont les foyers : on précalcule les carrés des demi-axes a et b
a_sq = L**2 / 4
b_sq = (L**2 - f**2) / 4


### Préparation des tableaux de simulation

u = np.empty_like(t)
ud = np.empty_like(t)
udd = np.empty_like(t)
v = np.empty_like(t)

# Initialisation à t = 0
u[0] = u_0
v[0] = v_0
ud[0] = ud_0


def rotate_uv_to_xy(u, v):
    """
    Effectue une rotation du repère incliné (u, v) vers le repère réel (x, y), sans translation.
    Utilisée pour convertir des vecteurs (vitesses, accélérations).
    @pre: u et v sont des nombres ou des tableaux numpy de même taille dans le repère (u, v).
          La variable globale alpha est définie [rad].
    @post: retourne un tuple (x, y) contenant les composantes dans le repère (x, y),
           de même type et même taille que u et v.
    """
    x = u * math.cos(alpha) - v * math.sin(alpha)
    y = u * math.sin(alpha) + v * math.cos(alpha)

    return (x, y)


def convert_uv_to_xy(u, v):
    """
    Changement de repère complet (u, v) --> (x, y) pour des positions (rotation + translation).
    @pre: u et v sont des nombres ou des tableaux numpy de même taille dans le repère (u, v) [m].
          alpha [rad], d, h_1 et h_2 [m] sont définis.
    @post: retourne le tuple (x, y) des coordonnées dans le repère du sol (x, y) [m],
           de même type et même taille que u et v.
    """
    # On tourne d'abord dans le repère horizontal/vertical, puis on décale vers le milieu des attaches
    x, y = rotate_uv_to_xy(u, v)

    return (x + d / 2, y + (h_1 + h_2) / 2)


def get_v(u):
    """
    Calcule la coordonnée v sur la partie inférieure de l'ellipse en fonction de u.
    @pre: u est un nombre représentant la position sur l'axe u [m], avec u**2 <= a_sq.
          a_sq et b_sq sont définis et strictement positifs.
    @post: retourne la position v <= 0 correspondante dans le repère (u, v) [m].
    """
    # Signe négatif car la nacelle pend sous la droite reliant les deux attaches
    return -math.sqrt((b_sq / a_sq) * (a_sq - u**2))


def get_vp(u, v):
    """
    Calcule v', la dérivée spatiale de v par rapport à u (pente de l'ellipse).
    @pre: u et v sont des nombres ou des tableaux numpy de même taille [m], avec v != 0.
          a_sq et b_sq sont définis et strictement positifs.
    @post: retourne v' = dv/du (sans unité), de même type et même taille que u et v.
    """
    return -(b_sq / a_sq) * (u / v)


def get_vpp(u, v):
    """
    Calcule v'', la dérivée seconde spatiale de v par rapport à u (courbure de l'ellipse).
    @pre: u et v sont des nombres ou des tableaux numpy de même taille [m], avec v != 0.
          a_sq et b_sq sont définis et strictement positifs.
    @post: retourne v'' = d²v/du² [1/m], de même type et même taille que u et v.
    """
    return -(b_sq / a_sq) * ((v - u * get_vp(u, v)) / v**2)


def get_vd(u, v, ud):
    """
    Calcule vd (v̇), la dérivée temporelle de v.
    @pre: u, v et ud sont des nombres ou des tableaux numpy de même taille, avec v != 0.
          u et v sont les positions [m] et ud la vitesse en u [m/s].
    @post: retourne la vitesse selon v [m/s], de même type et même taille que les entrées.
    """
    return get_vp(u, v) * ud


def get_vdd(u, v, ud, udd):
    """
    Calcule vdd (v̈), la dérivée seconde temporelle de v.
    @pre: u, v, ud et udd sont des nombres ou des tableaux numpy de même taille, avec v != 0.
          u, v sont les positions [m], ud la vitesse [m/s] et udd l'accélération [m/s²].
    @post: retourne l'accélération selon v [m/s²], de même type et même taille que les entrées.
    """
    return get_vpp(u, v) * ud**2 + get_vp(u, v) * udd


def calculer_rendement(ec, ep):
    """
    Calcule le rendement instantané selon les deux formules de l'énoncé :
    - en descente (diff_ep <= 0) : -diff_ec / diff_ep
    - en remontée (diff_ep > 0)  : -diff_ep / diff_ec
    @pre: ec et ep sont des tableaux numpy de même taille (>= 2) contenant les énergies [J].
    @post: retourne un tableau numpy de taille len(ec) - 1 avec le rendement instantané
           (0.0 si le dénominateur est nul).
    """
    rendement = []
    for i in range(len(ec) - 1):
        diff_ec = ec[i + 1] - ec[i]
        diff_ep = ep[i + 1] - ep[i]

        if diff_ep > 0:  # La nacelle remonte : l'énergie cinétique se transforme en énergie potentielle
            if diff_ec == 0:
                rendement.append(0.0)
            else:
                rendement.append(-diff_ep / diff_ec)
        else:            # La nacelle descend : l'énergie potentielle se transforme en énergie cinétique
            if diff_ep == 0:
                rendement.append(0.0)
            else:
                rendement.append(-diff_ec / diff_ep)

    return np.array(rendement, dtype=float)


def get_t_chute(y_0, yd_0, y_cible=0.0):
    """
    Calcule le temps de chute d'un cadeau largué à la hauteur y_0 avec la vitesse verticale yd_0
    (sans frottement de l'air) jusqu'à la hauteur y_cible.
    @pre: y_0 [m] et yd_0 [m/s] sont des nombres ou des tableaux numpy de même taille,
          y_cible est un nombre [m] tel que y_0 >= y_cible.
    @post: retourne le temps de chute jusqu'à y = y_cible [s], de même type et même taille que y_0.
    """
    # Solution positive de y_0 + yd_0 * t - 0.5 * g * t² = y_cible
    return (yd_0 + np.sqrt(yd_0**2 + 2 * g * (y_0 - y_cible))) / g


def get_x_impact(x_0, y_0, xd_0, yd_0, y_cible=0.0):
    """
    Calcule la position horizontale d'impact à la hauteur y_cible d'un cadeau largué en (x_0, y_0)
    avec la vitesse (xd_0, yd_0).
    @pre: x_0, y_0 [m] et xd_0, yd_0 [m/s] sont des nombres ou des tableaux numpy de même taille,
          y_cible est un nombre [m] tel que y_0 >= y_cible.
    @post: retourne la position x où le cadeau arrive à la hauteur y_cible [m],
           de même type et même taille que les entrées.
    """
    # Sans frottement de l'air, la vitesse horizontale ne change pas pendant la chute
    t_chute = get_t_chute(y_0, yd_0, y_cible)
    return x_0 + xd_0 * t_chute


def get_trajectoire_cadeau(x_0, y_0, xd_0, yd_0, y_cible=0.0, nb_points=50):
    """
    Calcule la trajectoire parabolique (x, y) d'un cadeau largué en (x_0, y_0)
    avec la vitesse (xd_0, yd_0), jusqu'à la hauteur y_cible.
    @pre: x_0, y_0 [m] et xd_0, yd_0 [m/s] sont les coordonnées et vitesses au moment du largage,
          y_cible est un nombre [m] tel que y_0 >= y_cible, et nb_points est un entier >= 2.
    @post: retourne le tuple (x_cadeau, y_cadeau) de deux tableaux numpy de taille nb_points
           donnant la trajectoire du cadeau jusqu'à y = y_cible [m].
    """
    t_chute = get_t_chute(y_0, yd_0, y_cible)
    t_cadeau = np.linspace(0, t_chute, nb_points)
    x_cadeau = x_0 + xd_0 * t_cadeau
    y_cadeau = y_0 + yd_0 * t_cadeau - (g * t_cadeau**2) / 2

    return (x_cadeau, y_cadeau)


def calculer_points_largage(x_cheminee, y_cheminee, t, x, y, xd, yd):
    """
    Cherche les instants de la simulation où un cadeau largué depuis la nacelle tombe dans la cheminée
    placée en (x_cheminee, y_cheminee).
    @pre: x_cheminee et y_cheminee sont les coordonnées du sommet de la cheminée [m].
          t [s], x, y [m], xd, yd [m/s] sont des tableaux numpy de même taille issus de la simulation,
          avec y >= y_cheminee.
    @post: retourne une liste de tuples (t_l, x_l, y_l, xd_l, yd_l) aux instants simulés les plus proches
           d'un impact en (x_cheminee, y_cheminee). La liste est vide si aucun largage n'est possible.
    """
    # Pour chaque instant simulé, on regarde où le cadeau tomberait à la hauteur de cette cheminée
    x_imp = get_x_impact(x, y, xd, yd, y_cheminee)
    ecart = x_imp - x_cheminee
    points = []

    # Un changement de signe de l'écart indique qu'on passe de "trop tôt" à "trop tard" (ou inversement)
    for i in range(len(ecart) - 1):
        if ecart[i] == 0:
            points.append((t[i], x[i], y[i], xd[i], yd[i]))
        elif ecart[i] * ecart[i + 1] < 0:
            # On garde directement le pas de temps simulé le plus proche du zéro
            idx = i if abs(ecart[i]) <= abs(ecart[i + 1]) else i + 1
            points.append((t[idx], x[idx], y[idx], xd[idx], yd[idx]))

    return points


### Boucle d'intégration numérique (méthode d'Euler)

end_index = len(t) - 1
for i in range(len(t) - 1):
    dt = step

    # Géométrie locale du câble à la position courante u[i]
    v[i] = get_v(u[i])
    vp = get_vp(u[i], v[i])
    vpp = get_vpp(u[i], v[i])

    # Termes de l'équation différentielle du mouvement :
    t1 = vp * vpp * (ud[i] ** 2)
    t2 = g * (math.sin(alpha) + vp * math.cos(alpha))

    # Frottement dynamique linéaire proportionnel à la vitesse (et inversement à la masse)
    frot_air = f_d * ud[i] / m

    # Accélération résultante selon l'axe u
    udd[i] = -((t1 + t2) / (1 + vp**2) + frot_air)

    # Mise à jour de la vitesse et de la position au pas suivant (Euler)
    ud[i + 1] = ud[i] + udd[i] * dt
    u[i + 1] = u[i] + ud[i] * dt

    # Arrêt dès que la nacelle atteint l'attache d'arrivée (en u = +f/2)
    if u[i + 1] > f / 2:
        end_index = i
        break

    # Sécurité : arrêt si la nacelle perd toute sa vitesse et commence à repartir en arrière
    if ud[i + 1] < 0:
        end_index = i + 1
        print("Le téléphérique repart en arrière, arrêt de la simulation")
        break


# On tronque les tableaux à la fin réelle du trajet pour ne pas garder de valeurs non calculées
t = t[:end_index]
u = u[:end_index]
ud = ud[:end_index]
udd = udd[:end_index]
v = v[:end_index]

# Calcul des vitesses et accélérations selon v à partir des tableaux complets
vd = get_vd(u, v, ud)
vdd = get_vdd(u, v, ud, udd)


### Passage dans le repère réel (x, y)

x, y = convert_uv_to_xy(u, v)
xd, yd = rotate_uv_to_xy(ud, vd)
xdd, ydd = rotate_uv_to_xy(udd, vdd)


### Calcul des points de largage (chute libre sans frottement de l'air sur le cadeau)

largages = {}
for x_cheminee, y_cheminee in cheminees:
    points = calculer_points_largage(x_cheminee, y_cheminee, t, x, y, xd, yd)
    largages[(x_cheminee, y_cheminee)] = points
    if not points:
        print(f"Cheminée (x={x_cheminee:4.1f} m, y={y_cheminee:.2f} m) : aucun largage possible")
    for (t_l, x_l, y_l, xd_l, yd_l) in points:
        # Distance l_1 depuis l'attache de départ (0, h_1) pour repérer le déclencheur (cure-dents tous les 25 cm)
        l_1 = math.hypot(x_l, y_l - h_1)
        if __name__ == "__main__":
            print(
                f"Cheminée (x={x_cheminee:4.1f} m) : "
                f"t = {t_l:.3f} s | Cure-dent: trou n°{l_1 / 0.25:.2f}"
            )


### Graphiques

# Position, vitesse et accélération selon l'axe incliné u
plt.figure("Cinématique de l'axe u")

plt.plot(t, u, label="Position")
plt.plot(t, ud, label="Vitesse")
plt.plot(t, udd, label="Accélération")

plt.xlabel("t [s]")
plt.ylabel("u [m]")
plt.legend()

# Normes de la vitesse et de l'accélération totales au cours du temps
plt.figure("Cinématique")
plt.plot(t, np.hypot(xd, yd), label="Vitesse")
plt.plot(t, np.hypot(xdd, ydd), label="accélération")

plt.xlabel("t [s]")
plt.legend()

# Trajectoire réelle dans le plan (x, y) avec les cheminées et les chutes des cadeaux
plt.figure("Trajectoire")

# Tracé de l'ellipse complète en arrière-plan pour voir la forme imposée par le câble
theta = np.linspace(0, 2 * np.pi, 300)
x_ellipse, y_ellipse = convert_uv_to_xy(math.sqrt(a_sq) * np.cos(theta), math.sqrt(b_sq) * np.sin(theta))

plt.plot(x_ellipse, y_ellipse, '--', label="Ellipse complète", alpha=0.3, color="tab:blue")
plt.plot(*convert_uv_to_xy(u, v), label="Trajectoire elliptique", color="tab:blue")

# Affichage de chaque cheminée, de son point de largage et de la parabole du cadeau
premier_largage = True    # évite d'afficher la légende plusieurs fois
premiere_cheminee = True
for (x_cheminee, y_cheminee), points in largages.items():
    plt.plot([x_cheminee, x_cheminee], [0, y_cheminee], color="green", linewidth=3,
             label="Cheminée" if premiere_cheminee else None)
    premiere_cheminee = False
    for (t_l, x_l, y_l, xd_l, yd_l) in points:
        x_cadeau, y_cadeau = get_trajectoire_cadeau(x_l, y_l, xd_l, yd_l, y_cheminee)
        plt.plot(x_l, y_l, "ro", label="Point de largage" if premier_largage else None)
        plt.plot(x_cheminee, y_cheminee, "gx", label="Impact visé" if premier_largage else None)
        plt.plot(x_cadeau, y_cadeau, ":", color="red", alpha=0.6,
                 label="Trajectoire du cadeau" if premier_largage else None)
        premier_largage = False

plt.xlabel("x [m]")
plt.ylabel("y [m]")
plt.gca().set_aspect('equal', adjustable='box')  # même échelle sur x et y pour ne pas déformer l'ellipse ni les paraboles
plt.ylim(bottom=0)  # n'affiche que les hauteurs positives (au-dessus du sol)
plt.legend(loc="upper left", bbox_to_anchor=(1.02, 1))

# Évolution des énergies potentielle, cinétique et mécanique
plt.figure("Énergie")

ep = m * g * y
ec = (m * np.hypot(xd, yd) ** 2) / 2

plt.plot(t, ep, label="Énergie potentielle")
plt.plot(t, ec, label="Énergie cinétique")
plt.plot(t, ep + ec, label="Énergie mécanique")

plt.xlabel("t [s]")
plt.ylabel("E [J]")
plt.legend()

# Rendement énergétique instantané au cours du trajet
r = calculer_rendement(ec, ep)

plt.figure("Rendement")
plt.axhline(y=1, linestyle='--', color='lightgrey')
plt.axhline(y=0, linestyle='--', color='lightgrey')
plt.axhline(y=-1, linestyle='--', color='lightgrey')
plt.plot(t[:-1], r, label="Rendement", color='darkorange')

plt.ylim(-1.5, 1.5)  # limite l'axe vertical pour que les pics isolés n'écrasent pas la courbe
plt.xlabel("t [s]")
plt.ylabel("Rendement")
plt.legend()

# Vitesses horizontale et verticale en fonction de la position x
plt.figure("Vitesse (x, y)")

xd, yd = rotate_uv_to_xy(ud, get_vd(u, v, ud))

plt.plot(convert_uv_to_xy(u, v)[0], xd, label="Vitesse en x")
plt.plot(convert_uv_to_xy(u, v)[0], yd, label="Vitesse en y")

plt.xlabel("x [m]")
plt.ylabel("Vitesse [m/s]")
plt.legend()

if __name__ == "__main__":
    # Sauvegarde de tous les graphiques dans le dossier graphs/
    dossier_sortie = "graphs"
    os.makedirs(dossier_sortie, exist_ok=True)

    for fig_num in plt.get_fignums():
        fig = plt.figure(fig_num)
        fig_name = fig.get_label() or f"graphique_{fig_num}"
        chemin_fichier = os.path.join(dossier_sortie, f"{fig_name}.png")
        fig.savefig(chemin_fichier, dpi=300, bbox_inches='tight')
        plt.close(fig)
