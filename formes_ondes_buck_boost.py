import numpy as np
import matplotlib.pyplot as plt

# --- Paramètres du circuit (basés sur la question 3) ---
E = 24.0  # Tension d'entrée (V)
alpha = 0.2  # Rapport cyclique (20%)
T = 1.0  # Période normalisée (1 T)
R = 2.0  # Résistance (Ohms)
C = 150e-6  # Condensateur (F)

# Valeurs moyennes et amplitudes
I_L_moy = 3.75  # Courant moyen dans l'inductance (A)
delta_IL = 1.6  # Ondulation crête-crête du courant (A)
I_L_min = I_L_moy - (delta_IL / 2)
I_L_max = I_L_moy + (delta_IL / 2)

V_C_moy = -6.0  # Tension moyenne de sortie (V)
V_Sw_off = E - V_C_moy  # Tension aux bornes de l'interrupteur ouvert (30V)

# --- Création de l'axe du temps ---
points_par_periode = 1000
t = np.linspace(0, 2 * T, 2 * points_par_periode)

# --- Initialisation des tableaux de signaux ---
I_L = np.zeros_like(t)
I_Sw = np.zeros_like(t)
V_Sw = np.zeros_like(t)
V_C = np.zeros_like(t)

# Constantes de temps pour l'exponentielle de V_C
# Pendant l'état 1 (Sw fermé) : décharge dans R (tau_1 = R*C)
# Pendant l'état 2 (Sw ouvert) : charge/transfert par l'inductance (on approxime avec la même dynamique locale)
tau = R * C * 100000  # Facteur d'échelle adapté pour l'affichage visuel de la période normalisée

# Valeurs min et max de V_C pour l'allure exponentielle
V_C_min = V_C_moy * 1.02  # Légèrement moins négatif
V_C_max = V_C_moy * 0.98  # Légèrement plus négatif (en valeur absolue)

# --- Génération des formes d'ondes ---
for i, temps in enumerate(t):
    t_mod = temps % T

    # Interrupteur FERMÉ (de 0 à alpha*T)
    if t_mod < (alpha * T):
        # I_L monte linéairement
        I_L[i] = I_L_min + (delta_IL / (alpha * T)) * t_mod
        I_Sw[i] = I_L[i]
        V_Sw[i] = 0.0

        # V_C : Décharge exponentielle vers 0
        progress = t_mod / (alpha * T)
        V_C[i] = V_C_min + (V_C_max - V_C_min) * (1 - np.exp(-3 * progress))

    # Interrupteur OUVERT (de alpha*T à T)
    else:
        t_sub = t_mod - alpha * T
        duration = (1 - alpha) * T
        # I_L descend linéairement
        I_L[i] = I_L_max - (delta_IL / duration) * t_sub
        I_Sw[i] = 0.0
        V_Sw[i] = V_Sw_off

        # V_C : Charge exponentielle vers le pic négatif
        progress = t_sub / duration
        V_C[i] = V_C_max + (V_C_min - V_C_max) * (1 - np.exp(-3 * progress))

# --- Configuration de l'affichage (4 graphiques) ---
fig, axs = plt.subplots(4, 1, figsize=(10, 12), sharex=True)
fig.suptitle("Formes d'ondes d'un hacheur Buck-Boost (α = 20%) - Avec exponentielle", fontsize=16)

# a) Courant I_L
axs[0].plot(t, I_L, color='blue', linewidth=2)
axs[0].set_ylabel('$I_L$ (A)', fontsize=12)
axs[0].set_title('a) Courant dans l\'inductance (Linéaire)', loc='left')
axs[0].set_ylim(0, 5)

# b) Courant I_Sw
axs[1].plot(t, I_Sw, color='red', linewidth=2)
axs[1].set_ylabel('$I_{Sw}$ (A)', fontsize=12)
axs[1].set_title('b) Courant dans l\'interrupteur', loc='left')
axs[1].set_ylim(0, 5)

# c) Tension V_Sw
axs[2].plot(t, V_Sw, color='green', linewidth=2)
axs[2].set_ylabel('$V_{Sw}$ (V)', fontsize=12)
axs[2].set_title('c) Tension aux bornes de l\'interrupteur', loc='left')
axs[2].set_ylim(-5, 35)

# d) Tension V_C (Exponentielle)

axs[3].plot(t, V_C, color='purple', linewidth=2)
axs[3].set_ylabel('$V_C$ (V)', fontsize=12)
axs[3].set_title('d) Tension de sortie $V_C$ (Allure exponentielle / RC)', loc='left')
axs[3].set_xlabel('Temps (Normalisé en périodes $T$)', fontsize=12)

# Formatage esthétique
for ax in axs:
    ax.grid(True, which='both', linestyle='--', linewidth=0.7)
    for period in range(3):
        ax.axvline(period * T, color='black', linestyle=':', linewidth=1)
        if period < 2:
            ax.axvline(period * T + alpha * T, color='black', linestyle=':', linewidth=1)

plt.tight_layout()
plt.subplots_adjust(top=0.92)
plt.show()