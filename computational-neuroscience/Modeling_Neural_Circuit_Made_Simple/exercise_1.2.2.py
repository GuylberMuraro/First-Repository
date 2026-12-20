import matplotlib.pyplot as plt
import numpy as np

# Equação do sistema exponencia integra dispara
def EIF(V, I0):
    dVdt = (-(V - El) + D*np.exp((V - Vt) / D) + I0) / tau
    return dVdt

def euler(x,f,dt, *param):
    xx = x.copy()
    N = len(x)
    for i in range(1,N):
        xx[i] = xx[i-1] + f(xx[i-1], *param)*dt
    return xx

def euler_modificado(x,f,dt,I0,Vth,Vre):
    xx = x.copy()
    N = len(x)
    for i in range(1,N):
        xx[i] = xx[i-1] + f(xx[i-1], I0)*dt

        #-----------------------------------
        if xx[i] >= Vth:
            xx[i] = Vre
        #-----------------------------------
    return xx

def spikes_counter(V_time, Vt):
    spike = (V_time[:-1] < Vt) & (V_time[1:] >= Vt)
    return np.sum(spike)

#----------------------------------------------------------------------------------------------
#Parâmetros do sistema

tau = 15
El = -72
Vth = 5
Vre = -75
Vt = -55
D = 2

# Equação cálculada para o I0

Ith = Vt - El - D

I0_1 = Ith - 1 # não dispara
I0_2 = Ith + 1 # dispara

V = np.linspace(-58,-52, 1000)

V_time = np.zeros(20000)
V_time[0] = El

# Aplicando o método de euler para gerar um gráfico temporal da potência

dt = 0.01
V_time_euler_1 = euler_modificado(V_time, EIF, dt, I0_1, Vth, Vre)
V_time_euler_2 = euler_modificado(V_time, EIF, dt, I0_2, Vth, Vre)

time_max = len(V_time_euler_1)
time_list = np.arange(0,time_max) * dt

# -----------------------------------------------------------------------

# Criando o vetor com os valores da corrente injetada para aumentar o número de spikes
N = 100
I0_vector = np.linspace(Ith - 1, Ith + 15,N) # Eixo X

V_test_spikes = []
for i in I0_vector:
    V_time_euler_r = euler_modificado(V_time, EIF, dt, i, Vth, Vre)
    V_test_spikes.append(V_time_euler_r)

r_vector = [] # eixo Y
for j in V_test_spikes:
    num_spike = spikes_counter(j, Vt)
    r = num_spike / (time_max*dt/1000)
    r_vector.append(r)

print(len(r_vector))


# Gráfico da linha de fase
fig, ax = plt.subplots(2,2, figsize=(12,5))

# Gráfico do potencial no tempo

ax[0,0].plot(time_list, V_time_euler_1)
ax[0,0].set_title("Potencial no Tempo com I < Ith")
ax[0,0].axhline(-55, color='red')
ax[0,0].grid(True)
ax[0,0].set_xlabel('t')
ax[0,0].set_ylabel('V')

ax[0,1].plot(time_list, V_time_euler_2)
ax[0,1].set_title("Potencial no Tempo com I > Ith")
ax[0,1].axhline(-55, color='red')
ax[0,1].grid(True)
ax[0,1].set_xlabel('t')
ax[0,1].set_ylabel('V')

ax[1,0].plot(I0_vector,r_vector)
ax[1,0].grid(True)
ax[1,0].set_xlabel('I_0 [mV]')
ax[1,0].set_ylabel('r [Hz]')

ax[1,1].axis('off')

plt.tight_layout()
plt.show()