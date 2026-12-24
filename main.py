import pandas as pd 
import matplotlib as plt
import seaborn as sbs

# read de CSV file
red = pd.read_csv('data/winequality-red.csv', sep = ';')
white = pd.read_csv('data/winequality-white.csv', sep = ';')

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

    print(f'Red wine lowest rating: {red.quality.min()}\n Red wine highest rating: {red.quality.max()}' )
    print(f'White wine lowest rating: {white.quality.min()}\n White wine highest rating: {white.quality.max()}' )

# data visualisation
def histogram():
    pass

# separating wine ratings into diferent groups (there are only values between 3 and 8)
'''
bins = [3, 4, 5, 6, 7, 8]
group_names = ['three', 'four', 'five', 'six', 'seven', 'eight']

rquality_categories = pd.cut(red.quality, bins, labels = group_names)

'''
def main():
    pass

main()

# 

# fazer feature selection com as variáveis

# Criar um algoritmo para detectar outliers, 'Outlier detection algorithms could be used to detect the few excellent poor wines'
    # dar ao modelo os inputs e o output para descobrir o que distingue um bom vinho de um mau
    # pedir ao algoritmo para adivinhar a nota do vinho apenas olhando para a composição química
    # comparar e avaliar a nota prevista e a real, e usar métricas de erro ou precisão