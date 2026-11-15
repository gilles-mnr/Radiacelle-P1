#
# Simulation: un téléphérique le long d'un cable attaché a deux extrémités
#
# Gilles Meunier 2026
#
# NOTATIONS:
#   xp == x' (dérivée spatiale)
#   xd == x point (dérivée temporelle)


import math

import matplotlib.pyplot as plt
import numpy as np

### Constantes

g = 9.81  # gravitation [m/s**2]

### Paramètres du système

m = 2.3   # masse du téléphérique [kg]
f_d = 1  # coefficient de frottement dynamique avec l'air

### Paramètres de la simulation
step = 0.001  # pas (dt) [s]
end = 20.0  # durée [s]

h_1 = 10
h_2 = 10 - 2.75
h = h_2 - h_1

d = 15                 # Distance entre les deux poteaux
f = math.sqrt(h**2 + d**2)  # Distance entre les deux points d'accroche
L = 15.5               # Longueur du cable

alpha = math.atan(h / d)

u_0 = -f / 2  # Position initiale [m]
ud_0 = 0.0    # Vitesse initiale en u [m/s]
v_0 = 0.0     # Position initiale en v [m]

t = np.arange(0, end, step)

a_sq = L**2 / 4
b_sq = (L**2 - f**2) / 4


### Simulation

u = np.empty_like(t)
ud = np.empty_like(t)
udd = np.empty_like(t)
v = np.empty_like(t)

# conditions initiales
u[0] = u_0
v[0] = v_0
ud[0] = ud_0

def rotate_uv_to_xy(u, v):
    """
    Rotation (u, v) --> (x, y), sans translation (pour les vecteurs : vitesses, etc.)
    @pre: u et v sont des composantes dans le repère (u, v). Soit des valeurs isolées soit des array numpy
    @post: retourne le tuple (x, y) avec les composantes dans le repère (x, y)
    """
    x = u * math.cos(alpha) - v * math.sin(alpha)
    y = u * math.sin(alpha) + v * math.cos(alpha)

    return (x, y)


def convert_uv_to_xy(u, v):
    """
    Changement de repère (u, v) --> (x, y) pour des positions (rotation + translation)
    @pre: u et v sont les coordonnées d'un ou plusieurs points dans le repère (u, v), en mètres.
          Soit des valeurs isolées, soit des arrays numpy de même taille.
          alpha, d, h_1 et h_2 sont définis (alpha en radians).
    @post: retourne le tuple (x, y) des coordonnées de ces points dans le repère (x, y), en mètres.
           x et y ont le même type et la même taille que u et v.
    """
    x, y = rotate_uv_to_xy(u, v)

    return (x + d/2, y + (h_1 + h_2) / 2)


def get_v(u):
    """
    Calcule la valeur de v en fonction de u
    @pre: u est la coordonnée en abscisse du téléphérique dans le repère (u,v)
    @post: retourne la valeur v en fonction de u, dans le repère (u,v)
    """
    return -math.sqrt((b_sq / a_sq) * (a_sq - u**2))

def get_vp(u, v):
    """
    Calcule v', la dérivée spatiale de v par rapport à u
    @pre: u et v sont les coordonnées du téléphérique dans le repère (u,v)
    @post: retourne la valeur de v' à ces coordonées
    """
    return -(b_sq / a_sq) * (u / v)

def get_vpp(u, v):
    """
    Calcule v'', la dérivée seconde spatiale de v par rapport à u
    @pre: u et v sont les coordonnées du téléphérique dans le repère (u,v)
    @post: retourne la valeur de v'' à ces coordonées
    """
    return -(b_sq / a_sq) * ((v - u * get_vp(u, v)) / v**2)


def get_vd(u,v, ud):
    """
    Calcule vd, la dérivée temporelle de v
    @pre: u, v sont les coordonées dans le repère (u,v) (soit un array numpy soit des valeurs isolées)
          ud est la dérivée temporelle de u (soit un array soit valeurs isolées, mais comme (uv))
    @post: retourne la valeur de vd
    """
    return get_vp(u, v) * ud

def get_vdd(u, v, ud, udd):
    """
    Calcule vdd, la dérivée seconde temporelle de v
    @pre: u, v sont les coordonées dans le repère (u,v) (soit un array numpy soit des valeurs isolées)
          ud, udd sont les dérivées temporelle et seconde temporelle de u (soit un array soit valeurs isolées, mais comme u et v)
    @post: retourne la valeur de vdd
    """
    return get_vpp(u,v) * ud**2 + get_vp(u, v) * udd



end_index = len(t) - 1
for i in range(len(t) - 1):
    dt = step

    v[i] = get_v(u[i])
    vp = get_vp(u[i], v[i])
    vpp = get_vpp(u[i], v[i])

    t1 = (vp * vpp * (ud[i] ** 2))
    t2 = g * (math.sin(alpha) + vp * math.cos(alpha))
    frot = f_d * ud[i] / m 
    udd[i] = -((t1 + t2) / (1 + vp**2) + frot)
        
    # calcul accélération, vitesse, position
    ud[i + 1] = ud[i] + udd[i] * dt
    u[i + 1] = u[i] + ud[i] * dt

    if u[i + 1] > f / 2:
        end_index = i
        print("Arrivé au bout")
        break



# On coupe les parties inintéressantes
t = t[:end_index]
u = u[:end_index]
ud = ud[:end_index]
udd = udd[:end_index]
v = v[:end_index]

vd = get_vd(u, v, ud)
vdd = get_vdd(u, v, ud, udd)


### CONVERSIONS EN XY
x, y = convert_uv_to_xy(u, v)
xd, yd = rotate_uv_to_xy(np.hypot(ud, vd), vd)
xdd, ydd = rotate_uv_to_xy(np.hypot(udd, vdd), vdd)

### GRAPHIQUES


# Position, vitesse et accélération en u en fonction du temps
plt.figure("Cinématique de l'axe u")

plt.plot(t, u, label="Position")
plt.plot(t, ud, label="Vitesse")
plt.plot(t, udd, label="Accélération")

plt.xlabel("t [s]")
plt.ylabel("u [m]")
plt.legend()

# Vitesse et accélération en fonction du temps
plt.figure("Cinématique")
plt.plot(t, np.hypot(xd, yd), label="Vitesse")
plt.plot(t, np.hypot(xdd, ydd), label="accélération")

plt.xlabel("t [s]")
plt.legend()

# Trajectoire en (x, y)
plt.figure("Trajectoire")


# Montrer l'ellipse complète pour visualiser
theta = np.linspace(0, 2 * np.pi, 300)
x_ellipse, y_ellipse = convert_uv_to_xy(math.sqrt(a_sq) * np.cos(theta), math.sqrt(b_sq) * np.sin(theta))

plt.plot(x_ellipse, y_ellipse, '--', label="Ellipse complète", alpha=0.3, color="tab:blue")
plt.plot(*convert_uv_to_xy(u,v), label="Trajectoire elliptique", color="tab:blue")

plt.xlabel("x [m]")
plt.ylabel("y [m]")
plt.legend()

plt.axis('equal')


# Énergies
plt.figure("Énergie")

ep = m * g * y
ec = (m * np.hypot(xd, yd) ** 2) / 2

plt.plot(t, ep, label="Énergie potentielle")
plt.plot(t, ec, label="Énergie cinétique")
plt.plot(t, ep + ec, label="Énergie mécanique")

plt.xlabel("t [s]")
plt.ylabel("E [J]")
plt.legend()

# Vitesse en x et y en fonction de x
plt.figure("Vitesse (x, y)")

xd, yd = rotate_uv_to_xy(ud, get_vd(u, v, ud))

plt.plot(convert_uv_to_xy(u,v)[0], xd, label="Vitesse en x")
plt.plot(convert_uv_to_xy(u,v)[0], yd, label="Vitesse en y")

plt.xlabel("x [m]")
plt.ylabel("Vitesse [m/s]")
plt.legend()

#plt.show()


# Il faut enlever le .show() pour que ça marche
for fig_num in plt.get_fignums():
    fig = plt.figure(fig_num)
    
    # Récupère le nom (le string) que vous avez attribué à la figure
    fig_name = fig.get_label()
        
    # Sauvegarde (ex: Evolution_Ventes.png)
    fig.savefig(f"{fig_name}.png", dpi=300, bbox_inches='tight')
    plt.close(fig)
# On affiche les graphes



