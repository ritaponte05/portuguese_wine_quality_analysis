import pandas as pd 
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sbs
import sys; print(sys.executable)

# read de CSV file
red = pd.read_csv('data/winequality-red.csv', sep = ';')
white = pd.read_csv('data/winequality-white.csv', sep = ';')

# plot preparation

# data characterization
def characteristics():
    print('Number of variables: ', len(red.columns.values))
    print()

    print('Number of red wine samples: ', len(red))
    print('Number of white wine samples: ', len(white))
    print()

    print('Number of missing values in red wine samples: ', red.isnull().sum().sum())
    print('Number of missing values in white wine samples: ', white.isnull().sum().sum())
    print()

    print(f'Red wine lowest rating: {red.quality.min()}\nRed wine highest rating: {red.quality.max()}' )
    print()

    print(f'White wine lowest rating: {white.quality.min()}\nWhite wine highest rating: {white.quality.max()}' )


# data aggregation
def aggregate(df, data, key):
    pass

# data visualisation
def histogram():
    pass

def scatter(x, y, title, xlabel, ylabel):
    fig, ax = plt.subplots()
    ax.scatter(x, y)

    plt.title(title)
    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    return plt.show()

def main():
    characteristics()
    scatter(red['residual sugar'], red['quality'], 'Residual sugar vs Rating',
    'Residual sugar content', 'Quality (1 to 10)')

main()

# 

# fazer feature selection com as variáveis

# Criar um algoritmo para detectar outliers, 'Outlier detection algorithms could be used to detect the few excellent poor wines'
    # dar ao modelo os inputs e o output para descobrir o que distingue um bom vinho de um mau
    # pedir ao algoritmo para adivinhar a nota do vinho apenas olhando para a composição química
    # comparar e avaliar a nota prevista e a real, e usar métricas de erro ou precisão