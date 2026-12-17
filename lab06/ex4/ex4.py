import matplotlib.pyplot as plt
import numpy as np

def f(t):
    return np.sin(2*np.pi*t*3)

n = 20
d = 6
t = np.linspace(0, 1, n, endpoint=False)
x = f(t)
y = np.roll(x, d)


x_fft = np.fft.fft(x, n)
y_fft = np.fft.fft(y, n)

recovered_d1 = np.real(np.fft.ifft(x_fft.conj() * y_fft))
recovered_d2 = np.real(np.fft.ifft(y_fft/x_fft))
print(recovered_d1)
print(recovered_d2)
