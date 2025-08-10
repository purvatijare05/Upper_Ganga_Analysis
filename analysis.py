import matplotlib.pyplot as plt
import seaborn as sns

class DataAnalysis:
    def __init__(self, df):
        self.df = df
        self.numeric_cols = [
            'Elv_mean', 'Slope_mean', 'Area_SqKm',
            'Thickness', 'Volume_Index', 'Area_to_Slope'
        ]
        self.multivariate = self.MultivariateAnalysis(df, self.numeric_cols)

    def univariate(self, col=None):
        cols = [col] if col else self.numeric_cols

        for col in cols:
            if col not in self.df.columns:
                print(f"Column '{col}' not found in DataFrame.")
                continue

            plt.figure(figsize=(7, 4))
            sns.histplot(self.df[col], kde=True)
            plt.title(f'Distribution of {col}')
            plt.xlabel(col)
            plt.ylabel('Frequency')
            plt.grid(True)
            plt.tight_layout()
            plt.show()

            print(f"\n5-Point Summary for {col}:")
            print(self.df[col].describe()[['min', '25%', '50%', '75%', 'max']])
            print("\n")
            


    class MultivariateAnalysis:
        def __init__(self, df, numeric_cols):
            self.df = df
            self.numeric_cols = numeric_cols

        def heatmap(self):
            plt.figure(figsize=(8, 6))
            sns.heatmap(self.df[self.numeric_cols].corr(), annot=True, cmap='coolwarm', fmt=".2f")
            plt.title('Correlation Matrix')
            plt.tight_layout()
            plt.show()

        def pairplot(self):
            sns.pairplot(self.df[self.numeric_cols])
            plt.suptitle("Pairwise Scatter Plots", y=1.02)
            plt.show()

        def slope_vs_volume(self):
            plt.figure(figsize=(6, 4))
            sns.scatterplot(data=self.df, x='Slope_mean', y='Volume_Index')
            plt.title('Slope vs Volume Index')
            plt.grid(True)
            plt.tight_layout()
            plt.show()
