from pathlib import Path
import joblib
import pandas as pd
import mlflow
import mlflow.sklearn

from surprise import Dataset
from surprise import Reader
from surprise import SVD
from surprise import accuracy
from surprise.model_selection import train_test_split

# ====================================================
# Paths
# ====================================================

TRAINING_FILE = "data/model/training_data.csv"

MODEL_DIR = Path("models/saved_models")
MODEL_DIR.mkdir(parents=True, exist_ok=True)

MODEL_PATH = MODEL_DIR / "svd_model.pkl"

# ====================================================
# Load Training Data
# ====================================================

ratings = pd.read_csv(TRAINING_FILE)

reader = Reader(rating_scale=(1, 5))

data = Dataset.load_from_df(
    ratings[["user_id", "product_id", "rating"]],
    reader
)

# ====================================================
# Train / Test Split
# ====================================================

trainset, testset = train_test_split(
    data,
    test_size=0.2,
    random_state=42
)

# ====================================================
# Train Model
# ====================================================

model = SVD(
    n_factors=100,
    n_epochs=30,
    lr_all=0.005,
    reg_all=0.02,
    random_state=42
)

mlflow.set_experiment("RecoMart Recommendation")

with mlflow.start_run():

    model.fit(trainset)

    predictions = model.test(testset)

    rmse = accuracy.rmse(predictions, verbose=False)

    mlflow.log_param("algorithm", "SVD")
    mlflow.log_param("n_factors", 100)
    mlflow.log_param("n_epochs", 30)

    mlflow.log_metric("RMSE", rmse)

    joblib.dump(model, MODEL_PATH)

    mlflow.log_artifact(str(MODEL_PATH))

print("=" * 60)
print("MODEL TRAINED SUCCESSFULLY")
print("=" * 60)
print(f"RMSE : {rmse:.4f}")
print(f"Model Saved : {MODEL_PATH}")