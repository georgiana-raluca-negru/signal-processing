import matplotlib.pyplot as plt
import numpy as np

def rect(size=200):
    return np.ones(size)


def hanning(size=200):
    n = np.arange(size)
    return 0.5*(1- np.cos(2*np.pi*n / (size)))
    

def sine(t, f=100, A=1, phi=0):
    return A*np.sin(2*np.pi*f*t + phi)


Nw = 200
pad = 50
N_total = Nw + 2*pad
fs = 2000
t = np.arange(N_total)/fs
signal = sine(t)

w_rect = np.pad(rect(Nw), (pad, pad), mode = "constant")
w_hanning = np.pad(hanning(Nw), (pad, pad), mode = "constant")

filtered_rect = signal * w_rect
filtered_hanning = signal * w_hanning

fig, axs  = plt.subplots(2, 1, figsize=(10, 6))

for ax in axs.flat:
    ax.plot(t, signal, color="lightgray", linewidth=1)
    ax.set_xlabel("Time [s]")
    ax.set_ylabel("Amplitude")
    ax.grid(True, alpha=0.3)

axs[0].plot(t, filtered_rect)
axs[0].set_title(f"Fereastra dreptunghiulara ($N_w = {Nw}$, {N_total} esantioane)")
axs[0].plot(t, w_rect, "--", color="tab:orange", alpha=0.8)

axs[1].plot(t, filtered_hanning)
axs[1].set_title(f"Fereastra hanning ($N_w = {Nw}$, {N_total} esantioane)")
axs[1].plot(t, w_hanning, "--", color="tab:orange", alpha=0.8)


plt.tight_layout()
plt.savefig("lab06/ex5/windows.pdf")
plt.show()






