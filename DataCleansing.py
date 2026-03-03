import pandas as pd

df = pd.read_csv('data/raw-data-kaggle.csv', sep=';')
print(f"total raw data: {len(df)}")

# Deleting AVG HR colums that empty
df_clean = df.dropna(subset=['average heart rate (bpm)'].copy())
print(f"Total data cleansing: {len(df_clean)}")

# Converting Units
df_clean['distance (km)'] = df_clean['distance (m)'] / 1000
df_clean['elapsed time (min)'] = df_clean['elapsed time (s)'] / 60
df_clean['pace (min/km)'] = df_clean['elapsed time (min)'] / df_clean['distance (km)']

print(df_clean[['distance (km)', 'elapsed time (min)', 'pace (min/km)', 'average heart rate (bpm)']].head(3))

# Filtering only the logical runing data
df_clean = df_clean[(df_clean['pace (min/km)'] >= 3) & (df_clean['pace (min/km)'] <= 15)]
df_clean = df_clean[(df_clean['distance (km)'] >= 1)]

# Selecting the only wanted collums
selectedColl = [
    'timestamp', 'athlete', 'gender', 'distance (km)',
    'elapsed time (min)', 'pace (min/km)', 'average heart rate (bpm)', 'elevation gain (m)'
]
df_final = df_clean[selectedColl].copy()

# Decimal number rounding
df_final['distance (km)'] = df_final['distance (km)'].round(2)
df_final['elapsed time (min)'] = df_final['elapsed time (min)'].round(1)
df_final['pace (min/km)'] = df_final['pace (min/km)'].round(2)

# Converting heart rate and elevation data to prime number
df_final['average heart rate (bpm)'] = df_final['average heart rate (bpm)'].astype(int)
df_final['elevation gain (m)'] = df_final['elevation gain (m)'].astype(int)

# Renaming Collumes data
df_final.columns = [
    'Date', 'Athlete ID', 'Gender', 'Distance (KM)',
    'Duration (Min)', 'Pace (Min/KM)', 'Avg HR', 'Elevation (M)'
]

print(f"total final data: {len(df_clean)}")
df_final.to_csv('data/raw-data-cleaned.csv', index=False)
print("new dataset have been saved")
