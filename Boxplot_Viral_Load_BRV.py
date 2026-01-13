import matplotlib.pyplot as plt
import seaborn as sns
import pandas as pd

df = pd.read_csv('carga_viral_brv.csv')

df['Cg/G de Fezes'] = (
    df['Cg/G de Fezes']
    .astype(str)
    .str.replace(',', '.', regex=False)
)

df['Cg/G de Fezes'] = pd.to_numeric(
    df['Cg/G de Fezes'],
    errors='coerce'
)

cores_dict = {
    'Estado da amostra': {'Diarrhea': '#4E79A7', 'Non-diarrheal': '#4E79A7'},
    'Período': {'Dry': '#F28E2B', 'Rainy': '#F28E2B'},
    'Idade': {'0-7': '#B07AA1', '8-14': '#B07AA1', '15-30': '#B07AA1', '> 30': '#B07AA1'}
}
ordem_idade = ['0-7', '8-14', '15-30', '> 30']

fig, axs = plt.subplots(1, 3, figsize=(8.48, 4))
plt.subplots_adjust(wspace=0.35)

variaveis = ['Estado da amostra', 'Período', 'Idade']
titulos = ['A. Diarrheal status', 'B. Collection season', 'C. Age group (days)']

for i, (var, titulo) in enumerate(zip(variaveis, titulos)):
    ax = axs[i]

    order = ordem_idade if var == 'Idade' else None
    palette = cores_dict[var]

    sns.boxplot(
        data=df,
        x=var,
        y='Cg/G de Fezes',
        hue=var,
        ax=ax,
        order=order,
        palette=palette,
        width=0.6,
        fliersize=0,
        boxprops=dict(edgecolor='black', linewidth=1.0),
        medianprops=dict(color='black', linewidth=1.0),
        whiskerprops=dict(color='black', linewidth=1.0),
        capprops=dict(color='black', linewidth=1.0),
        legend=False
    )

    sns.stripplot(
        data=df,
        x=var,
        y='Cg/G de Fezes',
        hue=var,
        ax=ax,
        order=order,
        palette=palette,
        size=4,
        alpha=0.5,
        jitter=0.25,
        edgecolor='black',
        linewidth=0.4,
        legend=False
    )

    ax.set_yscale('log')
    ax.set_ylim(1, 1e10)
    ax.set_ylabel('BRV viral load (Gc/g)')
    ax.set_xlabel('')
    ax.set_title(titulo, fontsize=10)
    ax.set_ylabel('BRV viral load (Gc/g)' if i == 0 else '')
    ax.tick_params(axis='x', labelsize=8)
    ax.tick_params(axis='y', labelsize=8)

plt.savefig(
    'Figure2_BRV_Boxplots_FINAL.pdf',
    bbox_inches='tight'
)
plt.show()
