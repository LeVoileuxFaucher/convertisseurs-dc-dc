# Convertisseurs DC-DC — SEPIC, Buck, Flyback, Buck-Boost

> Dimensionnement et simulation de convertisseurs à découpage en Python : calcul des composants réactifs, formes d'ondes et réponse temporelle.
>
> *Sizing and simulation of switching converters in Python: reactive component design, waveforms and time-domain response.*

![Python](https://img.shields.io/badge/Python-3.x-3776AB)
![NumPy](https://img.shields.io/badge/NumPy-Matplotlib-013243)
![Statut](https://img.shields.io/badge/statut-projet_de_cours-lightgrey)

---

## Aperçu / Overview

**FR** — Quatre scripts indépendants issus d'un projet de cours d'électronique de puissance. Ils couvrent la chaîne complète d'un convertisseur : choix du point de fonctionnement et des composants (SEPIC), puis vérification du comportement par simulation numérique moyenne (Buck, Flyback) et tracé des formes d'ondes d'un hacheur Buck-Boost.

**EN** — Four standalone scripts from a power electronics course project. They cover a converter's full design chain: operating point and component selection (SEPIC), then behaviour verification through averaged numerical simulation (Buck, Flyback) and waveform plotting for a Buck-Boost chopper.

## Scripts

| Fichier | Convertisseur | Rôle |
|---|---|---|
| `dimensionnement_sepic.py` | SEPIC | Calcule le rapport cyclique, les inductances `L1`/`L2`, le condensateur de couplage et le condensateur de sortie pour 24 V → 14,9 V à 0,3 A, 100 kHz |
| `simulation_buck.py` | Buck | Simulation temporelle pas-à-pas (50 ns) de 24 V → 12 V, `D` = 0,5, `L` = 330 µH, `C` = 100 µF, charge 20 Ω |
| `simulation_flyback.py` | Flyback | Modèle moyen simplifié 24 V → 14,9 V, `L1` = `L2` = 330 µH, `Cout` = 47 µF |
| `formes_ondes_buck_boost.py` | Buck-Boost | Tracé sur deux périodes de `IL`, `ISw`, `VSw` et `VC` pour `α` = 20 %, avec allure exponentielle de la tension de sortie |

## Dimensionnement SEPIC / SEPIC design

| Paramètre | Valeur |
|---|---|
| Tension d'entrée `Vin` | 24 V |
| Tension de sortie `Vout` | 14,9 V |
| Courant de sortie `Iout` | 0,3 A |
| Fréquence de découpage `fs` | 100 kHz |
| Rendement estimé `η` | 0,90 |
| Ondulation de courant `ΔIL` | 20 % de `Iin` |
| Ondulation de sortie `ΔVout` | 0,1 V |

Le rapport cyclique découle de `D = Vout / (Vin + Vout)`, puis les inductances sont dimensionnées à partir de `L1 = Vin · D / (fs · ΔIL)` avec `L2 = L1`.

## Installation / Usage

```bash
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt

python dimensionnement_sepic.py
python simulation_buck.py
python simulation_flyback.py
python formes_ondes_buck_boost.py
```

Chaque script ouvre ses figures avec Matplotlib ; aucun fichier n'est écrit sur le disque.

## Hypothèses / Assumptions

- Modèles **moyennés** : les commutations ne sont pas simulées à l'échelle de la porte, seulement l'état moyen sur une période.
- Composants idéaux (pas de pertes ohmiques dans les enroulements, pas de capacité parasite).
- Conduction continue supposée pour le Buck et le Flyback.
- Le SEPIC est traité en régime permanent ; la dynamique n'est pas étudiée.
- Résultats **pédagogiques**, non validés contre une simulation SPICE ou une mesure sur banc.

## Limites / Limitations

- Pas de boucle de régulation : les simulations sont en boucle ouverte à rapport cyclique fixe.
- Pas de modèle thermique ni de saturation magnétique.
- Les paramètres sont codés en dur en tête de chaque script ; les modifier pour explorer un autre point de fonctionnement.

## Ce que j'ai appris / What I learned

- Relier un cahier des charges (tensions, courant, ondulations) à des valeurs de composants réels.
- Écrire une simulation temporelle stable : choix du pas de temps relativement à `fs`.
- Reconnaître les formes d'ondes caractéristiques de chaque topologie et les relier aux équations.
- Documenter des hypothèses de modèle pour que les résultats restent interprétables.

## Crédits / Credits

- **Auteur** : Tristan Faucher, Université de Sherbrooke.
- Travaux de cours en électronique de puissance publiés à des fins de portfolio.
- Ces scripts étaient auparavant mélangés avec une étude de ligne de transport ; celle-ci se trouve maintenant dans [`ligne-transport-230kv`](https://github.com/LeVoileuxFaucher/ligne-transport-230kv).

## Licence / License

© Tristan Faucher. Tous droits réservés. Code publié à titre de démonstration.
