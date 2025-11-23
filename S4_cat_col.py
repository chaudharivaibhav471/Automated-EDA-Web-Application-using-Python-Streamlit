
# S4_cat_col.py
import pandas as pd
import matplotlib.pyplot as plt
import os

class CHARTS:
    def __init__(self, df):
        self.df = df
        
    def bar_pie_fre(self):
        # make the folder to store the output into it 
        folder_name = ['Frequecny_table', 'Bar_chart', 'Pie_chart']
        for i in folder_name:
            os.makedirs(i, exist_ok=True)
        
        col = self.df.select_dtypes(include='object').columns
        chart_data = {}  # use these because to save the data for the streamlit ppurpose 

        for i in col:
            keys = self.df[i].value_counts().keys()
            values = self.df[i].value_counts().values

            # Save Frequency Table
            df_freq = pd.DataFrame(zip(keys, values), columns=[f'{i}', 'Count'])
            df_freq.to_csv(f'Frequecny_table/{i}.csv', index=False)

            # Save Bar Chart
            plt.figure(figsize=(14,8))
            plt.bar(x=keys, height=values)
            plt.savefig(f'Bar_chart/{i}.png')
            plt.close()

            # Save Pie Chart
            plt.figure(figsize=(14,8))
            plt.pie(x=values, labels=keys, autopct='%0.2f%%', explode=[0.1 for _ in range(len(keys))])
            plt.savefig(f'Pie_chart/{i}.png')
            plt.close()

            # Store chart data for Streamlit plotting
            chart_data[i] = (keys, values)

        return chart_data
