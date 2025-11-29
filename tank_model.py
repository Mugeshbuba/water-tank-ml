import numpy as np
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor

def generate_synthetic_data(n_samples=5000, random_state=42):
    rng = np.random.RandomState(random_state)

    # Features
    family_members = rng.randint(2, 9, size=n_samples)          # 2–8 members
    daily_usage_per_person = rng.randint(80, 200, size=n_samples)  # L/person/day
    daily_usage = family_members * daily_usage_per_person       # total L/day

    tank_capacity = rng.randint(1000, 5001, size=n_samples)     # 1000–5000 L
    current_level = rng.uniform(0.2, 1.0, size=n_samples) * tank_capacity  # 20–100% full

    # True time until empty in days (with some noise)
    time_days = current_level / (daily_usage + 1e-6)
    noise = rng.normal(0, 0.2, size=n_samples)
    time_days = np.maximum(time_days + noise, 0.1)

    data = pd.DataFrame({
        "family_members": family_members,
        "daily_usage_liters": daily_usage,
        "tank_capacity_liters": tank_capacity,
        "current_level_liters": current_level,
        "time_until_empty_days": time_days
    })
    return data
from sklearn.metrics import mean_absolute_error, mean_squared_error
import numpy as np

def train_model():
    data = generate_synthetic_data()

    X = data[[
        "family_members",
        "daily_usage_liters",
        "tank_capacity_liters",
        "current_level_liters",
    ]]
    y = data["time_until_empty_days"]

    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )

    model = RandomForestRegressor(
        n_estimators=200,
        random_state=42
    )
    model.fit(X_train, y_train)

    y_pred = model.predict(X_test)
    r2 = model.score(X_test, y_test)
    mae = mean_absolute_error(y_test, y_pred)
    rmse = np.sqrt(mean_squared_error(y_test, y_pred))

    return model, r2, mae, rmse

# Train once when module is imported
MODEL, TEST_SCORE, TEST_MAE, TEST_RMSE = train_model()

def predict_time_until_empty(
    family_members: int,
    daily_usage_liters: float,
    tank_capacity_liters: float,
    current_level_liters: float,
):
    features = [[
        family_members,
        daily_usage_liters,
        tank_capacity_liters,
        current_level_liters,
    ]]
    prediction_days = MODEL.predict(features)[0]
    hours = prediction_days * 24
    return prediction_days, hours
