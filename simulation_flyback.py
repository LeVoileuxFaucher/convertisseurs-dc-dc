import numpy as np
import matplotlib.pyplot as plt

# Paramètres
Vin = 24.0
Vref = 14.9
Iout = 0.3

R = Vref / Iout

fs = 100e3
D = Vref/(Vin+Vref)

L1 = 330e-6
L2 = 330e-6
Cout = 47e-6

# Temps
dt = 1e-7
Tsim = 0.1

N = int(Tsim/dt)
t = np.arange(N)*dt

# Variables
iL1 = np.zeros(N)
iL2 = np.zeros(N)
Vout = np.zeros(N)

for k in range(N-1):

    # modèle moyen simplifié
    VL1 = Vin - (1-D)*(Vin+Vout[k])
    VL2 = D*(Vin+Vout[k]) - Vout[k]

    iL1[k+1] = iL1[k] + VL1/L1*dt
    iL2[k+1] = iL2[k] + VL2/L2*dt

    Iload = Vout[k]/R

    Icap = (1-D)*(iL1[k] + iL2[k]) - Iload

    Vout[k+1] = Vout[k] + Icap/Cout*dt

plt.figure(figsize=(10,5))
plt.plot(t*1000,Vout)
plt.grid(True)
plt.xlabel("Temps (ms)")
plt.ylabel("Vout (V)")
plt.title("Tension de sortie")
plt.show()

print(f"Duty cycle = {100*D:.2f}%")