import numpy as np
import matplotlib.pyplot as plt
import pandas as pd


#Funções Integradores

def Euler(x,f,dt, *param):
   '''Pró: Útil para usar como algo prático e rápido
      Contra: injeta pseudo-energia no sistema'''
   #Como usar pra uma dimensão
   xx = x.copy()
   N = len(x)
   for i in range(1,N):
      xx[i] = xx[i-1] + f(xx[i-1], *param)*dt

    #Como usar pra duas ou mais dimensões
   return xx

def RK4():
    '''Pró: Útil para usar com precisão e passo adaptativo
       Contra: difícil de se lembrar como se monta '''
    #Como usar pra uma dimensão

    #Como usar pra duas dimensões ou mais
    return

def EulerCromer():
    '''Pró: Útil para usar com precisão e sendo simplético
       Contra: ainda não sei'''
    #Como usar pra uma dimensão

    #Como usar pra duas dimensões ou mais
    return

def Verlet():
    '''Pró: Útil para usar com precisão e sendo simplético
       Contra: Passo adaptativo da problema'''
    #Como usar pra uma dimensão

    #Como usar pra duas dimensões ou mais
    return
