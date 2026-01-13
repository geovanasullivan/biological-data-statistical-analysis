import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import mannwhitneyu

df = pd.read_csv('carga_viral_brv.csv')

grupo1 = df[df['Estado da amostra'] == 'Diarrhea']['Cg/G de Fezes']
grupo2 = df[df['Estado da amostra'] == 'Non-diarrheal']['Cg/G de Fezes']
print(grupo1)
print(grupo2)

#teste de mann whitney
stat, p = mannwhitneyu(grupo1, grupo2, alternative='two-sided')

print('Resultado do teste de Mann-Whitney:')
print(f'Estatística U = {stat:.4f}')
print(f'Valor de P = {p:.5f}')
if p <= 0.05:
    print('Diferença significamente estatística p < 0.05')
else:
    print('Não há diferença significamente estatística p > 0.05')

grupo3 = df[df['Período'] == 'Dry']['Cg/G de Fezes']
grupo4 = df[df['Período'] == 'Rainy']['Cg/G de Fezes']
print(grupo3)
print(grupo4)

stat, p = mannwhitneyu(grupo3, grupo4, alternative='two-sided')

print('Resultado do Mann-Whitney:')
print(f'Estatística U = {stat:.4f}')
print(f'Valor de P = {p:.5f}')
if p <= 0.05:
    print('Diferença significativa p > 0.05')
else:
    print('Não há diferença significativa p > 0.05')