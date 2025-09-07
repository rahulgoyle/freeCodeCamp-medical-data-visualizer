import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import numpy as np

# 1
df = pd.read_csv('medical_examination.csv')
# print(df.head(30))

# 2
df['overweight'] = df.apply(lambda x: 1 if x['weight']/((x['height']/100)**2)>25 else 0, axis=1)
# print(df)

# 3
df['cholesterol'] = df['cholesterol'].apply(lambda x:1 if x>1 else 0)
df['gluc'] = df['gluc'].apply(lambda x:1 if x>1 else 0)
# print(df[['cholesterol', 'gluc']].head(30))
# df_cat = pd.melt(df, id_vars=['cardio'], value_vars= ['active', 'alco', 'cholesterol', 'gluc', 'overweight', 'smoke'])
# print(df_cat['value'])
# def draw_cat_plot(df):



# Example of how to run it (assuming you have a DataFrame 'df')
# df = pd.read_csv('your_data.csv')
# draw_cat_plot(df)

# 4
def draw_cat_plot():
    # 5
    # 1. Create the list of columns to melt
    value_vars = [
        'active',
        'alco',
        'cholesterol',
        'gluc',
        'overweight',
        'smoke'
    ]
    # df_cat = 
    # 2. Create df_cat using pd.melt
    # This transforms the data into a long format where each row is one observation
    # 'cardio' is the identifier variable
    df_cat = pd.melt(
        df,
        id_vars=['cardio'],
        value_vars=value_vars,
        var_name='variable', # Name for the new column holding variable names
        value_name='value'  # Name for the new column holding the values
    )

    # 3. Create the categorical plot using sns.catplot
    # - col='cardio' creates two separate plots for cardio=0 and cardio=1
    # - kind='count' tells seaborn to plot the count of occurrences
    # - hue='value' colors the bars based on the value (e.g., 0 or 1)
    # - x='variable' places the variable names on the x-axis
    graph = sns.catplot(
        data=df_cat,
        kind='count',
        x='variable',
        hue='value',
        col='cardio'
    ).set_axis_labels("variable", "total")

    # 4. Get the figure object from the plot
    fig = graph.figure

    # Do not modify the next two lines
    fig.savefig('catplot.png')
        # return fig




    # 6
    # df_cat = None
    

    # 7



    # 8
    # fig = None


    # 9
    # fig.savefig('catplot.png')
    return fig

# print(df_heat.shape)
# 10
def draw_heat_map():
    # 11
    
    df_heat = df[(df['ap_lo']<=df['ap_hi']) &  (df['height']>=df['height'].quantile(0.025)) & (df['height']<=df['height'].quantile(0.975)) &
                (df['weight']>=df['weight'].quantile(0.025)) & (df['weight']<=df['weight'].quantile(0.975))]

    # 12
    corr = df_heat.corr()

    # 13
    mask = np.triu(np.ones_like(corr, dtype=bool))




    # 14
    fig, ax = plt.subplots(figsize=(11,9))

    # 15
    sns.heatmap(
    corr,                  # The data to plot
    mask=mask,               # Apply the mask
    annot=True,              # Write the data value in each cell
    fmt='.1f',               # Use one decimal place for annotations
    vmax=.3,                 # Set the maximum value of the color bar
    center=0,                # Center the color bar at 0
    square=True,             # Ensure each cell is square
    linewidths=.5,           # Add lines between cells
    cbar_kws={"shrink": .5}   # Make the color bar smaller
    )


    # 16
    fig.savefig('heatmap.png')
    return fig
