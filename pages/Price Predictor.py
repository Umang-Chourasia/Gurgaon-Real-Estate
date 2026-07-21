import streamlit as st
import numpy as np
import pandas as pd
import pickle

st.set_page_config(page_title="Property Price Predictor")

st.title("Dataset Showcasing⬇️")

# Load data and pipeline
with open("df.pkl", "rb") as file:
    df = pickle.load(file)

with open("pipeline.pkl", "rb") as file:
    pipeline = pickle.load(file)

st.dataframe(df)

st.header("Enter your inputs")

property_type = st.selectbox(
    "Property Type",
    ["flat", "house"]
)

sector = st.selectbox(
    "Sector",
    sorted(df["sector"].unique().tolist())
)

bedrooms = float(
    st.selectbox(
        "Number of Bedrooms",
        sorted(df["bedRoom"].unique().tolist())
    )
)

bathroom = float(
    st.selectbox(
        "Number of Bathrooms",
        sorted(df["bathroom"].unique().tolist())
    )
)

balcony = st.selectbox(
    "Balconies",
    sorted(df["balcony"].unique().tolist())
)

property_age = st.selectbox(
    "Property Age",
    sorted(df["agePossession"].unique().tolist())
)

built_up_area = float(
    st.number_input(
        "Built Up Area",
        min_value=100.0
    )
)

servant_room = float(
    st.selectbox(
        "Servant Room",
        [0.0, 1.0]
    )
)

store_room = float(
    st.selectbox(
        "Store Room",
        [0.0, 1.0]
    )
)

furnishing_type = st.selectbox(
    "Furnishing Type",
    sorted(df["furnishing_type"].unique().tolist())
)

luxury_category = st.selectbox(
    "Luxury Category",
    sorted(df["luxury_category"].unique().tolist())
)

floor_category = st.selectbox(
    "Floor Category",
    sorted(df["floor_category"].unique().tolist())
)

if st.button("Predict"):

    data = [[
        property_type,
        sector,
        bedrooms,
        bathroom,
        balcony,
        property_age,
        built_up_area,
        servant_room,
        store_room,
        furnishing_type,
        luxury_category,
        floor_category
    ]]

    columns = [
        "property_type",
        "sector",
        "bedRoom",
        "bathroom",
        "balcony",
        "agePossession",
        "built_up_area",
        "servant room",
        "store room",
        "furnishing_type",
        "luxury_category",
        "floor_category"
    ]

    one_df = pd.DataFrame(data, columns=columns)

    st.subheader("Input Data")
    st.dataframe(one_df)

    prediction = pipeline.predict(one_df)
    base_price = np.expm1(prediction)[0]

    low = base_price - 0.22
    high = base_price + 0.22

    st.success(f"Predicted Price: {base_price:.2f} Cr")
    st.success(f"The price of the property is between {low:.2f} Cr and {high:.2f} Cr")