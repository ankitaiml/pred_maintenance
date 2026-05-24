from src.pre_processing import load_all_batteries
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import r2_score
import joblib

def train_model(battery_data):
    # Select training batteries
    train = battery_data[battery_data['battery_id'].isin(['B0005','B0006','B0007'])]

    X = train[['cycle','ambient_temperature','voltage_measured',
               'current_measured','temperature_measured',
               'current_load','voltage_load','time']]
    y = train['capacity']

    X_train, X_test, y_train, y_test = train_test_split(X, y, random_state=42)

    # Train model (you can swap in GridSearchCV later)
    final_model = RandomForestRegressor(n_estimators=200, random_state=42)
    final_model.fit(X_train, y_train)

    # Save model
    joblib.dump(final_model, "models/final_model.pkl")

    # Return model and train/test R²
    train_score = r2_score(y_test, final_model.predict(X_test))
    return final_model, train_score

if __name__ == "__main__":
    battery_data = load_all_batteries()
    model, score = train_model(battery_data)
    print("Training complete. R²:", score)
