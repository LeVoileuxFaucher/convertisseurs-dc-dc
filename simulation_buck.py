import numpy as np
import matplotlib.pyplot as plt

# =========================
# Paramètres
# =========================
Vin = 24
Vout_ref = 12

fs = 100e3
T = 1/fs
D = 0.5

L = 330e-6
C = 100e-6

Rload = 20  # 0.6 A

dt = 50e-9
t_end = 50e-3

N = int(t_end/dt)

t = np.arange(N)*dt

iL = np.zeros(N)
vout = np.zeros(N)

i = 0
v = 0

# =========================
# Simulation
# =========================
for k in range(N-1):

    phase = (t[k] % T) / T

    if phase < D:
        # switch ON
        di = (Vin - v)/L * dt
    else:
        # switch OFF
        di = (-v)/L * dt

    i += di

    if i < 0:
        i = 0

    # courant charge
    Iload = v / Rload

    dv = (i - Iload)/C * dt
    v += dv

    if v < 0:
        v = 0

    iL[k+1] = i
    vout[k+1] = v

# =========================
# Résultats
# =========================
print("Vout final:", vout[-1], "V")

plt.figure(figsize=(10,6))

plt.subplot(2,1,1)
plt.plot(t*1000, vout)
plt.title("Buck 24V → 12V")
plt.ylabel("Vout (V)")
plt.grid()

plt.subplot(2,1,2)
plt.plot(t*1000, iL)
plt.ylabel("IL (A)")
plt.xlabel("Temps (ms)")
plt.grid()

plt.tight_layout()
plt.show()