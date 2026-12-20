import numpy as np
import matplotlib.pyplot as plt

#Funções e domínios teste
f = lambda x: x**3 + 5*x
g = lambda x: x*0.2
h = lambda x: np.cos(x*2)

XX = np.linspace(0,5, 100)
YY = np.arange(0,5, 0.05)

# Plotar gráficos estilo temporais (modelo 1)

fig, (ax1, ax2) = plt.subplots(2,1, figsize=(12,6))

ax1.plot(XX,g(XX), color='red')
ax1.axhline(0, color='black')
ax1.axvline(0, color='black')
ax1.set_title('Title')
ax1.set_xlabel('name')
ax1.set_ylabel('other name')
ax1.grid(True)

ax2.plot(YY,f(YY), color='blue')
ax2.axhline(0, color='black')
ax2.axvline(0, color='black')
ax2.set_title('Title')
ax2.set_xlabel('name')
ax2.set_ylabel('other name')
ax2.grid(True)

plt.tight_layout()
plt.show()

# # Plotar gráficos estilo temporais (modelo 1)

fig, ax = plt.subplots(1,3, figsize=(12,5))

ax[0].plot(XX,g(XX), color='red')
ax[1].plot(YY,f(YY), color='blue')

ax[3].axis('off') # quando queremos ocultar do plot um gráfico em desuso

plt.tight_layout()
plt.show()