import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from pandas import crosstab
from scipy.stats import chi2_contingency

df = pd.read_csv('estatisticas_bovinos.csv')

# sintomas
tabela_contingencia = pd.crosstab(df['Fezes'], df['Positivas BRV'])
print("Tabela de Contingência:")
print(tabela_contingencia)

chi2, p, dof, expected = chi2_contingency(tabela_contingencia)

print("\nResultados do Teste Qui-Quadrado:")
print(f"Valor do Qui-Quadrado: {chi2:.4f}")
print(f"Valor de p: {p:.4f}")
print(f"Graus de liberdade: {dof}")
print("\nValores esperados sob a hipótese nula:")
print(expected)

alpha = 0.05
print("\nInterpretação:")
if p <= alpha:
    print("Há uma associação estatisticamente significativa entre o tipo de fezes e o resultado positivo para BRV (p ≤ 0.05).")
else:
    print("Não há evidência suficiente para afirmar que há associação entre o tipo de fezes e o resultado positivo para BRV (p > 0.05).")


# dry ou rainy
tabela_periodo = pd.crosstab(df['Período'], df['Positivas BRV'])
print('\nTabela de Contigencia (Período):')
print(tabela_periodo)

chi2, p, dof, expected = chi2_contingency(tabela_periodo)

print('\nResultados do Teste Qui-Quadrado (Período):')
print(f'Valor do Qui-Quadrado: {chi2:.4f}')
print(f'Valor de p: {p:.10f}')
print(f'Graus de liberdade: {dof}')
print('Valores esperados sob a hipótese nula:')
print(expected)

alpha = 0.05
print('\nInterpretação:')
if p <= alpha:
    print('Há associação significativa p < 0.05')
else:
    print('Não há associação significativa p > 0.05')

# idade
ordem_idades = ['0-7', '8-14', '15-30', '> 30']

df['Idade'] = pd.Categorical(df['Idade'], categories=ordem_idades, ordered=True)
tabela_idade = pd.crosstab(df['Idade'],df['Positivas BRV'])
print('\nTabela de Contigencia (Idade):')
print(tabela_idade)

chi2, p, dof, expected =  chi2_contingency(tabela_idade)

print('\nResultados do Qui-Quadrado (Idade):')
print(f'Valor do Qui-Quadrado: {chi2:.4f}')
print(f'Valor de p: {p:.10f}')
print(f'Graus de liberdade: {dof}')
print('Valores esperados sob a hipótese nula:')
print(expected)

alpha = 0.05
print('\nInterpretação')
if p <= alpha:
    print('Há associação significativa p < 0.05')
else:
    print('Não há associação significativa p > 0.05')
