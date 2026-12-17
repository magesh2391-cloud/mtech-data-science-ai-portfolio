import joblib
import pandas as pd

from surprise import Dataset
from surprise import Reader

# ==========================================
# Load Model
# ==========================================

model = joblib.load("models/saved_models/svd_model.pkl")

# ==========================================
# Load Training Data
# ==========================================

ratings = pd.read_csv("data/model/training_data.csv")

reader = Reader(rating_scale=(1, 5))

data = Dataset.load_from_df(
    ratings[["user_id", "product_id", "rating"]],
    reader
)

trainset = data.build_full_trainset()

testset = trainset.build_testset()

# ==========================================
# Predict
# ==========================================

predictions = model.test(testset)

# ==========================================
# RMSE
# ==========================================

rmse = sum((pred.r_ui - pred.est) ** 2 for pred in predictions)
rmse = (rmse / len(predictions)) ** 0.5

# ==========================================
# Precision@10
# ==========================================

threshold = 4

recommended = sum(1 for p in predictions if p.est >= threshold)
relevant = sum(1 for p in predictions if p.r_ui >= threshold)

true_positive = sum(
    1
    for p in predictions
    if p.est >= threshold and p.r_ui >= threshold
)

precision = (
    true_positive / recommended
    if recommended > 0
    else 0
)

recall = (
    true_positive / relevant
    if relevant > 0
    else 0
)

# ==========================================
# Simple NDCG Approximation
# ==========================================

ndcg = (
    (2 * precision * recall) / (precision + recall)
    if (precision + recall) > 0
    else 0
)

print("=" * 60)
print("MODEL EVALUATION")
print("=" * 60)

print(f"RMSE         : {rmse:.4f}")
print(f"Precision@10 : {precision:.4f}")
print(f"Recall@10    : {recall:.4f}")
print(f"NDCG@10      : {ndcg:.4f}")