import numpy as np
import matplotlib.pyplot as plt

def f(t):
    return np.floor(t)

X = np.arange(0, 8.4, 0.01)
Y = f(X)

plt.title("Partie entière entre 0,5 et 8,3", fontsize=18)
plt.xlabel("x", fontsize=12)
plt.ylabel("f(x)", fontsize=12)


plt.grid(True, linestyle="--", alpha=0.7)

# Plot the floor function with a step-like style, indicating left-hand discontinuity
for i in range(0, 9):
    plt.hlines(i, i, i + 1, colors="red", lw=2)  # Horizontal lines for the floor function
    plt.scatter([i + 1], [i], color="red", edgecolor="black", zorder=5)  # Open circle at discontinuity

plt.step(X, Y, color="red", where="post", label="f(x) = floor(x)")


for i in range(0, 9):
    x_fill = np.linspace(i, i+1, 500)
    y_fill = f(x_fill)
    plt.fill_between(x_fill, y_fill, step="pre", color=f"C{i%10}", alpha=0.4, label=f"Area at f(x) = {i}" if i == 0 else None)


plt.xticks(range(0, 9))
plt.yticks(range(0, 9))

plt.savefig('squares_plot.png', dpi=300) # saving the file into my cwd
plt.show()