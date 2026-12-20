import numpy as np
import matplotlib.pyplot as plt
import pandas as pd

def transicao_estado(lista, referencia, direcao='both'):
    '''Algoritmo que retorna a contagem de quantas transições ocorrem
       em uma lista ou vetor fornecido.'''
    arr = np.asarray(lista)  # faz questão de tornar tudo array
    
    transicao_subida = (lista[:-1] < referencia) & (lista[1:] >= referencia)
    transicao_descida = (lista[:-1] > referencia) & (lista[1:] <= referencia)

    if direcao == 'up':
        qtd_transicao = np.sum(transicao_subida)

    if direcao == 'down':
        qtd_transicao = np.sum(transicao_descida)

    if direcao == 'both':
        qtd_transicao = np.sum(transicao_subida | transicao_descida)

    else:
        raise ValueError("O parâmetro 'direcao' deve ser: 'subida', 'descida' ou 'ambas'.")

    return qtd_transicao