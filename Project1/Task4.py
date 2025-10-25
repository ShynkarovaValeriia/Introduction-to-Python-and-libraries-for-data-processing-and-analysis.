from sklearn.datasets import load_wine
import pandas as pd

# 4.1 Створення DataFrame
wine_data = load_wine()
df = pd.DataFrame(wine_data.data, columns=wine_data.feature_names)
df['target'] = wine_data.target

# 4.2 Перші 5 записів
print(df.head())

# 4.3 Статистична інформація
print(df.describe())

# 4.4 Кількість записів у кожному класі
print(df['target'].value_counts())