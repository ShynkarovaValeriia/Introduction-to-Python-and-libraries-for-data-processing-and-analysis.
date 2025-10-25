# 5.1 Середні значення атрибутів
mean_values = np.mean(wine_data.data, axis=0)
for name, mean in zip(wine_data.feature_names, mean_values):
    print(f"{name}: {mean:.2f}")

# 5.2 Гістограми для кожного атрибуту
plt.figure(figsize=(12,10))
for i, column in enumerate(wine_data.feature_names):
    plt.subplot(4,4,i+1)
    plt.hist(df[column], bins=15, color="lightgreen", edgecolor="black")
    plt.title(column)
plt.tight_layout()
plt.show()

# 5.3 Бокс-плоти для кожного атрибуту
plt.figure(figsize=(12,8))
df[wine_data.feature_names].boxplot()
plt.xticks(rotation=45)
plt.title("Бокс-плоти для всіх атрибутів")
plt.show()

# 5.4 Порівняння розподілів атрибутів між класами
for column in wine_data.feature_names:
    plt.figure()
    for cls in df['target'].unique():
        subset = df[df['target'] == cls]
        plt.hist(subset[column], alpha=0.5, label=f"Class {cls}")
    plt.title(column)
    plt.legend()
    plt.show()

# 5.5 Кореляційна матриця
corr_matrix = df[wine_data.feature_names].corr()
print("Кореляційна матриця:\n", corr_matrix)