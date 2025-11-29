import streamlit as st
from tank_model import predict_time_until_empty, TEST_SCORE, TEST_MAE, TEST_RMSE

st.set_page_config(
    page_title="Smart Water Tank Predictor",
    page_icon="💧",
    layout="centered"
)

# Sidebargit add .
with st.sidebar:
    st.title("💧 Water Tank ML")
    st.write("Predict when a household water tank will become empty.")
    st.markdown(f"**Test MAE (days):** {TEST_MAE:.2f}")
    st.markdown(f"**Test RMSE (days):** {TEST_RMSE:.2f}")
    st.markdown(f"**Model R² on test data:** {TEST_SCORE:.2f}")

st.title("Smart Water Tank Empty-Time Prediction")
st.caption("Academic prototype – Smart Water Tank Predictor (Regression model).")
st.caption("Enter household and tank details to estimate when the tank will run out of water.")

st.subheader("Household details")

col1, col2 = st.columns(2)
with col1:
    family_members = st.number_input(
        "Number of family members",
        min_value=1, max_value=15, value=4, step=1
    )
with col2:
    daily_usage_liters = st.number_input(
        "Total daily usage (L/day)",
        min_value=50.0, max_value=3000.0, value=800.0, step=10.0
    )

st.subheader("Tank details")

col3, col4 = st.columns(2)
with col3:
    tank_capacity_liters = st.number_input(
        "Tank capacity (L)",
        min_value=500.0, max_value=10000.0, value=3000.0, step=100.0
    )
with col4:
    current_level_liters = st.number_input(
        "Current water level (L)",
        min_value=0.0, max_value=10000.0, value=1500.0, step=100.0
    )
    st.markdown("---")


# Initialize session_state defaults
if "family_members" not in st.session_state:
    st.session_state.family_members = family_members
if "daily_usage_liters" not in st.session_state:
    st.session_state.daily_usage_liters = daily_usage_liters
if "tank_capacity_liters" not in st.session_state:
    st.session_state.tank_capacity_liters = tank_capacity_liters
if "current_level_liters" not in st.session_state:
    st.session_state.current_level_liters = current_level_liters

# Re-bind widgets to session_state
family_members = st.session_state.family_members
daily_usage_liters = st.session_state.daily_usage_liters
tank_capacity_liters = st.session_state.tank_capacity_liters
current_level_liters = st.session_state.current_level_liters

st.markdown("---")

if st.button("Predict when tank will be empty", type="primary", key="predict"):
    if current_level_liters <= 0:
        st.error("Current level must be greater than 0.")
    elif daily_usage_liters <= 0:
        st.error("Daily usage must be greater than 0.")
    elif current_level_liters > tank_capacity_liters:
        st.error("Current level cannot exceed tank capacity.")
    else:
        days, hours = predict_time_until_empty(
            int(family_members),
            float(daily_usage_liters),
            float(tank_capacity_liters),
            float(current_level_liters),
        )

        st.success("Prediction complete ✅")

        col_res1, col_res2 = st.columns(2)
        with col_res1:
            st.metric("Estimated time until empty (days)", f"{days:.2f}")
        with col_res2:
            st.metric("Estimated time until empty (hours)", f"{hours:.0f}")

        st.progress(min(days / 7, 1.0), text="Approximate duration (capped at 7 days)")

        # Interpretation text
        if days < 1:
            msg = "Tank is likely to become empty within today. Immediate refill is recommended."
        elif days < 2:
            msg = "Tank will probably last until tomorrow. Plan a refill within the next 24–36 hours."
        elif days < 4:
            msg = "Tank has a comfortable buffer for the next few days under current usage."
        else:
            msg = "Tank level is safe for several days, assuming usage does not increase."

        st.info(msg)
        st.caption(
            "Note: This is an estimate based on simulated training data and assumes "
            "usage pattern stays roughly constant."
        )


