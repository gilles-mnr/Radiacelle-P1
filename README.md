<div align="center">

<img src="images/logo.jpg" alt="Logo Radiacelle — Une nacelle pour Saint-Nicolas" width="220">

# Radiacelle — Une nacelle pour Saint-Nicolas

**Conception, modélisation physique, simulation numérique et prototypage d'une nacelle autonome zéro budget pour le largage de cadeaux le long d'un câble suspendu.**

[![Contexte](https://img.shields.io/badge/UCLouvain%20%C2%B7%20EPL-LEPL1501%20(Groupe%2062)-003366?style=for-the-badge)](https://uclouvain.be)
[![Concours](https://img.shields.io/badge/Concours-3%E1%B5%89%20place%20(triple%20%C3%A9galit%C3%A9%201%CA%B3%E1%B5%89)-F5B041?style=for-the-badge)](#8-r%C3%A9sultats-au-concours-et-conclusion)
[![Budget](https://img.shields.io/badge/Budget-0%20%E2%82%AC-2ECC71?style=for-the-badge)](#43-budget-et-comptabilit%C3%A9)
[![Éco-conception](https://img.shields.io/badge/Fin%20de%20vie-0%20%25%20d%C3%A9chet-27AE60?style=for-the-badge)](#4-bilan-de-masse-acv-simplifi%C3%A9e-et-budget)
[![Python](https://img.shields.io/badge/Python-3.x%20%7C%20NumPy%20%C2%B7%20SciPy%20%C2%B7%20Matplotlib-3776AB?style=for-the-badge&logo=python&logoColor=white)](#6-simulation-num%C3%A9rique-et-utilisation-du-d%C3%A9p%C3%B4t)

</div>

> [!NOTE]
> **Transparence IA :** Ce fichier `README.md` a été généré et mis en forme à l'aide d'une intelligence artificielle à partir du rapport final rédigé par l'équipe du Groupe 62 ainsi que des scripts, données expérimentales et visuels présents dans ce dépôt.

---

## Table des matières

1. [Contexte et présentation du projet](#1-contexte-et-pr%C3%A9sentation-du-projet)
2. [Conception mécanique et évolution des idées](#2-conception-m%C3%A9canique-et-%C3%A9volution-des-id%C3%A9es)
3. [Construction du prototype](#3-construction-du-prototype)
4. [Bilan de masse, ACV simplifiée et budget](#4-bilan-de-masse-acv-simplifi%C3%A9e-et-budget)
5. [Modélisation physique](#5-mod%C3%A9lisation-physique)
6. [Simulation numérique et utilisation du dépôt](#6-simulation-num%C3%A9rique-et-utilisation-du-d%C3%A9p%C3%B4t)
7. [Expérimentations, calibration et tests normés](#7-exp%C3%A9rimentations-calibration-et-tests-norm%C3%A9s)
8. [Résultats au concours et conclusion](#8-r%C3%A9sultats-au-concours-et-conclusion)
9. [Équipe et contexte](#9-%C3%A9quipe-et-contexte)

---

## 1. Contexte et présentation du projet

Réalisé durant 12 semaines dans le cadre du cours **LEPL1501 — Projet 1** (BAC-1 en sciences de l'ingénieur civil à l'École Polytechnique de Louvain, UCLouvain), ce projet répond à une mission concrète : **aider Saint-Nicolas à livrer 3 cadeaux dans des cheminées distinctes** de manière totalement autonome et sans aucune source d'énergie électrique.

Le principe repose sur une nacelle mécanique qui glisse uniquement sous l'effet de la gravité le long d'un câble en acier suspendu entre deux poteaux distants de $15\text{ m}$ (pour un dénivelé de $2{,}75\text{ m}$). La combinaison des **3 cheminées à desservir parmi 6** n'étant communiquée que quelques minutes avant chaque lancer, le mécanisme de largage doit être rapidement reconfigurable.

Notre prototype, baptisé **Radiacelle** (*radiateur* + *nacelle*), combine une structure entièrement découpée dans un ancien radiateur électrique récupéré, un train d'engrenages imprimé en 3D sur mesure et un déclenchement mécanique séquentiel par cure-dents calibré par simulation Python.

<details>
<summary><strong>📋 Cahier des charges complet (fonctions principales, contraintes et critères)</strong></summary>

#### Fonctions principales (FP)
| Code | Description |
| :--- | :--- |
| **FP1** | Déplacer la nacelle d'un point $A$ à un point $B$ le long d'un câble suspendu. |
| **FP2** | Larguer des cadeaux dans des cheminées placées sous la trajectoire. |

#### Critères et niveaux des FP
- **C1.1** : La distance horizontale entre les deux piliers est de **$15\text{ m}$**.
- **C1.2** : La différence de hauteur entre les deux points de fixation est de **$2{,}75\text{ m}$**.
- **C1.3** : Le câble n'est pas complètement tendu mais est considéré comme souple et inextensible.
- **C1.4** : La nacelle se déplace uniquement dans le sens de la descente.
- **C2.1** : Les cadeaux sont préchargés dans la nacelle avant le départ.
- **C2.2** : Les cadeaux doivent tomber dans 6 cheminées réparties sur le trajet (la première à $2{,}5\text{ m}$, puis espacées de $2\text{ m}$ chacune : $2{,}5\text{ m}$, $4{,}5\text{ m}$, $6{,}5\text{ m}$, $8{,}5\text{ m}$, $10{,}5\text{ m}$ et $12{,}5\text{ m}$).

#### Fonctions de contraintes (FC) et critères associés
| Code | Contrainte | Critères et niveaux |
| :--- | :--- | :--- |
| **FC3** | Pas d'énergie électrique | **C3.1** : La seule source d'énergie autorisée est l'énergie mécanique préchargée (gravité). |
| **FC4** | Système autonome | **C4.1** : Aucune assistance directe des participants durant le trajet.<br>**C4.2** : Aucune aide extérieure indirecte (corde de déclenchement, laser, etc.). |
| **FC5** | Gabarit et masse de la nacelle | **C5.1** : Encombrement maximal de $80\text{ cm}$ (longueur) $\times$ $50\text{ cm}$ (largeur) ; hauteur max $20\text{ cm}$ au-dessus du câble et $50\text{ cm}$ en dessous.<br>**C5.2** : Masse totale maximale de **$3\text{ kg}$**. |
| **FC6** | Gabarit et masse des cadeaux | **C6.1** : Les cadeaux ne doivent pas passer dans un gabarit carré de $2\text{ cm}$ de côté.<br>**C6.2** : Masse maximale de **$100\text{ g}$** par cadeau. |
| **FC7** | Propriétés du câble | **C7.1** : Câble en acier de $2\text{ mm}$ de diamètre.<br>**C7.2** : Considéré souple et non élastique.<br>**C7.3** : Le câble est fixe et ne peut pas être détaché pour installer la nacelle. |
| **FC8** | Combinaison connue tardivement | **C8** : Le dispositif doit être ajustable rapidement pour larguer dans **3 cheminées parmi les 6**, la combinaison n'étant connue que quelques minutes avant le lancer. |

</details>

---

## 2. Conception mécanique et évolution des idées

### 2.1 Choix de conception et matériaux

Dès le départ, notre équipe a fait le choix d'une conception **sobre, réparable et éco-responsable**, en privilégiant au maximum le recyclage et la réutilisation :

- **Châssis** : une plaque issue d'un ancien radiateur électrique hors d'usage — un acier suffisamment fin, léger et malléable pour être découpé, percé, plié et assemblé par visserie, tout en offrant déjà des fentes d'aération réutilisables pour suspendre les cadeaux.
- **Organes mécaniques sur mesure** : les poulies et engrenages, spécifiques à notre cinématique, ont été modélisés sur **Autodesk Fusion** et imprimés en 3D (PLA, remplissage 20 %) dans les ateliers de l'EPL.
- **Lestage** : du plomb récupéré sur les pourtours d'anciens Velux, choisi pour sa forte densité et sa malléabilité, afin d'abaisser le centre de masse et de garantir que le mobile atteigne le bout du câble avec la dynamique simulée.
- **Déclenchement et cadeaux** : petits éléments du quotidien récupérés à domicile (cure-dents, film plastique, farine, fil de fer et perles), permettant d'aboutir à un **budget total de 0 €**.

### 2.2 Évolution du concept et croquis

Ne disposant pas de toutes les modalités du règlement dès la première semaine, notre conception a suivi plusieurs itérations majeures :

1. **Idée 1 — Largage par trappes actionnées par engrenages** *(scénario avec positions des cheminées connues)* : la rotation liée au déplacement actionnait un train d'engrenages et des poussoirs libérant des trappes contenant les cadeaux.

![Figure 1 : Système de largage par trappes actionné par engrenages](images/idees/figure_1.png)

2. **Idée 2 — Largage par poussoir au contact des cheminées** *(scénario sans positions connues)* : un palpeur venait heurter physiquement chaque cheminée pour déclencher un mécanisme interne de largage.

![Figure 2 : Système de largage par poussoir grâce aux cheminées](images/idees/figure_2.png)

3. **Idée 3 — Passage à un train d'engrenages à 3 pièces et engrenage à trous** : une fois confirmé qu'il était interdit de toucher les cheminées et que leurs coordonnées seraient connues avant le lancer, nous sommes revenus à une transmission mécanique mesurant la distance parcourue sur le câble. Pour obtenir un rapport de démultiplication de **$47{,}6$** sans dépasser l'encombrement maximal, un système à deux roues s'avérait irréaliste ; nous l'avons donc conçu en **trois pièces dentées** (poulie-pignon → engrenage intermédiaire avec pignon → engrenage final à **62 trous**). En insérant simplement **3 cure-dents** dans les trous correspondant aux cheminées tirées au sort, ceux-ci viennent pousser successivement les cadeaux hors de leur support.

![Figure 3 : Système de largage par engrenage à trous actionné par poulie](images/idees/figure_3.png)

4. **Idée 4 et 4 bis — Prototype final stabilisé et lesté** : lors des essais intermédiaires, nous avons ajouté une **seconde poulie simple** pour supprimer le tangage (basculement avant/arrière sur le câble) ainsi qu'un **lest en plomb** en partie basse pour abaisser le centre de masse et stabiliser la vitesse en accord avec la simulation. Le schéma fonctionnel final distingue clairement les fonctions d'**actionnement** (contact câble/poulie motrice), de **transmission** (train d'engrenages démultiplicateur) et de **guidage** (poulies, axes boulonnés et support des cadeaux).

![Figure 4 : Système final lesté avec seconde poulie stabilisatrice](images/idees/figure_4.png)

![Figure 4 bis : Schéma fonctionnel final (actionnement, transmission, guidage)](images/idees/figure_4bis.png)

> [!TIP]
> **Évolution décisive des cadeaux :** Lors des premiers essais, les balles de jonglerie suspendues par des cordes s'entremêlaient, s'entraînaient mutuellement dans leur chute et rebondissaient hors des cheminées. Nous avons testé des ballons de baudruche remplis de farine (plus amortissants au sol), décalé les hauteurs de suspension puis remplacé les cordes par du fil de fer. La solution définitive qui a totalement éliminé les frictions et les largages simultanés a consisté à **saucissonner la farine dans du film plastique** (forme allongée et souple qui s'affaisse à l'impact sans rebondir), chaque boudin étant accroché à la structure par un **fil de fer muni d'une perle**.

### 2.3 Modélisation 3D (Autodesk Fusion) et pièces imprimées

L'ensemble du mécanisme imprimé en 3D comprend exactement **4 pièces en PLA (remplissage 20 % chacune, masse totale : 250 g)** :

| Pièce | Spécifications | Rôle mécanique | Vue de face (Fusion) | Vue de profil (Fusion) |
| :--- | :--- | :--- | :---: | :---: |
| **1. Poulie avec pignon** | Poulie $\varnothing 250\text{ mm}$ + pignon **10 dents** | Directement en contact avec le câble ; capte l'énergie de déplacement de la nacelle et la transmet au train d'engrenages. | <img src="images/pieces/impressions_3d/poulie_pignon.png" alt="Poulie avec pignon — face" width="140"> | <img src="images/pieces/impressions_3d/poulie_pignon_cote.png" alt="Poulie avec pignon — profil" width="55"> |
| **2. Poulie simple** | Poulie $\varnothing 250\text{ mm}$ sans pignon | Second point d'appui sur le câble ; stabilise le mobile et empêche son basculement d'avant en arrière. | <img src="images/pieces/impressions_3d/poulie.png" alt="Poulie simple — face" width="140"> | <img src="images/pieces/impressions_3d/poulie_cote.png" alt="Poulie simple — profil" width="42"> |
| **3. Engrenage intermédiaire avec pignon** | Roue **70 dents** + pignon **10 dents** | Transfère le mouvement de la poulie motrice vers l'engrenage final tout en assurant le premier étage de démultiplication ($\times 7$). | <img src="images/pieces/impressions_3d/engrenage_pignon.png" alt="Engrenage avec pignon — face" width="140"> | <img src="images/pieces/impressions_3d/engrenage_pignon_cote.png" alt="Engrenage avec pignon — profil" width="52"> |
| **4. Engrenage à trous** | Roue **68 dents** percée de **62 trous** | Second étage de démultiplication ($\times 6{,}8$, soit un rapport total de $7 \times 6{,}8 = \mathbf{47{,}6}$). Les **62 trous** (issus de $L / 0{,}25 = 15{,}5 / 0{,}25$) reçoivent les cure-dents et permettent de régler chaque largage au pas de **$25\text{ cm}$** le long du câble. | <img src="images/pieces/impressions_3d/engrenage_trous.png" alt="Engrenage à trous — face" width="140"> | <img src="images/pieces/impressions_3d/engrenage_trous_cote.png" alt="Engrenage à trous — profil" width="32"> |

### 2.4 Dessins techniques 2D

<details>
<summary><strong>📐 Afficher les 4 dessins techniques 2D (échelle 1/4 — vues de face, de profil et coupes)</strong></summary>

#### 1. Poulie avec pignon (1/4)
![Dessin technique 2D — Poulie avec pignon](images/pieces/dessins_techniques/poulie_pignon.jpg)

#### 2. Poulie simple (1/4)
![Dessin technique 2D — Poulie simple](images/pieces/dessins_techniques/poulie.jpg)

#### 3. Engrenage intermédiaire avec pignon (1/4)
![Dessin technique 2D — Engrenage avec pignon](images/pieces/dessins_techniques/engrenage_pignon.jpg)

#### 4. Engrenage à 62 trous (1/4)
![Dessin technique 2D — Engrenage à trous](images/pieces/dessins_techniques/engrenage_trous.jpg)

</details>

---

## 3. Construction du prototype

La fabrication de la **Radiacelle** s'est articulée autour des étapes suivantes :

1. **Impression 3D** des 4 pièces mécaniques en PLA (remplissage 20 %) à l'EPL.
2. **Récupération et mise en forme du châssis** : découpe d'une vieille plaque de radiateur électrique aux ciseaux à métaux, puis perçage des passages d'axes à la foreuse et à la perforatrice d'évier.
3. **Accessibilité au câble (critère C7.3)** : le câble ne pouvant pas être détaché, un renfort métallique a été plié avec précision afin de maintenir les engrenages alignés tout en laissant un accès dégagé pour poser facilement les poulies sur le câble.
4. **Montage à faible frottement** : fixation des poulies et engrenages par vis, rondelles et **double écrou collé** (contre-écrou), permettant de conserver un léger jeu fonctionnel et d'éviter de brider la rotation contre la tôle.
5. **Support des cadeaux** : réutilisation et agrandissement des fentes d'aération déjà présentes dans la tôle du radiateur pour y accrocher les cadeaux.
6. **Équilibrage et rigidification** : utilisation du reste de la plaque du radiateur pour répartir le poids de part et d'autre des poulies, puis solidarisation des deux flasques par un boulon supplémentaire afin d'augmenter la rigidité.
7. **Lestage en plomb** : le prototype initial étant trop léger pour parvenir jusqu'au bout du câble, des bandes de plomb récupérées sur d'anciens pourtours de Velux ont été fixées dans la partie inférieure.
8. **Confection des cadeaux** : préparation de trois boudins de farine enveloppés dans du film plastique, équipés d'un fil de fer et d'une perle d'accroche.

![Étapes de construction, pièces 3D, plaque de radiateur, lest en plomb et cadeaux](images/photos_telepherique/construction.png)

| Profil gauche (flasque lesté) | Profil droit (train d'engrenages et fentes) | Vue de face (alignement sur le câble) |
| :---: | :---: | :---: |
| <img src="images/photos_telepherique/profil_gauche.jpg" alt="Prototype — profil gauche" height="140"> | <img src="images/photos_telepherique/profil_droit.jpg" alt="Prototype — profil droit" height="140"> | <img src="images/photos_telepherique/face.jpg" alt="Prototype — vue de face" height="140"> |

---

## 4. Bilan de masse, ACV simplifiée et budget

### 4.1 Bilan de masse

Bien qu'une moitié des *catégories* de composants soit neuve (matériel déjà disponible chez les membres de l'équipe ou impression 3D fournie par l'EPL), la grande majorité de la masse (**78,6 %**) provient de matériaux réutilisés. En fin de vie, **aucun élément n'est destiné à être jeté** : 100 % du prototype est recyclable, compostable ou réutilisable.

| Élément de l'engin | Matériaux constitutifs | Masse (g) | Origine | Fin de vie |
| :--- | :--- | :---: | :---: | :---: |
| Engrenages et poulies (4 pièces) | PLA (impression 3D) | 250 | Neuf | Recyclable |
| Structure (châssis) | Acier (radiateur) | 809 | **Réutilisé** | Recyclable |
| Tige de déclenchement | Cure-dent (bois) | 1 | Neuf | Compost |
| Cadeaux — enveloppe | Film plastique | 2 | Neuf | Recyclable |
| Cadeaux — attache | Fil de fer | 2 | **Réutilisé** | Recyclable |
| Cadeaux — butée d'accroche | Perle | 1 | **Réutilisé** | Réutilisable |
| Cadeaux — contenu | Farine | 138 | Neuf | Compost |
| Poids supplémentaire (lest) | Plomb (Velux) | 627 | **Réutilisé** | Recyclable |
| **Total** | | **1 830 g (1,83 kg)** | **78,6 % réutilisé / 21,4 % neuf** | **92,3 % recyclable · 7,6 % compost · 0,1 % réutilisable · 0 % déchet** |

### 4.2 Analyse du Cycle de Vie (ACV) simplifiée

À partir des facteurs d'émission fournis dans l'annexe L du cours (impact nul attribué aux matériaux réutilisés), l'empreinte environnementale simplifiée du prototype s'établit comme suit :

| Matériaux | Masse (g) | Facteur $F$ ($\text{gCO}_2\text{eq/g}$) | Impact $I$ ($\text{gCO}_2\text{eq}$) | Facteur $F$ ($\mu\text{gSb}_{\text{eq}}\text{/g}$) | Impact ($\mu\text{gSb}_{\text{eq}}$) |
| :--- | :---: | :---: | :---: | :---: | :---: |
| Bois (cure-dent) | 1 | 0,8 | 0,8 | 3,8 | 3,8 |
| Plastique (PLA + film) | 252 | 3,7 | 932,4 | 35,9 | 9 046,8 |
| Acier (radiateur réutilisé) | 809 | 0 | 0 | 0 | 0 |
| Farine | 138 | 2,0 | 276,0 | 12,8 | 1 766,4 |
| Plomb (Velux réutilisé) | 627 | 0 | 0 | 0 | 0 |
| Fil de fer (acier) | 2 | 6,9 | 13,8 | 117,6 | 235,2 |
| Perle (plastique réutilisé) | 1 | 0 | 0 | 0 | 0 |
| **Total** | **1 830** | — | **1 223,0** | — | **11 052,2** |

Grâce à la réutilisation de l'acier du radiateur et du plomb de Velux (qui représentent à eux seuls $1\,436\text{ g}$ à impact nul), l'empreinte carbone totale reste limitée à **$1\,223\text{ gCO}_2\text{eq}$**, principalement portée par le PLA imprimé en 3D ($76{,}2\ \%$) et la farine ($22{,}6\ \%$).

### 4.3 Budget et comptabilité

- **Dépenses financières totales : 0 €.** L'ensemble du prototype a été conçu à partir de matériaux récupérés et d'objets domestiques, complétés par les 4 pièces imprimées en 3D à l'EPL.
- **Inventaire des pièces imprimées en 3D :** Nous avons imprimé 4 pièces remplies à 20 % chacune : 1 engrenage et 1 poulie avec chacun un pignon possédant 10 dents (un engrenage avec 70 dents et un autre avec 68 dents et des trous pour placer les 3 cure-dents) et 2 poulies dont une avec également un pignon de 10 dents.

---

## 5. Modélisation physique

La modélisation physique en amont nous a permis de connaître précisément la géométrie elliptique de la trajectoire, la vitesse et l'accélération de la nacelle à chaque instant, les points de largage balistiques optimaux ainsi que le numéro exact de trou où insérer chaque cure-dent sur l'engrenage final.

### 5.1 Hypothèses du modèle

1. **Câble souple et inextensible** : sa longueur totale $L = l_1 + l_2$ reste constante, ce qui contraint la nacelle sur une **ellipse** dont les deux points d'accroche sont les foyers.
2. **Frottement de l'air négligé** : la traînée aérodynamique est négligée aussi bien sur la nacelle que sur les cadeaux en chute libre.
3. **Masse ponctuelle constante** : la nacelle est assimilée à un point matériel de masse constante $m = 1{,}65\text{ kg}$ (valeur moyenne retenue pour compenser la diminution de masse lors des largages).
4. **Frottement interne linéaire** : les dissipations mécaniques (roulement des poulies sur le câble et frottements dans le train d'engrenages) sont modélisées par une force de frottement visqueux linéaire proportionnelle à la vitesse, caractérisée par le coefficient $f_d$.

### 5.2 Variables et paramètres du modèle

| Symbole | Description | Valeur (simulation) |
| :---: | :--- | :---: |
| $(x, y)$ | Repère fixe au sol ($x = 0$ au poteau de départ, $y = 0$ au sol) | $[\text{m}]$ |
| $(u, v)$ | Repère centré au milieu des attaches et orienté selon la droite les reliant | $[\text{m}]$ |
| $d$ | Distance horizontale entre les deux poteaux | $15{,}0\text{ m}$ |
| $h_1, h_2$ | Hauteurs des points d'accroche initial et final | $5{,}75\text{ m}$ et $3{,}00\text{ m}$ |
| $h$ | Dénivelé $h_2 - h_1$ (négatif en descente) | $-2{,}75\text{ m}$ |
| $f$ | Distance focale entre les deux attaches, $f = \sqrt{d^2 + h^2}$ | $\approx 15{,}250\text{ m}$ |
| $L$ | Longueur totale du câble tendu | $15{,}4\text{ m}$ |
| $a$ | Demi-grand axe de l'ellipse, $a = L / 2$ | $7{,}700\text{ m}$ |
| $b$ | Demi-petit axe de l'ellipse, $b = \sqrt{L^2 - f^2} / 2$ | $\approx 1{,}072\text{ m}$ |
| $\alpha$ | Angle d'inclinaison de la droite des attaches, $\alpha = \arctan(h/d)$ | $\approx -10{,}39^\circ$ |
| $m$ | Masse constante retenue pour la nacelle | $1{,}650\text{ kg}$ |
| $f_d$ | Coefficient de frottement dynamique linéaire interne | $0{,}6\text{ kg/s}$ |
| $g$ | Accélération de la pesanteur | $9{,}81\text{ m/s}^2$ |

*Notations : les primes ($v'$, $v''$) désignent les dérivées spatiales par rapport à $u$, et les points ($\dot{u}$, $\ddot{u}$, $\dot{v}$, $\ddot{v}$, $\dot{x}$, $\ddot{x}$, $\dot{y}$, $\ddot{y}$) les dérivées temporelles par rapport à $t$.*

### 5.3 Équations du modèle

#### Trajectoire elliptique, dérivées spatiales/temporelles et équation du mouvement dans $(u, v)$

La nacelle pend sous la droite reliant les deux attaches (branche inférieure de l'ellipse, $v \le 0$) :

$$v(u) = -\sqrt{\frac{b^2}{a^2}\left(a^2 - u^2\right)}$$

$$v'(u) = \frac{\mathrm{d}v}{\mathrm{d}u} = -\frac{b^2}{a^2}\frac{u}{v}, \qquad v''(u) = \frac{\mathrm{d}^2 v}{\mathrm{d}u^2} = -\frac{b^2}{a^2}\frac{v - u v'}{v^2}$$

$$\dot{v} = v'\dot{u}, \qquad \ddot{v} = v''\dot{u}^2 + v'\ddot{u}$$

En projetant la seconde loi de Newton le long de la tangente à l'ellipse, on obtient l'équation différentielle du mouvement selon l'axe $u$ :

$$\ddot{u} + \frac{v'v''}{1 + (v')^2}\dot{u}^2 + g \cdot \frac{\sin\alpha + v'\cos\alpha}{1 + (v')^2} + \frac{f_d}{m}\dot{u} = 0$$

#### Changement de repère $(u, v) \longrightarrow (x, y)$

Pour les positions (rotation d'angle $\alpha$ suivie d'une translation vers le milieu des attaches) :

$$x = u\cos\alpha - v\sin\alpha + \frac{d}{2}, \qquad y = u\sin\alpha + v\cos\alpha + \frac{h_1 + h_2}{2}$$

Pour les vecteurs vitesses et accélérations (rotation pure) :

```math
\begin{pmatrix} \dot{x} \\ \dot{y} \end{pmatrix} = \begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix} \begin{pmatrix} \dot{u} \\ \dot{v} \end{pmatrix}, \qquad \begin{pmatrix} \ddot{x} \\ \ddot{y} \end{pmatrix} = \begin{pmatrix} \cos\alpha & -\sin\alpha \\ \sin\alpha & \cos\alpha \end{pmatrix} \begin{pmatrix} \ddot{u} \\ \ddot{v} \end{pmatrix}
```

#### Énergies et rendement instantané

$$E_p = m g y, \qquad E_c = \frac{1}{2}m\left(\dot{x}^2 + \dot{y}^2\right), \qquad E_m = E_p + E_c$$

Le rendement énergétique instantané $\eta_i$ mesure l'efficacité de conversion entre énergie potentielle et énergie cinétique (en descente puis en remontée) :

```math
\eta_i = \begin{cases}
-\dfrac{\Delta E_c}{\Delta E_p} & \text{si } \Delta E_p < 0 \text{ (phase de descente)} \\[10pt]
-\dfrac{\Delta E_p}{\Delta E_c} & \text{si } \Delta E_p > 0 \text{ et } \Delta E_c \neq 0 \text{ (phase de remontée)} \\[10pt]
0 & \text{sinon}
\end{cases}
```

#### Balistique du cadeau et repérage des cure-dents

Un cadeau largué à la position $(x_0, y_0)$ avec la vitesse initiale $(\dot{x}_0, \dot{y}_0)$ décrit une parabole de chute libre jusqu'au sommet d'une cheminée de hauteur $y_{\text{chem}}$ :

$$x_{\text{cadeau}}(t) = x_0 + \dot{x}_0 t, \qquad y_{\text{cadeau}}(t) = y_0 + \dot{y}_0 t - \frac{1}{2} g t^2$$

$$t_{\text{chute}} = \frac{\dot{y}_0 + \sqrt{\dot{y}_0^2 + 2g\left(y_0 - y_{\text{chem}}\right)}}{g}, \qquad x_{\text{imp}} = x_0 + \dot{x}_0 t_{\text{chute}}$$

Une fois l'instant de largage $(x_l, y_l)$ déterminé, la longueur de câble déroulée depuis l'attache de départ $(0, h_1)$ donne directement le numéro de trou sur l'engrenage (espacement de $0{,}25\text{ m}$ par trou) :

$$l_1 = \sqrt{x_l^2 + (y_l - h_1)^2}, \qquad n_{\text{cure-dent}} = \frac{l_1}{0{,}25}$$

---

## 6. Simulation numérique et utilisation du dépôt

### 6.1 Architecture du dépôt

Le code source complet est disponible directement à la racine du dépôt :

| Fichier / Dossier | Rôle |
| :--- | :--- |
| [`simulation.py`](simulation.py) | Simulation physique complète : initialisation, intégration numérique d'Euler, changement de repère, calcul balistique des points de largage et des numéros de cure-dents, génération des 6 graphiques théoriques dans `graphs/`. |
| [`donnees_reelles.py`](donnees_reelles.py) | Module d'importation et de traitement des mesures expérimentales issues du pointage vidéo *Tracker* (lecture CSV, lissage de Savitzky-Golay, projection inverse vers l'axe $u$, dérivées numériques, calcul des énergies et du rendement). |
| [`comparaison.py`](comparaison.py) | Script principal de confrontation théorie/expérience : importe `simulation.py`, charge [`data/26-11-18-positions.csv`](data/26-11-18-positions.csv), superpose les courbes expérimentales sur les 6 figures, lisse le rendement réel par moyenne glissante et affiche les rendements moyens simulé et réel. |
| [`requirements.txt`](requirements.txt) | Liste des dépendances Python (`numpy`, `scipy`, `matplotlib`, `pillow`, etc.). |
| [`data/26-11-18-positions.csv`](data/26-11-18-positions.csv) | Relevé expérimental *Tracker* principal (utilisé par `comparaison.py`). |
| [`data/26-11-10-positions.csv`](data/26-11-10-positions.csv) | Relevé expérimental *Tracker* d'un essai antérieur. |
| `graphs/` | 6 graphiques haute résolution (300 DPI) générés par les scripts. |
| `images/` | Logo, croquis d'évolution, rendus 3D Fusion, dessins techniques 2D, photos du prototype et résultats des tests normés. |

### 6.2 Fonctionnement de l'algorithme

La chaîne de calcul suit 4 étapes principales :

1. **Initialisation** ([`simulation.py`](simulation.py)) : définition des constantes physiques et géométriques ($m$, $f_d$, $d$, $h_1$, $h_2$, $L$, coordonnées des 6 cheminées de hauteurs décroissantes de $1{,}00\text{ m}$ à $0{,}80\text{ m}$), précalcul de $a^2$ et $b^2$, et initialisation au repos à l'attache de départ $(-f/2, 0)$ avec un pas de temps très fin $\Delta t = 10^{-4}\text{ s}$ garantissant la précision de l'intégration et de la détection balistique.
2. **Intégration numérique (méthode d'Euler)** ([`simulation.py`](simulation.py)) : à chaque pas de temps, le script évalue $v$, $v'$ et $v''$ sur l'ellipse, calcule l'accélération $\ddot{u}$ (gravité, courbure du câble et frottement dynamique), puis met à jour $\dot{u}$ et $u$. La boucle s'interrompt automatiquement dès que la nacelle atteint l'arrivée ($u > f/2$) ou repart en arrière ($\dot{u} < 0$). Les tableaux sont tronqués à la durée réelle du trajet ($\approx 4{,}00\text{ s}$), puis convertis dans le repère au sol $(x, y)$.
3. **Détection des points de largage** ([`simulation.py`](simulation.py)) : pour chaque cheminée, le script calcule l'abscisse d'impact balistique $x_{\text{imp}}$ à chaque instant simulé et détecte le changement de signe de l'écart $x_{\text{imp}} - x_{\text{chem}}$. Il conserve l'instant le plus proche, calcule $l_1$ et affiche en console le numéro de trou de cure-dent correspondant ($l_1 / 0{,}25$).
4. **Confrontation aux mesures *Tracker*** ([`donnees_reelles.py`](donnees_reelles.py) & [`comparaison.py`](comparaison.py)) : les positions $(t, x, y)$ exportées en CSV depuis *Tracker* sont filtrées par un **filtre de Savitzky-Golay** (fenêtre de 11 points, polynôme d'ordre 3) pour limiter le bruit avant dérivation numérique (`np.gradient`). Les courbes réelles sont ensuite superposées aux courbes simulées sur les 6 graphiques, avec un lissage par moyenne glissante (fenêtre de 9 points) pour le rendement expérimental.

### 6.3 Installation et exécution

```bash
# 1. Cloner le dépôt
git clone https://github.com/gilles-mnr/Radiacelle-P1.git
cd Radiacelle-P1

# 2. (Optionnel) Créer et activer un environnement virtuel
python -m venv venv
# Sous Windows (PowerShell) :
.\venv\Scripts\Activate.ps1
# Sous macOS / Linux :
# source venv/bin/activate

# 3. Installer les dépendances
pip install -r requirements.txt

# 4. Lancer uniquement la simulation théorique (affiche les trous des cure-dents et sauvegarde les 6 graphiques)
python simulation.py

# 5. Lancer la comparaison simulation vs mesures réelles Tracker (met à jour graphs/ et affiche les rendements moyens)
python comparaison.py
```

---

## 7. Expérimentations, calibration et tests normés

### 7.1 Calibration du modèle par pointage vidéo (*Tracker*)

Des essais en conditions de concours ont été filmés puis analysés image par image dans **Tracker** afin de confronter la trajectoire, les énergies, la cinématique et le rendement réels aux prédictions du modèle.

#### Trajectoire et précision des points de largage

![Comparaison de la trajectoire elliptique simulée et mesurée, avec points de largage et trajectoires balistiques des cadeaux](graphs/Trajectoire.png)

La trajectoire expérimentale concorde remarquablement bien avec l'ellipse simulée. L'ajout du lest en plomb a notamment permis d'ajuster la dynamique réelle du mobile pour qu'elle corresponde à nos estimations théoriques. Le tableau ci-dessous compare les positions de cure-dents prédites par [`simulation.py`](simulation.py) aux réglages retenus expérimentalement (écart-type de seulement **$\sigma = 0{,}42$ trou**) :

| Cheminée | Position $(x, y)$ | Instant de largage $t_l$ | Distance $l_1$ | Trou simulé ($l_1 / 0{,}25$) | Trou réel retenu |
| :---: | :---: | :---: | :---: | :---: | :---: |
| **1** | $(2{,}5\text{ m},\; 1{,}00\text{ m})$ | $0{,}474\text{ s}$ | $0{,}80\text{ m}$ | $3{,}20 \approx 3$ | **3** |
| **2** | $(4{,}5\text{ m},\; 0{,}96\text{ m})$ | $0{,}891\text{ s}$ | $2{,}12\text{ m}$ | $8{,}49 \approx 8$ | **8** |
| **3** | $(6{,}5\text{ m},\; 0{,}92\text{ m})$ | $1{,}332\text{ s}$ | $3{,}89\text{ m}$ | $15{,}54 \approx 16$ | **16** |
| **4** | $(8{,}5\text{ m},\; 0{,}88\text{ m})$ | $1{,}780\text{ s}$ | $5{,}88\text{ m}$ | $23{,}52 \approx 24$ | **24** |
| **5** | $(10{,}5\text{ m},\; 0{,}84\text{ m})$ | $2{,}234\text{ s}$ | $7{,}99\text{ m}$ | $31{,}97 \approx 32$ | **32** |
| **6** | $(12{,}5\text{ m},\; 0{,}80\text{ m})$ | $2{,}698\text{ s}$ | $10{,}15\text{ m}$ | $40{,}59 \approx 41$ | **40** |

#### Évolution des énergies

![Comparaison des énergies potentielle, cinétique et mécanique (simulation vs réel)](graphs/%C3%89nergie.png)

- **Énergie potentielle ($E_p$)** : les courbes théorique et réelle suivent fidèlement la même tendance tout au long du trajet filmé.
- **Énergie cinétique ($E_c$)** : l'ordre de grandeur est bien reproduit, avec de légères oscillations expérimentales liées aux imprécisions de pointage dans *Tracker* amplifiées par la dérivation numérique.
- **Énergie mécanique ($E_m$)** : la décroissance progressive traduit la dissipation par frottements internes ; les légers écarts résiduels entre théorie et expérience reflètent la variabilité des frottements mécaniques réels de la nacelle et l'hypothèse de masse constante.

#### Rendement énergétique instantané

![Comparaison du rendement énergétique instantané simulé et mesuré](graphs/Rendement.png)

Sur l'intervalle physique valide $[0, 1]$, le script [`comparaison.py`](comparaison.py) donne un **rendement moyen identique de $0{,}48$** en simulation comme en expérience. L'analyse de la courbe met en évidence plusieurs points :

- **Valeurs expérimentales hors de $[0, 1]$** : notre rendement devrait théoriquement se situer entre $0$ et $1$, puisque le système n'est pas censé « créer » d'énergie. Cette incohérence s'explique par le fait que *Tracker*, en effectuant une dérivée approximative point par point à partir des images enregistrées, produit des valeurs très extrapolées et parfois aberrantes par rapport aux prédictions.
- **Asymptote vers $\pm 3{,}25\text{ s}$** : ce phénomène s'explique dans le rapport par la définition du rendement comme l'opposé du rapport de l'énergie cinétique sur l'énergie potentielle ; lorsque la nacelle atteint le point le plus bas de sa trajectoire, son énergie potentielle est considérée comme nulle, ce qui fait tendre le rendement vers l'infini et crée cette asymptote.
- **Retour croissant après l'asymptote** : le retour vers des valeurs croissantes positives est dû à l'inversion de la formule lors de la remontée afin de retomber sur des valeurs cohérentes et d'éviter que le graphique ne dégénère dans les valeurs négatives.

<details>
<summary><strong>📈 Afficher les 3 graphiques cinématiques complémentaires (vitesse, accélération et axe u)</strong></summary>

#### Normes de la vitesse et de l'accélération totales
![Vitesse et accélération totales (simulation vs réel)](graphs/Cin%C3%A9matique.png)

#### Composantes de vitesse $(v_x, v_y)$ en fonction de $x$
![Composantes horizontale et verticale de la vitesse en fonction de x](graphs/Vitesse%20%28x%2C%20y%29.png)

#### Cinématique le long de l'axe incliné $u$
![Position, vitesse et accélération selon l'axe u (simulation vs réel)](graphs/Cin%C3%A9matique%20de%20l%27axe%20u.png)

</details>

### 7.2 Résultats des tests normés et analyse critique

Pour évaluer la **précision** et la **répétabilité** de notre mécanisme de largage, nous avons effectué **5 lancers consécutifs** dans des conditions strictement identiques (même position de cure-dent, même cadeau de $0{,}1\text{ kg}$, même protocole de départ) :

- **Masse du mobile lors des tests normés** : $1{,}046\text{ kg}$ (masse du cadeau : $0{,}1\text{ kg}$).
- **Cible visée** : centre de la cheminée de test placé à $x_{\text{ref}} = 5{,}00\text{ m}$ (et non $4{,}50\text{ m}$).
- **Positions d'atterrissage mesurées** : $4{,}45\text{ m}$, $4{,}80\text{ m}$, $4{,}90\text{ m}$, $4{,}95\text{ m}$ et $5{,}20\text{ m}$.

![Répartition des 5 points d'atterrissage lors des tests normés](images/experimentations/tests_normes.png)

#### Indicateurs statistiques

- **Erreur quadratique moyenne (RMSE) par rapport à la cible ($x_{\text{ref}} = 5{,}00\text{ m}$)** :

$$\text{RMSE} = \sqrt{\frac{\sum_{i=1}^{n}\left(x_i - x_{\text{ref}}\right)^2}{n}} = 0{,}281\text{ m}$$

- **Position moyenne et écart-type des essais pour un échantillon** :

$$x_{\text{moy}} = \frac{1}{n}\sum_{i=1}^{n} x_i = 4{,}86\text{ m}, \qquad \sigma = \sqrt{\sum_{i=1}^{n}\frac{\left(x_i - x_{\text{moy}}\right)^2}{n}} = 0{,}272\text{ m}$$

**Analyse critique :** Les premiers essais présentaient une dispersion liée à la difficulté de lâcher le mobile exactement depuis le même point de départ. Une fois ce repère initial maîtrisé, les lancers sont devenus très reproductibles, confirmant qu'un simple calibrage fin de la position des cure-dents suffisait à centrer les impacts sur les cheminées visées.

---

## 8. Résultats au concours et conclusion

### 8.1 Performances au concours

*Barème officiel : **Cheminée = 5 pts** · **Toit = 2 pts** · **Jardin = 1 pt**.*

| Étape du concours | Résultats des lancers | Score | Classement / Qualification |
| :--- | :--- | :---: | :--- |
| **1ᵉʳ tour** | 1 cheminée, 1 toit, 1 jardin | **8 pts** | Qualification dans le **top 16** (demi-finale) |
| **2ᵉ tour (demi-finale)** | 1 cheminée, 2 toits | **9 pts** | Qualification dans le **top 4** (finale) |
| **3ᵉ tour (finale — 2 lancers)** | Lancer 1 : 2 cheminées, 1 hors-jeu (10 pts)<br>Lancer 2 : 1 cheminée, 2 toits (9 pts) | **19 pts** | **Triple égalité à la 1ʳᵉ place → 3ᵉ place finale** *(départage au nombre de cheminées)* |

Atteindre le podium en triple égalité pour la première place avec un prototype entièrement issu du recyclage et d'objets du quotidien — pour un **budget total de 0 €** — constitue notre plus grande fierté.

### 8.2 Analyse critique et perspectives d'amélioration

- **Difficultés majeures rencontrées** : viser précisément les cheminées et surtout **empêcher les cadeaux de s'entraîner mutuellement** lors du premier largage. Ce problème nous a accompagnés jusqu'à la dernière semaine avant d'être définitivement résolu grâce aux boudins de farine en film plastique suspendus par fil de fer et perle.
- **Progrès décisifs** : le **lestage en plomb** a fiabilisé l'ensemble du trajet jusqu'au poteau d'arrivée, nous permettant de concentrer tous nos efforts sur le largage. La refonte des cadeaux a ensuite supprimé les rebonds et les largages simultanés.
- **Pistes d'amélioration si c'était à refaire** :
  - Augmenter le nombre de trous sur l'engrenage principal (pas plus fin que $25\text{ cm}$) afin d'affiner encore la précision du réglage de largage.
  - Ajouter un habillage décoratif léger mettant davantage en valeur le thème de Saint-Nicolas.

> *« À chaque problème, sa solution. »*

---

## 9. Équipe et contexte

- **Cours** : LEPL1501 — Projet 1 (*Une nacelle pour Saint-Nicolas*)
- **Institution** : École Polytechnique de Louvain (EPL), UCLouvain — Année académique 2026–2027
- **Groupe 62** : Camille Boreux · Mathias Deconinck · Joséphine Gengler · Loïc Hoebeke · Gilles Meunier · Violette Offergeld
- **Encadrement** : Renaud Ronsse, Sandra Soares Frazao, Charles Pecheur *(titulaires)* · Pierre-Louis Neel *(tuteur)*
