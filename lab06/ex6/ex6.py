import matplotlib.pyplot as plt
import numpy as np
import scipy.signal

def conv(signal,w):
    return np.convolve(signal, np.ones(w), 'valid') / w

def low_pass(signal,fs, w):
    freqs = np.fft.rfftfreq(n = len(signal), d = 1/fs)
    spectrum = np.fft.rfft(signal)
    spectrum[freqs > w] = 0

    return np.fft.irfft(spectrum, n= len(signal))

x = np.genfromtxt("lab05/Train.csv", delimiter=',', skip_header=1, usecols = 2)
signal = x[0:24*3]
t = np.arange(len(signal))

# o data pe ora
fs = 1/3600
w_sizes = [5, 9, 13, 17]

fig, axs = plt.subplots(nrows=2, ncols=2, figsize=(10,12))

for w, ax in zip(w_sizes, axs.flat):
    ax.set_xlabel("Time [h]")
    ax.set_ylabel("Amplitude")
    ax.grid(True, alpha=0.3)
    ax.set_title(f"Convolutie cu fereastra w ={w}")
    ax.plot(t, signal, color="lightgray", linewidth=1)
    filtered = conv(signal, w)
    t_conv = np.arange(len(filtered)) + w // 2
    ax.plot(t_conv, filtered)

plt.tight_layout()
plt.savefig("lab06/ex6/conv.pdf")
plt.show()

# =====================================================================

fc = 1/(4*3600)
f_nyquist = fs/2
Wn = fc/f_nyquist
order = 5

plt.figure(figsize=(10, 5))
plt.plot(t, signal, color="lightgray", linewidth=1.2)
plt.plot(t, low_pass(signal,fs, fc))
plt.xlabel("Time [h]")
plt.ylabel("Amplitude")
plt.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("lab06/ex6/filters.pdf")
plt.show()

# =========================================================================

rp = 5

b_butter, a_butter = butter_filter = scipy.signal.butter(N=order, Wn=Wn)
b_cheby, a_cheby = cheby_filter = scipy.signal.cheby1(N=order, rp=rp, Wn=Wn)

filtered_butter = scipy.signal.filtfilt(b_butter, a_butter, signal)
filtered_cheby = scipy.signal.filtfilt(b_cheby, a_cheby, signal)

signals = [filtered_butter, filtered_cheby]
titles = ["Butterworth", "Chebyshev"]

fig, axs = plt.subplots(nrows=1, ncols=2, figsize=(10,12))

for s, title, ax in zip(signals, titles, axs.flat):
    ax.set_xlabel("Time [h]")
    ax.set_ylabel("Amplitude")
    ax.grid(True, alpha=0.3)
    ax.set_title(f"Filtrare cu filtru {title}")
    ax.plot(t, signal, color="lightgray", linewidth=1)
    ax.plot(t, s)
    

plt.tight_layout()
plt.savefig("lab06/ex6/butter_cheby.pdf")
plt.show()

# ================================================================================


orders = [2, 5, 8]

fig, axs = plt.subplots(nrows=1, ncols=2, figsize=(12, 5))

axs[0].plot(t, signal, color="lightgray", linewidth=1)

for n in orders:
    b_butter, a_butter = scipy.signal.butter(N=n, Wn=Wn)
    s = scipy.signal.filtfilt(b_butter, a_butter, signal)
    axs[0].plot(t, s, label=f"N = {n}")

axs[0].set_title("Butterworth cu ordin diferit")
axs[0].set_xlabel("Time [h]")
axs[0].set_ylabel("Amplitude")
axs[0].grid(True, alpha=0.3)
axs[0].legend()

axs[1].plot(t, signal, color="lightgray", linewidth=1)

for n in orders:
    b_cheby, a_cheby = scipy.signal.cheby1(N=n, rp=rp, Wn=Wn)
    s = scipy.signal.filtfilt(b_cheby, a_cheby, signal)
    axs[1].plot(t, s, label=f"N = {n}")

axs[1].set_title(f"Chebyshev (rp={rp}) cu ordin diferit")
axs[1].set_xlabel("Time [h]")
axs[1].set_ylabel("Amplitude")
axs[1].grid(True, alpha=0.3)
axs[1].legend()

plt.tight_layout()
plt.savefig("lab06/ex6/orders.pdf")
plt.show()

# =========================================================================
rp_values = [0.5, 2, 5, 15]

fig, axs = plt.subplots(nrows=2, ncols=2, figsize=(10, 8))

for r, ax in zip(rp_values, axs.flat):
    b_cheby, a_cheby = scipy.signal.cheby1(N=order, rp=r, Wn=Wn)
    s = scipy.signal.filtfilt(b_cheby, a_cheby, signal)

    ax.plot(t, signal, color="lightgray", linewidth=1)
    ax.plot(t, s)
    ax.set_xlabel("Time [h]")
    ax.set_ylabel("Amplitude")
    ax.set_title(f"N={order}, rp={r} dB")
    ax.grid(True, alpha=0.3)

plt.tight_layout()
plt.savefig("lab06/ex6/cheby_rp.pdf")
plt.show()



