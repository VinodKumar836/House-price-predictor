from sklearn.metrics import mean_absolute_error,mean_squared_error,r2_score
import numpy as np
def evaluate_model(model,x_test,y_test):
    predictions=model.predict(x_test)
    rmse=np.sqrt(mean_squared_error(y_test,predictions))
    r2=r2_score(y_test,predictions)
    print("\nModel evaluation")
    print("-------------------")
    print(f"RMSE: {rmse}")
    print(f"r2 Score: {r2}")