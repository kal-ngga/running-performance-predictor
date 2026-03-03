import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
from pyparsing import alphas

df = pd.read_csv('data/raw-data-cleaned.csv')
sns.set_theme(style="whitegrid", palette="muted")

# Heatmap between Corelation in running metrics
plt.figure(figsize=(8,6))
numCollum = ['Distance (KM)', 'Duration (Min)', 'Pace (Min/KM)', 'Avg HR', 'Elevation (M)']
corelation = df[numCollum].corr()

sns.heatmap(corelation, annot=True, cmap='coolwarm', fmt=".2f", linewidths=0.5)
plt.title('Corelation beetwen running metrics', fontsize=16, fontweight='bold')
plt.tight_layout()
plt.savefig('Heatmap.png')
plt.show()

# Scatterplot on Corelation betwen pace and hearth rate based on gender
plt.figure(figsize=(10, 6))
sns.scatterplot(data=df, x='Pace (Min/KM)', y='Avg HR', hue='Gender', alpha=0.3)
plt.title('Corelation betwen pace and hearth rate based on gender', fontsize=16, fontweight='bold')
plt.xlabel('Pace (Min/KM)', fontsize=12)
plt.ylabel('Average Heart Rate (BPM)', fontsize=12)

plt.gca().invert_xaxis()
plt.tight_layout()
plt.savefig('Scatterplot.png')
plt.show()

# Boxplot
plt.figure(figsize=(8, 6))
sns.boxplot(data=df, x='Gender', y='Distance (KM)', hue='Gender', palette="Set2")
plt.title('running distance beetwen gender', fontsize=16, fontweight='bold')
plt.xlabel('Gender', fontsize=12)
plt.ylabel('Distance (KM)', fontsize=12)
plt.ylim(0, 35)
plt.tight_layout()
plt.savefig('Boxplot.png')
plt.show()