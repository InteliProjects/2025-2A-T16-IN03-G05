import streamlit as st
import pandas as pd
import numpy as np
import pickle
from datetime import datetime, timedelta

# Load the trained model, scaler, and frequency mappings
@st.cache_resource
def load_model_artifacts():
    with open("scripts/model.pkl", "rb") as f:
        model = pickle.load(f)

    with open("scripts/scaler.pkl", "rb") as f:
        scaler = pickle.load(f)

    with open("scripts/frequency_maps.pkl", "rb") as f:
        frequency_maps = pickle.load(f)

    return model, scaler, frequency_maps

model, scaler, frequency_maps = load_model_artifacts()
asset_freq_map = frequency_maps['asset_freq']
supplier_freq_map = frequency_maps['supplier_freq']

st.title("🚗 Maintenance Cost Prediction (Next 30 Days)")
st.write("Upload a vehicle service history CSV to predict the expected cost for the next 30 days.")

uploaded_file = st.file_uploader("Upload service history CSV", type=["csv"])

days = 30  # Prediction window

# ========== Feature aggregation function ==========
# This matches the notebook's agg_vehicle function
def agg_vehicle(vehicle_rows):

    # Use THIS vehicle's max date (most recent service)
    data_final = vehicle_rows['SERVICE ORDER ORIGINAL DATE'].max()

    # Calculate current date for DAYS_SINCE_LAST_SERVICE
    current_date = pd.Timestamp.now()

    # Store the columns to be used as features
    cols = []

    # Feature: Total number of service records
    vehicle_rows_copy = vehicle_rows.copy()
    vehicle_rows_copy['TOTAL SERVICES'] = vehicle_rows.shape[0]
    cols.append('TOTAL SERVICES')

    # Feature: Mean cost
    vehicle_rows_copy['COST MEAN'] = vehicle_rows['GRAND TOTAL'].mean()
    cols.append('COST MEAN')

    # Add categorical features
    cols.append('ASSET NAME')
    cols.append("SUPPLIER'S CODE")

    # Sort by date for time-based features
    vehicle_history_sorted = vehicle_rows.sort_values(by='SERVICE ORDER ORIGINAL DATE')

    # Feature: Days since last service
    last_service_date = vehicle_history_sorted['SERVICE ORDER ORIGINAL DATE'].max()
    days_since_last_service = (current_date - last_service_date).days
    vehicle_rows_copy['DAYS_SINCE_LAST_SERVICE'] = days_since_last_service
    cols.append('DAYS_SINCE_LAST_SERVICE')

    # Feature: Average days between consecutive services
    if len(vehicle_history_sorted) > 1:
        time_diffs = vehicle_history_sorted['SERVICE ORDER ORIGINAL DATE'].diff().dt.days
        avg_days_between_services = time_diffs.mean()
        vehicle_rows_copy['AVG_DAYS_BETWEEN_SERVICES'] = avg_days_between_services
    else:
        vehicle_rows_copy['AVG_DAYS_BETWEEN_SERVICES'] = 0
    cols.append('AVG_DAYS_BETWEEN_SERVICES')

    # Features: KM-based metrics
    odometer_data = vehicle_history_sorted['COUNTER OF SERVICE ORDER'].dropna()
    odometer_data = odometer_data[odometer_data > 0]
    odometer_data = odometer_data.sort_values()

    if len(odometer_data) > 1:
        last_km = odometer_data.iloc[-1]
        first_km = odometer_data.iloc[0]
        km_delta = last_km - first_km

        # Don't clip negative values - keep as-is like in notebook
        vehicle_rows_copy['KM_DELTA'] = km_delta

        num_services = len(odometer_data)
        avg_km_per_service = km_delta / (num_services - 1) if num_services > 1 else 0
        vehicle_rows_copy['AVG_KM_PER_SERVICE'] = avg_km_per_service
    else:
        vehicle_rows_copy['KM_DELTA'] = 0
        vehicle_rows_copy['AVG_KM_PER_SERVICE'] = 0

    cols.append('KM_DELTA')
    cols.append('AVG_KM_PER_SERVICE')

    # Return single row summary for the vehicle
    return vehicle_rows_copy[cols].head(1)


if uploaded_file is not None:
    # Load user data
    df_service = pd.read_csv(uploaded_file)

    # Ensure date columns are in datetime format
    if 'ASSET PURCHASE DATE' in df_service.columns:
        df_service['ASSET PURCHASE DATE'] = pd.to_datetime(df_service['ASSET PURCHASE DATE'], errors='coerce')
    df_service['SERVICE ORDER ORIGINAL DATE'] = pd.to_datetime(df_service['SERVICE ORDER ORIGINAL DATE'], errors='coerce')

    # Group by vehicle and apply feature function
    df_grouped = df_service.groupby('ASSET CODE').apply(agg_vehicle)
    df_grouped = df_grouped.dropna(how='all')
    df_grouped = df_grouped.reset_index(drop=True)

    # Keep original values for display
    df_grouped['ASSET CODE'] = df_service.groupby('ASSET CODE')['ASSET CODE'].first().values
    df_grouped['ASSET NAME_original'] = df_grouped['ASSET NAME']
    df_grouped["SUPPLIER'S CODE_original"] = df_grouped["SUPPLIER'S CODE"]

    # Apply frequency encoding using saved mappings
    # Map categorical values to their frequency, defaulting to 1 if not seen in training
    df_grouped['ASSET_FREQUENCY'] = df_grouped['ASSET NAME'].map(asset_freq_map).fillna(1).astype(int)
    df_grouped['SUPPLIER_FREQUENCY'] = df_grouped["SUPPLIER'S CODE"].map(supplier_freq_map).fillna(1).astype(int)

    # Select features in the correct order (8 features total)
    feature_columns = [
        'TOTAL SERVICES',
        'COST MEAN',
        'AVG_DAYS_BETWEEN_SERVICES',
        'KM_DELTA',
        'AVG_KM_PER_SERVICE',
        'ASSET_FREQUENCY',
        'SUPPLIER_FREQUENCY'
    ]

    X = df_grouped[feature_columns].copy()

    st.write("✅ Aggregated features calculated:")
    display_df = df_grouped[['ASSET CODE', 'ASSET NAME_original', "SUPPLIER'S CODE_original"] + feature_columns].copy()
    st.dataframe(display_df)

    # Scale features using the saved scaler
    X_scaled = scaler.transform(X)

    # Make predictions
    predictions = model.predict(X_scaled)

    # Display results
    results_df = pd.DataFrame({
        'ASSET CODE': df_grouped['ASSET CODE'],
        'ASSET NAME': df_grouped['ASSET NAME_original'],
        'Predicted Cost (Next 30 Days)': predictions.round(2)
    })

    st.subheader("📊 Predicted Results")
    st.dataframe(results_df)

    # Show total predicted cost
    total_cost = predictions.sum()
    st.success(f"💰 Total predicted maintenance cost for all vehicles: ${total_cost:,.2f}")

    # Show model info
    with st.expander("ℹ️ Model Information"):
        st.write(f"**Model Type:** Random Forest Regressor")
        st.write(f"**Features Used:** {len(feature_columns)}")
        st.write(f"**Feature Names:** {', '.join(feature_columns)}")
        st.write(f"**Prediction Window:** {days} days")
        st.write(f"**Vehicles Analyzed:** {len(results_df)}")

else:
    st.info("Please upload a CSV file with columns: "
            "`ASSET CODE`, `SERVICE ORDER ORIGINAL DATE`, `GRAND TOTAL`, `ASSET NAME`, `COUNTER OF SERVICE ORDER`, and `SUPPLIER'S CODE`.")
