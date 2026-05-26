from src.data_preprocessing import preprocess_data
from src.train_model import train_model
from src.evaluate import evaluate_model
def main():
    data_path=r"C:\Users\hp\Project work\House price predictor\data\raw\housing_prices.csv"
    df=preprocess_data(data_path)
    model,x_test,y_test=train_model(df)
    evaluate_model(model,x_test,y_test)
    
if __name__=="__main__":
    main()