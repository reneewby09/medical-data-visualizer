import os
import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load data
DATA_PATH = os.path.join(os.path.dirname(__file__), 'medical_examination.csv')
df = pd.read_csv(DATA_PATH)

# Add overweight column
bmi = df['weight'] / ((df['height'] / 100) ** 2)
df['overweight'] = (bmi > 25).astype(int)

# Normalize data: 0 is good, 1 is bad
for col in ['cholesterol', 'gluc']:
    df[col] = (df[col] > 1).astype(int)


def draw_cat_plot():
    # Create DataFrame for cat plot using `pd.melt`
    df_cat = pd.melt(
        df,
        id_vars=['cardio'],
        value_vars=['cholesterol', 'gluc', 'smoke', 'alco', 'active', 'overweight']
    )

    # Group and reformat the data to split it by cardio
    df_cat = (
        df_cat.value_counts()
        .rename_axis(['cardio', 'variable', 'value'])
        .reset_index(name='total')
    )

    # Draw the catplot with seaborn
    g = sns.catplot(
        x='variable',
        y='total',
        hue='value',
        col='cardio',
        data=df_cat,
        kind='bar',
        height=5,
        aspect=1,
    )

    fig = g.fig
    fig.tight_layout()
    return fig


def draw_heat_map():
    # Clean the data
    df_heat = df[(df['ap_lo'] <= df['ap_hi'])]
    df_heat = df_heat[(df_heat['height'] >= df_heat['height'].quantile(0.025))]
    df_heat = df_heat[(df_heat['height'] <= df_heat['height'].quantile(0.975))]
    df_heat = df_heat[(df_heat['weight'] >= df_heat['weight'].quantile(0.025))]
    df_heat = df_heat[(df_heat['weight'] <= df_heat['weight'].quantile(0.975))]

    # Calculate correlation matrix
    corr = df_heat.corr()

    # Generate a mask for the upper triangle
    mask = np.triu(np.ones_like(corr, dtype=bool))

    # Set up the matplotlib figure
    fig, ax = plt.subplots(figsize=(12, 10))

    # Draw the heatmap using seaborn
    sns.heatmap(
        corr,
        mask=mask,
        annot=True,
        fmt='.1f',
        cmap='coolwarm',
        center=0,
        square=True,
        linewidths=.5,
        cbar_kws={'shrink': 0.5},
        ax=ax,
    )
    ax.set_title('Correlation Matrix')
    fig.tight_layout()
    return fig
