# диаграмма размаха, "ящик с усами" или боксплот

import matplotlib.pyplot as plt
import pandas as pd
import numpy as np

df = pd.read_csv('brent_m_2008_2023.csv')
print(df['month_year'][:5])

fig, ax = plt.subplots(figsize=(7, 5))

ax.boxplot(df[['high', 'low']],
           tick_labels=['high', 'low'])

ax.yaxis.grid(True)

plt.show()
