import numpy as np
import matplotlib.pyplot as plt

# =====================================================
# Spécifications
# =====================================================

Vin = 24.0          # V
Vout = 14.9         # V
Iout = 0.3          # A

eta = 0.9           # rendement estimé

# Ondulations admissibles
dIL_ratio = 0.20    # 20 %
dVout = 0.1         # V

# Fréquence de découpage
fs = 100e3          # 100 kHz

# =====================================================
# Calcul du point de fonctionnement
# =====================================================

D = Vout / (Vin + Vout)

Pin = Vout * Iout / eta
Iin = Pin / Vin

Rload = Vout / Iout

# =====================================================
# Dimensionnement des inductances
# =====================================================

dIL = dIL_ratio * Iin

L1 = Vin * D / (fs * dIL)
L2 = L1

# =====================================================
# Condensateur de couplage
# =====================================================

dVc = 0.2

Csepic = Iout * D / (fs * dVc)

# =====================================================
# Condensateur de sortie
# =====================================================

Cout = Iout * D / (fs * dVout)

# =====================================================
# Affichage
# =====================================================

print("===== RESULTATS =====")
print(f"Duty cycle = {D:.4f} ({100*D:.1f} %)")
print(f"Frequence = {fs/1000:.0f} kHz")
print()
print(f"L1 = {L1*1e6:.1f} uH")
print(f"L2 = {L2*1e6:.1f} uH")
print(f"Csepic = {Csepic*1e6:.1f} uF")
print(f"Cout = {Cout*1e6:.1f} uF")
print(f"Rload = {Rload:.1f} ohm")

# =====================================================
# Simulation simplifiée (modèle moyen)
# =====================================================

tmax = 5e-3
dt = 1e-7

N = int(tmax/dt)

t = np.arange(N)*dt

iL1 = np.zeros(N)
iL2 = np.zeros(N)
vC = np.zeros(N)

for k in range(N-1):

    diL1 = (Vin - (1-D)*vC[k]) / L1
    diL2 = (D*vC[k] - vC[k]) / L2

    dvC = ((1-D)*iL1[k] - Iout) / Cout

    iL1[k+1] = iL1[k] + diL1*dt
    iL2[k+1] = iL2[k] + diL2*dt
    vC[k+1] = vC[k] + dvC*dt

plt.figure(figsize=(8,4))
plt.plot(t*1000, vC)
plt.grid(True)
plt.xlabel("Temps (ms)")
plt.ylabel("Vout (V)")
plt.title("Réponse simplifiée du convertisseur SEPIC")
plt.show()