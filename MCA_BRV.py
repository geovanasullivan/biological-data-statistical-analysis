import pandas as pd
import prince
import matplotlib.pyplot as plt
import numpy as np

df = pd.read_csv('acm_brvv.csv')

df["viral_load"] = df["viral_load"].replace("Negative", np.nan)
df_mca = df[['range_age','diarrhea','BRV','viral_load', 'season']]

mca = prince.MCA(
    n_components=2,
    n_iter=10,
    copy=True,
    check_input=True,
    engine="sklearn",
    random_state=42
)

mca = mca.fit(df_mca)
eig = mca.eigenvalues_
total_inertia = (13 - 5) / 5
perc_total = eig / total_inertia * 100
print(perc_total)

coords = mca.column_coordinates(df_mca)
print(coords)

groups = {
    "Viral load": ["viral_load__High", "viral_load__Medium",
                    "viral_load__Low"],
    "Diarrheal status": ["diarrhea__Diarrhea", "diarrhea__Non-diarrheal"],
    "Range age": ["range_age__0-7", "range_age__8-14",
              "range_age__15-30", "range_age__> 30"],
    "BRV status": ["BRV__Positive", "BRV__Negative"],
    "Season collection": ['season__Dry', 'season__Rainy']
}

colors = {
    "Viral load": "red",
    "Diarrheal status": "green",
    "Range age": "blue",
    "BRV status": "purple",
    "Season collection": "orange"
}

perc = eig / eig.sum() * 100
plt.figure(figsize=(8, 8))

prefix_to_group = {
    "viral_load": "Viral load",
    "diarrhea": "Diarrheal status",
    "range_age": "Range age",
    "BRV": "BRV status",
    "season": "Season collection"
}

def label_color(label):
    prefix = label.split("__")[0]
    group = prefix_to_group.get(prefix)
    return colors.get(group, "black")

for group, cats in groups.items():
    subset = coords.loc[cats]
    plt.scatter(
        subset[0],
        subset[1],
        color=colors[group],
        label=group,
        s=60
    )

def clean_label(label):
    return label.split("__")[-1]

for label, (x, y) in coords.iterrows():
    plt.text(
        x,
        y + 0.05,
        clean_label(label),
        fontsize=9,
        color=label_color(label),
        ha='center',
        va='bottom'
    )

plt.axhline(0, linestyle='--', linewidth=0.8, color='gray', alpha=0.8)
plt.axvline(0, linestyle='--', linewidth=0.8, color='gray', alpha=0.8)

plt.legend(fontsize=8, frameon=False)
plt.xlabel(f"Dimension 1 ({perc_total[0]:.1f}%)")
plt.ylabel(f"Dimension 2 ({perc_total[1]:.1f}%)")
plt.title("Multiple Correspondence Analysis - MCA")
plt.tight_layout()
plt.savefig(
    "MCA_brvv_high_quality.pdf",
    bbox_inches="tight"
)
plt.show()