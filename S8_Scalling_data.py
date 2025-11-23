

from sklearn.preprocessing import MinMaxScaler

class Scalling:
    def __init__(self, df):
        self.df = df
        self.scale = MinMaxScaler()  # we load the module 

    def min_max(self):
        # we get only all numeric columns
        num_col = self.df.select_dtypes(include=['int64', 'float64']).columns
        
        # we dont select the encoded file foe scaling 
        num_col_to_scale = [col for col in num_col if not col.endswith('_encoded')]

        # we appl minmax on only numerical column not on categorical 
        for col in num_col_to_scale:
            self.df[col] = self.scale.fit_transform(self.df[[col]])

        return self.df
