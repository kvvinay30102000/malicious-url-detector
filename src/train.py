import pandas as pd
import joblib                                         # saves the trained model to a file
from sklearn.model_selection import train_test_split  # splits data into train/test parts
from sklearn.ensemble import RandomForestClassifier   # the model
from sklearn.metrics import classification_report, accuracy_score
from features import extract_features                 # our function from Phase 3

# 1. Load the data and remove duplicate URLs
df = pd.read_csv("data/malicious_phish.csv").drop_duplicates(subset="url")
print("Rows:", len(df))

# 2. Turn every URL into numbers (this takes a minute or two)
print("Extracting features...")
X = pd.DataFrame([extract_features(u) for u in df["url"]])  # inputs
y = df["type"]                                              # correct answers

# 3. Keep 20% aside for testing. The model never sees these during training.
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42, stratify=y)

# 4. Train
print("Training...")
model = RandomForestClassifier(
    n_estimators=100,         # 100 trees
    class_weight="balanced",  # give the rarer classes more weight (the imbalance!)
    n_jobs=-1,                # use all CPU cores
    random_state=42)          # same result every run
model.fit(X_train, y_train)

# 5. Test it on the unseen 20%
pred = model.predict(X_test)
print("Accuracy:", round(accuracy_score(y_test, pred), 4))
print(classification_report(y_test, pred))

# 6. Save the model for the web app
joblib.dump(model, "model.pkl")
print("Saved model.pkl")


