import numpy as np

N = 4
p = np.random.randint(0, 8, N+1)
q = np.random.randint(0, 8, N+1)

size = 2*N + 1

# pentru inmultire am nevoie sa fie si p si q in dimensiunea 2*N+1
fft_p = np.fft.fft(p, n = size)
fft_q = np.fft.fft(q, n = size)
fft_r = fft_p * fft_q
r = np.round((np.fft.ifft(fft_r).real)).astype(int)
print("fft: ", r)

r = np.convolve(p, q)
print("Convolutie: ", r)