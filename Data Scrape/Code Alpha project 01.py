import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Data load karein (In files ka link video ke description mein mil jayega)
credits = pd.read_csv('credits.csv')
titles = pd.read_csv('titles.csv')

# Dono datasets ko merge karna
merged_df = pd.merge(titles, credits, on='id')

# Data ki pehli 5 rows dekhne ke liye
print(merged_df.head())