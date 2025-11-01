# Univariate visualizations
plt.figure(figsize=(10,5))
sns.histplot(train['RUL'], bins=50)
plt.title('Distribution of RUL')
plt.show()