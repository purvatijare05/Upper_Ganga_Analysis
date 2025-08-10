import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
from scipy.stats import f_oneway, ttest_ind

class HypothesisTester:
    def __init__(self, df):
        self.df = df.copy()
        self.alpha = 0.05
        self.df['Volume_Index'] = self.df['Area_SqKm'] * self.df['Thickness']
    
    def test_elevation_vs_volume(self):
        """
        "Lakes in lower elevation zones have significantly higher volume than those in high elevation zones."

        H₀ (null hypothesis): No difference in mean Volume_Index between groups

        H₁ (alternative): At least one group has a significantly different Volume_Index
        """

        self.df['Elevation_Class'] = pd.qcut(self.df['Elv_mean'], q=3, labels=['Low', 'Mid', 'High'])
        low = self.df[self.df['Elevation_Class'] == 'Low']['Volume_Index']
        mid = self.df[self.df['Elevation_Class'] == 'Mid']['Volume_Index']
        high = self.df[self.df['Elevation_Class'] == 'High']['Volume_Index']

        f_stat, p_val = f_oneway(low, mid, high)
        print(f"[ANOVA] Elevation vs Volume p-value: {p_val:.5f}")

        if p_val < self.alpha:
            print(" Result: Reject the null hypothesis — Volume varies with elevation.\n")
        else:
            print("Result: Fail to reject the null hypothesis — No significant difference in volume.\n")


        sns.boxplot(x='Elevation_Class', y='Volume_Index', data=self.df)
        plt.title('Volume Index by Elevation Class')
        plt.grid(True)
        plt.show()

     
    def test_lowElev_highSlope_vs_volume(self):
        """ 
        “Glacial lakes located in low elevation areas with steep slopes
        tend to store significantly more water volume.”

        You performed a t-test comparing the Volume_Index of:

        Group A: Rivers with low elevation & high slope

        Group B: All other rivers
        """
        low_elev_threshold = self.df['Elv_mean'].quantile(0.33)
        high_slope_threshold = self.df['Slope_mean'].quantile(0.66)

        self.df['group'] = (
            (self.df['Elv_mean'] < low_elev_threshold) & (self.df['Slope_mean'] > high_slope_threshold)
        ).astype(int)

        group_A = self.df[self.df['group'] == 1]['Volume_Index']
        group_B = self.df[self.df['group'] == 0]['Volume_Index']

        t_stat, p_val = ttest_ind(group_A, group_B, equal_var=False)
        print(f"[T-Test] Low Elev & High Slope vs Volume p-value: {p_val:.5f}")

        if p_val < self.alpha:
            print("Result: Reject the null hypothesis — Group A has significantly different volume.\n")
        else:
            print("Result: Fail to reject the null hypothesis — No significant difference found.\n")


        sns.boxplot(x='group', y='Volume_Index', data=self.df)
        plt.title('Volume Index: Group A (1) vs Others (0)')
        plt.grid(True)
        plt.show()
