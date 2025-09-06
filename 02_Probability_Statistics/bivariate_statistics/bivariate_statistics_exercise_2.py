import numpy as np
import matplotlib.pyplot as plt

T = [k for k in range(1, 6)]
C = [0.4, 0.18, 0.12, 0.08, 0.07]

print(np.corrcoef(T, C, bias=True)[0,1])