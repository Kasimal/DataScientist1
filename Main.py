from sklearn.datasets import fetch_california_housing
import pandas as pd

if __name__ == "__main__":
    california_housing = fetch_california_housing()
    #print(type(california_housing))
    #print(california_housing)
    x=california_housing['data']
    #print(x)
    feature_names = california_housing["feature_names"]

    df = pd.DataFrame(data = x, columns = feature_names)
    print(df.head(10))
