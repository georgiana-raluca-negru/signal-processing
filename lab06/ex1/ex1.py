import matplotlib.pyplot as plt
import numpy as np

t = np.linspace(start=-3, stop=3, num=200)
fs = [1, 1.5, 2, 4]
B = 1

fig, axs = plt.subplots(nrows=2, ncols=2)

for i, ax in enumerate(axs.flat):
    Fs = fs[i]
    Ts = 1/Fs
    s = np.arange(-3, 3, step=Ts)
        
    # reconstructed = s*np.sinc()
    ax.stem(s, np.sinc(B*s)**2)
    ax.plot(t, np.sinc(B*t)**2, label="Original")
    ax.set_xlim(-3, 3)
    ax.set_title(f"Fs = {i} Hz")
    ax.set_xlabel("t[s]")
    ax.set_ylabel("Amplitudine")

plt.tight_layout()
plt.savefig("sinc.pdf")
plt.show()