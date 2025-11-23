
from sklearn.preprocessing import LabelEncoder

class Encoding:
    def __init__(self, df):
        self.df = df  # we gevi the data 

    def labelencoding(self):
        cat_cols = self.df.select_dtypes(include='object').columns
        encoded_info = {}  # we store the data for ploting on streamlit 

        for col in cat_cols:
            le = LabelEncoder()
            # we create a new column with _encoded suffix
            self.df[col + "_encoded"] = le.fit_transform(self.df[col].astype(str))
            encoded_info[col] = dict(zip(le.classes_, le.transform(le.classes_)))

        return self.df, encoded_info
