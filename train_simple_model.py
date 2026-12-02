import pandas as pd
from sklearn.model_selection import train_test_split
from xgboost import XGBRegressor
import joblib

df = pd.read_csv("data/Metro_Interstate_Traffic_Volume.csv")

df['date_time'] = pd.to_datetime(df['date_time'])

df['hour'] = df['date_time'].dt.hour
df['dayofweek'] = df['date_time'].dt.dayofweek  # lundi=0, dimanche=6

features = ['hour', 'dayofweek', 'temp', 'rain_1h', 'snow_1h', 'clouds_all']
target = 'traffic_volume'

df_clean = df[features + [target]].dropna()

X = df_clean[features]
y = df_clean[target]

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

model = XGBRegressor(n_estimators=100, random_state=42, verbosity=0)
model.fit(X_train, y_train)


joblib.dump(model, "best_traffic_model.pkl")

print("Modèle simplifié entraîné et sauvegardé dans best_traffic_model.pkl")
print(f"Score R² sur test: {model.score(X_test, y_test):.3f}")
model.save_model("best_traffic_model.json")
print("Nouveau modèle JSON sauvegardé avec succès !")