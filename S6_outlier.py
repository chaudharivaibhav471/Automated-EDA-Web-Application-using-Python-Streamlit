
# S6_outlier.py
import pandas as pd 
import numpy as np 
import matplotlib.pyplot as plt 
import os 

# Create folders for storeas the output data 
os.makedirs('Outlier/Box_Before', exist_ok=True)
os.makedirs('Outlier/Hist_Before', exist_ok=True)
os.makedirs('Outlier/Box_After', exist_ok=True)
os.makedirs('Outlier/Hist_After', exist_ok=True)

class Outlier:
    def __init__(self, df):
        self.df = df

    def fill_outlier(self):
        #  take only the numerical column 
        col = self.df.select_dtypes(exclude='object').columns 
        outlier_summary = {}  # assign for the data store and used for ploting on streamlit 

        for i in col:
            data = self.df[i].dropna() # we drop the null values column 

            # Boxplot and Histogram of Before Outlier Fix 
            plt.boxplot(data, vert=False)
            plt.title(f"Before_Outlier_Box_{i}")
            plt.savefig(f'Outlier/Box_Before/{i}.png')
            plt.close()

            plt.hist(data, bins=20, color='lightcoral', edgecolor='black')
            plt.title(f"Before_Outlier_Hist_{i}")
            plt.xlabel(i)
            plt.ylabel('Frequency')
            plt.savefig(f'Outlier/Hist_Before/{i}.png')
            plt.close()

            # we does the IQR calculation 
            q1 = np.percentile(data, 25)
            q3 = np.percentile(data, 75)
            IQR = q3 - q1
            Lower = q1 - 1.5 * IQR
            Upper = q3 + 1.5 * IQR

            # Count before capping
            before_outlier = ((data < Lower) | (data > Upper)).sum()

            # then use the Winsorization for the outlier filling 
            self.df[i] = self.df[i].clip(lower=Lower, upper=Upper)

            # then we check the outlier after caping 
            after_outlier = ((self.df[i] < Lower) | (self.df[i] > Upper)).sum()

            # Boxplot and Histogram of After Outlier Fix 
            plt.boxplot(self.df[i], vert=False)
            plt.title(f"After_Outlier_Box_{i}")
            plt.savefig(f'Outlier/Box_After/{i}.png')
            plt.close()

            plt.hist(self.df[i], bins=20, color='lightgreen', edgecolor='black')
            plt.title(f"After_Outlier_Hist_{i}")
            plt.xlabel(i)
            plt.ylabel('Frequency')
            plt.savefig(f'Outlier/Hist_After/{i}.png')
            plt.close()

            # Summary Info for ploting on the streamlit
            outlier_summary[i] = {
                'Q1': round(q1, 2),
                'Q3': round(q3, 2),
                'IQR': round(IQR, 2),
                'Lower_Limit': round(Lower, 2),
                'Upper_Limit': round(Upper, 2),
                'Before_Outlier_Count': int(before_outlier),
                'After_Outlier_Count': int(after_outlier)
            }

        return self.df, outlier_summary
