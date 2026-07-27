# Loan Approval Prediction App

This is a Streamlit web application that predicts whether a loan will be approved or rejected based on applicant details. It uses a machine learning model trained on loan data.

## Files in the Project
- `app.py`: The main Streamlit application script.
- `loan.ipynb`: The Jupyter Notebook used for data exploration, preprocessing, and model training.
- `loan.csv`: The dataset containing the loan applicant information.
- `loan_model.pkl`: The serialized machine learning model.
- `columns.pkl`: The serialized column names expected by the model.

## Features
The app takes the following inputs from the user to make a prediction:
- **Number of Dependents**
- **Education Level** (Graduate / Not Graduate)
- **Employment Status** (Self Employed: Yes / No)
- **Annual Income**
- **Loan Amount**
- **Loan Term**
- **CIBIL Score**
- **Asset values** (Residential, Commercial, Luxury, Bank)

## Installation and Setup

1. Make sure you have Python installed on your system.
2. Install the required dependencies. You can do this using pip:
   ```bash
   pip install streamlit pandas joblib scikit-learn
   ```
   *(Note: `scikit-learn` is typically required to load models saved via `joblib` if they were trained using scikit-learn)*

3. Navigate to the project directory in your terminal and run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

## Usage
1. Once the app is running, it will open in your default web browser (typically at `http://localhost:8501`).
2. Enter the loan applicant's details in the provided input fields.
3. Click the **"Predict"** button.
4. The application will display a success message ("Loan Approved") or an error message ("Loan Rejected") based on the model's prediction.
