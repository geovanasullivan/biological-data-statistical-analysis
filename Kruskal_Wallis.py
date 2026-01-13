import pandas as pd
from scipy.stats import kruskal
import scikit_posthocs as sp


df = pd.read_csv('carga_viral_brv.csv')

df['Idade'] = df['Idade'].astype(str)

grouped_data = [group['Cg/G de Fezes'].values for name, group in df.groupby('Idade')]

H_stat, p_value = kruskal(*grouped_data)

print(f"Kruskal-Wallis H = {H_stat:.2f}, p = {p_value:.4f}")

## teste posthoc
posthoc = sp.posthoc_dunn(df, val_col='Cg/G de Fezes', group_col='Idade', p_adjust='bonferroni')

print(posthoc)