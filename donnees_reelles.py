#
# Chargement et traitement des mesures expérimentales (issues du pointage vidéo)
#

import math

import numpy as np
from scipy.signal import savgol_filter

from simulation import calculer_rendement


def charger_donnees_reelles(nom_fichier, d, h_1, h_2, alpha, m, g):
    """
    Lit un fichier CSV de positions mesurées (t, x, y), lisse la trajectoire
    puis calcule les vitesses, accélérations, coordonnées sur l'axe u, énergies et rendement.
    @pre: nom_fichier est le chemin vers un fichier CSV séparé par ';' avec une ligne d'en-tête
          et au moins 11 lignes contenant (t [s], x [m], y [m]).
          d, h_1, h_2 [m], alpha [rad], m [kg] (> 0) et g [m/s²] (> 0) sont les paramètres du système.
    @post: retourne un dictionnaire contenant les tableaux numpy :
           "t", "x", "y", "xd", "yd", "vitesse", "accel",
           "u", "ud", "udd", "ep", "ec", "em" et "r".
    """
    # Lecture des colonnes temps, x et y en ignorant la première ligne du CSV
    data = np.loadtxt(nom_fichier, delimiter=";", skiprows=1)

    t = data[:, 0]
    x = data[:, 1]
    y = data[:, 2]

    # Lissage de Savitzky-Golay pour réduire le bruit du pointage vidéo avant de dériver
    x = savgol_filter(x, window_length=11, polyorder=3)
    y = savgol_filter(y, window_length=11, polyorder=3)

    # Passage inverse de (x, y) vers l'axe u du câble (centrage puis rotation)
    x_centre = x - d / 2
    y_centre = y - (h_1 + h_2) / 2
    u = x_centre * math.cos(alpha) + y_centre * math.sin(alpha)

    # Calcul des dérivées numériques pour obtenir les vitesses et les accélérations
    xd = np.gradient(x, t)
    yd = np.gradient(y, t)

    xdd = np.gradient(xd, t)
    ydd = np.gradient(yd, t)

    # Normes de la vitesse et de l'accélération totales
    vitesse_totale = np.hypot(xd, yd)
    accel_totale = np.hypot(xdd, ydd)

    # Vitesse et accélération selon l'axe u du câble
    ud = np.gradient(u, t)
    udd = np.gradient(ud, t)

    # Calcul des énergies à partir de la hauteur y et de la vitesse totale
    ep = m * g * y
    ec = 0.5 * m * (vitesse_totale ** 2)
    em = ep + ec

    # Calcul du rendement avec la même fonction que la simulation
    r = calculer_rendement(ec, ep)

    return {
        "t": t, "x": x, "y": y,
        "xd": xd, "yd": yd,
        "vitesse": vitesse_totale, "accel": accel_totale,
        "u": u, "ud": ud, "udd": udd,
        "ep": ep, "ec": ec, "em": em, "r": r
    }