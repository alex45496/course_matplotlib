import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

x = np.linspace(0, 10, 5)  # [0. 2.5 5. 7.5 10.]
y1 = x**2
y2 = x**3
y3 = x**0.5
y4 = np.sin(x**2)

plt.subplot(2, 2, 1)
plt.plot(x, y1, 'r')
plt.grid()
plt.title('y1')

plt.subplot(2, 2, 2)
plt.plot(x, y2, 'g')
plt.grid()
plt.title('y2')

plt.subplot(2, 2, 3)
plt.plot(x, y3, 'y')
plt.grid()
plt.title('y3')

plt.subplot(2, 2, 4)
plt.plot(x, y4, 'c')
plt.grid()
plt.title('y4')

# Добавить общий заголовок
plt.suptitle('Графики')

# Устранить эффект наложения данных графиков
plt.tight_layout()

plt.show()
