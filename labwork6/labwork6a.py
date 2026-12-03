from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-5, 5, 500)
y = 2 * x + np.sin(x) ** 2 + 3

plt.plot(x, y)
plt.grid(True)
plt.title("hello, po!")
plt.xlabel("x")
plt.ylabel("y")
plt.savefig(Path(__file__).resolve().parent / "po.pdf")
plt.show()
