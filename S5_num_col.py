import os 
import matplotlib.pyplot as plt 

# we make the folder to store the output 
os.makedirs('Num_Graph', exist_ok=True)

class Numeric:
    def __init__(self, df):
        self.df = df 
        

    def plot(self):
        col = self.df.select_dtypes(exclude='object').columns
        num_data = {}  #for storeing the data and we plot on th streamlit 
        for i in col:
            series = self.df[i].dropna()  # we drop the null values column  
            plt.hist(self.df[i], bins=20)
            plt.title(f'Hist_{i}')
            plt.savefig(f'Num_Graph/hist_{i}.png')
            plt.close()


            plt.boxplot(self.df[i], vert=False)
            plt.title(f'Box_{i}')
            plt.savefig(f'Num_Graph/box_{i}.png')
            plt.close()

            #  store summary statistics for streamlit 

            stats = {
                "mean": round(series.mean(), 2),
                "median": round(series.median(), 2),
                "std_dev": round(series.std(), 2),
                "min": round(series.min(), 2),
                "max": round(series.max(), 2)
            }

            #  we are adding dictionary to the for the streamit 
            num_data[i] = {"data": series,"stats": stats}

        return num_data