import numpy as np
import matplotlib.pyplot as plt
import csv 

x = np.genfromtxt('lab05/Train.csv', delimiter=',', skip_header=1, usecols = 2)

n = len(x) # numarul total de esantioane

plt.plot(range(0, 26), x[0:26])
plt.show()

fs = 1 / 3600 # in Hz, impart la numarul de secunde pe ora

X = np.fft.fft(x)
X_abs = np.abs(X/n)
X_abs = X_abs[:n//2]
X_abs[0] = 0
t = fs*np.linspace(0, n//2, n//2)/n

plt.plot(t, X_abs)
plt.xlabel("Frecveta (Hz)")
plt.xlim(0, 0.00003)
plt.yscale("log")
plt.ylabel("Amplitudine")
plt.savefig("lab05/fourier_components.pdf")
plt.show()

# ==============================================================================

# iau indicii corespunzatori frecventelor celor mai mari
top_4 = np.argsort(X_abs, descending=True)[:4]

for i in top_4:
    f = t[i] # frecventa, in Hz, cicli/secunda
    T_s = 1/f
    T_h = 1/f/3600
    T_d = 1/f/3600/24

    print(f"- {f} Hz, {T_s} secunde, {T_h} ore, {T_d} zile")

# T = 1/f => f = 1/T, T = o zi => 24 *60*60 = 86400 secunde => 1/86400 Hz (24 ore)
# 1/12*60*60 = 1/43200 Hz (12 ore)
# 1/30*24*60*20 Hz (o luna)
# 1/365*60*60

# ===================================================================================

t = range(6096, 6096+24*30+1)
plt.plot(t, x[t])
plt.xlabel("Esantioane")
plt.ylabel("Nr masini")
plt.title("O luna de trafic, incepand cu esantionul 6096")
plt.savefig("lab05/one_month.pdf")
plt.show()

# ===================================================================================
freqs = np.fft.fftfreq(n, d=1/fs)

# o frecventa mai rapida de o zi, sa pastram repetarea zilnica, saptamanala, lunara, anuala etc

f_max = 2.0e-5
X[ np.abs(freqs) > f_max] = 0

# pentru ifft am nevoie sa ma inapoi tot spectrul 
x_filtered = np.fft.ifft(X)

plt.plot(t, x[t], label="Semnal normal")
plt.plot(t, x_filtered[t], label="Semnal filtrat", color="orange", linewidth=2)
plt.title("Semnal filtrat, o luna")
plt.xlabel("Ore")
plt.ylabel("Nr masini")
plt.legend()
plt.savefig("lab05/filtered_signal.pdf")
plt.show()





