import pandas as pd 
import numpy as np


class MISING:
    def __init__(self, df):
        self.df = df 

    def fill_value(self):
        summary = self.df.isnull().sum()
        # print(summary)

        summary = summary[summary>0]

        # we convert the summary into df
        L = pd.DataFrame({'Mising':summary.keys(), 'Count':summary.values})
        for i in L['Mising']:
            if self.df[i].dtypes in ['int64', 'float64']:
                mean = self.df[i].mean()
                self.df[i] = self.df[i].fillna(mean)

            else:
                mode = self.df[i].mode()[0]
                self.df[i] = self.df[i].fillna(mode)

        print("---------------After filling null Value---------------------")
        return(self.df)
    

