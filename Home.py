import streamlit as st

st.set_page_config(
    page_title="Gurgaon Real Estate Intelligence",
    page_icon="🏠",
    layout="wide"
)

st.title("🏠 Gurgaon Real Estate Intelligence Platform")
st.subheader("Machine Learning Based Property Price Prediction & Market Analysis")

st.markdown("---")

st.markdown("""
## 📌 About the Project

The **Gurgaon Real Estate Intelligence Platform** is an end-to-end Machine Learning
application developed to analyze the Gurgaon housing market and predict residential
property prices.

The project demonstrates the complete Data Science workflow—from raw data collection
to data preprocessing, feature engineering, exploratory data analysis, feature
selection, model building, and deployment through an interactive Streamlit interface.

This application is built as part of the **Data Science Mentorship Program (DSMP) Capstone Project**.
""")

st.markdown("---")

st.header("🚀 What You Can Do")

col1, col2 = st.columns(2)

with col1:
    st.info("""
### 📊 Market Analysis

Explore the Gurgaon real estate market through interactive visualizations.

**Available Analysis**

- Price Distribution
- Sector-wise Analysis
- Area vs Price Relationship
- Luxury Score Analysis
- Property Feature Analysis
- Location Insights
""")

with col2:
    st.success("""
### 💰 Price Predictor

Estimate the market value of a residential property using a Machine Learning model.

Provide details such as:

- Property Type
- Sector
- Built-up Area
- Bedrooms
- Bathrooms
- Balconies
- Furnishing Status
- Luxury Score
""")

st.markdown("---")

left, right = st.columns(2)

with left:
    st.header("📂 Dataset Summary")

    st.markdown("""
- Residential Properties of Gurgaon
- Flats and Independent Houses
- Cleaned & Feature Engineered Dataset
- Location Coordinates
- Property Amenities
- Multiple Processing Stages
""")

with right:
    st.header("🛠 Technology Stack")

    st.markdown("""
- Python
- Pandas
- NumPy
- Scikit-learn
- Streamlit
- Plotly
- Matplotlib
""")

st.markdown("---")

st.header("📝 How to Use")

st.markdown("""
### Step 1

Open **Market Analysis** from the sidebar to explore trends and gain insights into Gurgaon properties.

### Step 2

Navigate to **Price Predictor**.

### Step 3

Enter the required property details.

### Step 4

Click **Predict** to estimate the property's market price using the trained Machine Learning model.
""")

st.markdown("---")

st.header("⚙️ Project Workflow")

st.code("""
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Feature Engineering
      │
      ▼
Exploratory Data Analysis
      │
      ▼
Feature Selection
      │
      ▼
Machine Learning Model
      │
      ▼
Interactive Streamlit Application
""")

st.markdown("---")

st.header("📈 Current Project Status")

st.progress(85)

st.markdown("""
✅ Data Collection

✅ Data Cleaning

✅ Feature Engineering

✅ Exploratory Data Analysis

✅ Feature Selection

✅ Machine Learning Model

✅ Interactive Streamlit Application

🚧 Additional Features Coming Soon
""")

st.markdown("---")

st.caption(
    "Developed by **Umang Chourasia** as part of the DSMP Capstone Project."
)