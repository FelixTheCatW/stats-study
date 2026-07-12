import numpy as np
import time

n = 1_000_000_00
feature = np.random.rand(n) > 0.5
p1, p0 = 0.5, 0.1

# --- Python-цикл с предварительным выделением ---
probs_py = np.empty(n, dtype=float)  # заранее выделяем массив
start = time.time()

for i, f in enumerate(feature):
    probs_py[i] = p1 if f else p0
print("Python loop:", time.time() - start)


# --- NumPy ---
start = time.time()
probs_np = np.where(feature, p1, p0)
print("NumPy where:", time.time() - start)
