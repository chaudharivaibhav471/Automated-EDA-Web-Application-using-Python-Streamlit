import pandas as pd 
import numpy as np


class Data_Pre:
    def  __init__(self, df):
        self.df = df 

    def preprocessing(self):
        summary = ((self.df.isnull().sum())/len(self.df)) * 100 

        s = pd.DataFrame({'Mising_col': summary.keys(), 'Count':summary.values})
        for i,j in zip(s['Mising_col'], s['Count']):
            if j > 50:
                self.df = self.df.drop(columns=[i])
                print(f"The {i} Column has {j}% null values, then we drop it")

            elif 'id' in i.lower():
                self.df = self.df.drop(columns=[i])

        update_summary = ((self.df.isnull().sum())/len(self.df)) * 100  
        return(self.df,update_summary)
    
