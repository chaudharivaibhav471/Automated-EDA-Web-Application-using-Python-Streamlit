import pandas as pd 

class Load_data:
    def __init__(self, df):
        self.df = df 

    def read_data(self):
        df = pd.read_csv(self.df)
        return(df)
    
    def columns(self):
        df = pd.read_csv(self.df)
        cat = df.select_dtypes(include='object').columns
        num = df.select_dtypes(exclude='object').columns
        return(cat, num)
    

