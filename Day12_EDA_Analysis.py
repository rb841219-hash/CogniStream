
# Project 2: CogniStream
# Day 12: Exploratory Data Analysis (EDA)

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns

# Load Dataset
df = pd.read_csv("developer activity.csv")

# Display First and Last Rows
print(df.head())
print(df.tail())

# Dataset Information
print(df.info())

# Statistical Analysis
print(df.describe())

# Missing Values
print("Missing Values:")
print(df.isnull().sum())

# Duplicate Values
print("Duplicate Rows:", df.duplicated().sum())

# Histogram Visualization
df.hist(figsize=(12, 8))
plt.tight_layout()
plt.show()

# Correlation Analysis
correlation = df.corr(numeric_only=True)

print(correlation)

# Correlation Heatmap
sns.heatmap(correlation, annot=True, cmap="coolwarm")
plt.title("Developer Activity Correlation")
plt.show()

print("Day 12 EDA Completed Successfully!")
