import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-3,3,30)
y = np.linspace(-3,3,30)
X,Y = np.meshgrid(x,y)

dxdt = -2*np.cos(X) - np.cos(Y)
dydt = -2*np.cos(Y) - np.cos(X)

plt.streamplot(x,y,dxdt,dydt)
plt.grid()
plt.show()
