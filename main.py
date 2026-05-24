from src.pre_processing import load_all_batteries
from src.train import train_model
from src.test import evaluate_model

def main():
    battery_data = load_all_batteries()

    # Train
    model, train_score = train_model(battery_data)
    print("Training complete. R²:", train_score)

    # Evaluate
    rmse, r2 = evaluate_model(model, battery_data, battery_id="B0018")
    print("Evaluation RMSE:", rmse)
    print("Evaluation R²:", r2)

if __name__ == "__main__":
    main()
