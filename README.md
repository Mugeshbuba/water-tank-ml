## 🧠 Problem Statement
The system predicts when a household overhead water tank will become empty using machine learning.  
The goal is to support timely refilling and avoid water shortage.

## 📥 Inputs (Features)
- Number of family members  
- Total daily water usage in liters per day  
- Tank capacity in liters  
- Current water level in liters  

## 📤 Output
- Estimated time until the tank becomes empty in **days** and **hours**

## 🤖 Model Details
- Synthetic dataset generated based on realistic household water-usage ranges and tank capacities  
- Random Forest Regression model trained and evaluated  
- Evaluation metrics shown in the app sidebar: **R²**, **MAE**, and **RMSE**

## 💻 Application Features
- Interactive web dashboard built with **Streamlit** for real-time predictions  
- Input validation for unrealistic values (negative or over-capacity levels)  
- Clear metrics (days, hours, progress bar) plus short interpretation messages to guide the user
