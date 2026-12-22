import pandas as pd 
import matplotlib as plt

# read de CSV file
red = pd.read_csv('data/winequality-red.csv', sep = ';')
white = pd.read_csv('data/winequality-white.csv', sep = ';')

# data characterization
print('Number of variables: ', len(red.columns.values))

print('Number of red wine samples: ', len(red))
print('Number of white wine samples: ', len(white))

print('Number of missing values in red wine samples: ', red.isnull().sum().sum())
print('Number of missing values in white wine samples: ', white.isnull().sum().sum())

# fazer feature selection com as variáveis

# Criar um algoritmo para detectar outliers, 'Outlier detection algorithms could be used to detect the few excellent poor wines'
    # dar ao modelo os inputs e o output para descobrir o que distingue um bom vinho de um mau
    # pedir ao algoritmo para adivinhar a nota do vinho apenas olhando para a composição química
    # comparar e avaliar a nota prevista e a real, e usar métricas de erro ou precisão