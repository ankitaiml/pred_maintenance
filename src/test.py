from src.pre_processing import load_all_batteries
import joblib
from sklearn.metrics import mean_squared_error, r2_score

def evaluate_model(model, battery_data, battery_id="B0018"):
    test = battery_data[battery_data['battery_id'] == battery_id]

    X_eval = test[['cycle','ambient_temperature','voltage_measured',
                   'current_measured','temperature_measured',
                   'current_load','voltage_load','time']]
    y_eval = test['capacity']

    y_pred = model.predict(X_eval)

    rmse = mean_squared_error(y_eval, y_pred)
    r2 = r2_score(y_eval, y_pred)
    return rmse, r2

if __name__ == "__main__":
    battery_data = load_all_batteries()
    model = joblib.load("models/final_model.pkl")
    rmse, r2 = evaluate_model(model, battery_data, battery_id="B0018")
    print("Evaluation RMSE:", rmse)
    print("Evaluation R²:", r2)
