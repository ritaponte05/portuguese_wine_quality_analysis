import pandas as pd 
import matplotlib as pyplot 

# defines collumns
variaveis = ['fixed acidity','volatile acidity','citric acid','residual sugar','chlorides',
'free sulfur dioxide','total sulfur dioxide','density','pH','sulphates','alcohol','quality']

# read de CSV file
red = pd.read_csv('data/winequality-red.csv')
white = pd.read_csv('data/winequality-white.csv')

red.head()