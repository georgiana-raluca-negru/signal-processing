import matplotlib.pyplot as plt
import numpy as np 


x =np.random.rand(100)

fig, axs = plt.subplots(ncols=2, nrows=2, figsize=(10,12))

for i, ax in enumerate(axs.flat):
    ax.plot(x)
    ax.set_title(f"Iteratia {i}, N = {len(x)}")
    ax.set_xlabel("Esantioane")
    ax.set_ylabel("Amplitudine")
    x = np.convolve(x,x)

plt.tight_layout()
plt.savefig("convolution.pdf")
plt.show()

# ========================================================================

t = np.linspace(0, 1, 100)
x = np.zeros(100)
x[40:60] = 1


fig, axs = plt.subplots(ncols=2, nrows=2, figsize=(10,12))

for i, ax in enumerate(axs.flat):
    ax.plot(x)
    ax.set_title(f"Iteratia {i}, N = {len(x)}")
    ax.set_xlabel("Esantioane")
    ax.set_ylabel("Amplitudine")
    x = np.convolve(x,x)

plt.tight_layout()
plt.savefig("block_convolution.pdf")
plt.show()

