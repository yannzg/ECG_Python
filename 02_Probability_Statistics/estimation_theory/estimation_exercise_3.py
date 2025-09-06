# Bienaymé-Tchebychec vs Théorème Central Limite

import numpy as np
import matplotlib.pyplot as plt
import scipy.special as sp

alpha = np.linspace(0.00001,1,100000)
plt.plot(alpha, 1/(20*np.sqrt(alpha)), 'k--', label = "Bienaymé-Tchebychec")
plt.plot(alpha, sp.ndtri(1 - alpha/2)/20, label = "Théorème Central Limite")
plt.legend()
plt.show()

