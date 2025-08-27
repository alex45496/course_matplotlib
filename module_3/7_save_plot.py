# Сохранение рисунка в файл - plt.savefig()

import matplotlib.pyplot as plt

a = {'x': [2, 4, 8, 12, 15, 20, 25],
     'y': [0, 5, 4, 11, 12, 10, 9]
     }

plt.plot(a['x'], a['y'])

plt.savefig('my_plot.png')
plt.savefig('my_plot.jpg', bbox_inches='tight', dpi=200)
plt.savefig('my_plot.pdf')

# bbox_inches='tight' - применяется для того, чтобы убрать лишние пустые границы по бокам рисунка
# dpi                 - управляют качеством рисунка
