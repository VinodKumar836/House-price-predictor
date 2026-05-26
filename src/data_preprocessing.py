import pandas as pd

def load_data(path):
    df=pd.read_csv(path)
    return df

def handle_missing_values(df):
    numeric_cols=df.select_dtypes(include=["number"]).columns
    for col in numeric_cols:
        df[col]=df[col].fillna(df[col].median())
    return df



def preprocess_data(path):
    df=load_data(path)
    if "CODE" in df.columns:
        df=df.drop(columns=["CODE"])
    df=handle_missing_values(df)
   
    return df

