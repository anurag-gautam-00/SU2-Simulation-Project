import pandas as pd
import matplotlib.pyplot as plt

# File load karo
df = pd.read_csv('surface_flow.csv')
df.columns = [c.strip() for c in df.columns]

# Density plot karo (kyunki yahi file mein hai)
plt.figure(figsize=(8, 5))
plt.scatter(df['x'], df['Density'], s=10, color='blue')

plt.title('Airfoil Density Distribution')
plt.xlabel('x coordinate')
plt.ylabel('Density')
plt.grid(True)

# Image save karo
plt.savefig('result.png')
print("--- SUCCESS! result.png generated")