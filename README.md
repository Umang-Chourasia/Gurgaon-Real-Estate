# Gurgaon Real Estate Intelligence Platform

An end-to-end Machine Learning application for analyzing the Gurgaon residential real estate market and predicting property prices through an interactive Streamlit interface.

The project demonstrates the complete data science workflow, including data preprocessing, exploratory data analysis, feature engineering, model selection, and price prediction. It enables users to explore market trends through interactive visualizations and estimate residential property prices using a trained Machine Learning model.

---

## Features

- Predict residential property prices using a Random Forest Regressor.
- Explore the Gurgaon real estate market through interactive visualizations.
- Analyze pricing trends across different sectors.
- Study relationships between property characteristics and market prices.
- Compare property distributions using interactive charts.
- User-friendly Streamlit interface for market exploration and price prediction.

---

# Application Preview

## Home Page

The landing page provides an overview of the project, available modules, dataset summary, technology stack, and workflow.

![Home Page](assets/Home.png)

---

## Market Analysis

An interactive geographical visualization showing the distribution of residential properties across Gurgaon along with the price per square foot.

![Market Map](assets/Market Map.png)

---

### Area vs Price Analysis

Analyze the relationship between built-up area and property prices for different property types.

![Area vs Price](assets/Area vs Price.png)

---

### BHK Distribution

Explore the distribution of different BHK configurations within a selected sector.

![BHK Distribution](assets/BHK pie chart.png)

---

### Property Price Distribution

Compare the price distribution of flats and independent houses.

![Price Distribution](assets/Diatribution.png)

---

## Price Prediction

Estimate the market value of a residential property by providing property details such as:

- Property Type
- Sector
- Bedrooms
- Bathrooms
- Balconies
- Built-up Area
- Furnishing Status
- Luxury Category
- Floor Category
- Store Room
- Servant Room

The application predicts the estimated property price along with an expected price range.

![Price Prediction](assets/Price Prediction.png)

---

# Dataset Overview

The project uses a curated dataset of residential properties in Gurgaon.

| Attribute | Details |
|-----------|----------|
| Total Records | ~3,500 |
| Features | 13 |
| Property Types | Flats & Independent Houses |
| Processing | Data Cleaning, Feature Engineering, Feature Encoding & Feature Selection |

The dataset was processed through multiple stages before model development, including:

- Data Cleaning
- Missing Value Handling
- Outlier Treatment
- Exploratory Data Analysis
- Feature Engineering
- Feature Encoding
- Feature Selection

---

# Machine Learning Pipeline

The project follows the complete machine learning workflow shown below.

```text
Raw Dataset
      │
      ▼
Data Cleaning
      │
      ▼
Exploratory Data Analysis
      │
      ▼
Feature Engineering
      │
      ▼
Feature Selection
      │
      ▼
Model Selection
      │
      ▼
Random Forest Regressor
      │
      ▼
Price Prediction
      │
      ▼
Interactive Streamlit Application
```

---

# Model Performance

### Model

- Random Forest Regressor

### Evaluation Strategy

- K-Fold Cross Validation

### Performance Metrics

| Metric | Score |
|---------|------:|
| R² Score | **0.91** |
| Mean Absolute Error (MAE) | **0.44 Cr** |

The model demonstrates strong predictive performance while maintaining good generalization through K-Fold Cross Validation.
---

# Project Structure

```
Gurgaon-Real-Estate
│
├── assets/                         # Application screenshots
│
├── data/                           # Processed datasets used by the application
│
├── pages/
│   ├── Market Analysis.py
│   └── Price Predictor.py
│
├── 0.eda-pandas-profiling.ipynb
├── 1.data-preprocessing-flats.ipynb
├── 1.data-preprocessing-houses.ipynb
├── 1.data-preprocessing-level-2.ipynb
├── 2.merge-flats-and-house.ipynb
├── 2.feature-engineering.ipynb
├── 3.eda-univariate-analysis.ipynb
├── 4.eda-multivariate-analysis.ipynb
├── 5.outlier-treatment.ipynb
├── 6.missing-value-imputation.ipynb
├── 7.feature-selection-and-feature-engineering.ipynb
├── 8.feature-selection.ipynb
├── 9.baseline-model.ipynb
├── 10.model-selection.ipynb
├── 11.data-visualization.ipynb
├── 13.insights-module.ipynb
│
├── Home.py
├── requirements.txt
├── README.md
└── .gitignore
```

---

# Technology Stack

| Category | Technologies |
|-----------|--------------|
| Programming Language | Python |
| Data Analysis | Pandas, NumPy |
| Data Visualization | Matplotlib, Seaborn, Plotly |
| Machine Learning | Scikit-learn, Random Forest |
| Feature Engineering | Category Encoders |
| Statistical Analysis | SciPy, StatsModels |
| Web Framework | Streamlit |

---

# Installation

Clone the repository.

```bash
git clone https://github.com/Umang-Chourasia/Gurgaon-Real-Estate.git
```

Move to the project directory.

```bash
cd Gurgaon-Real-Estate
```

Create a virtual environment (Recommended).

### Windows

```bash
python -m venv .venv
.venv\Scripts\activate
```

### macOS / Linux

```bash
python3 -m venv .venv
source .venv/bin/activate
```

Install all required dependencies.

```bash
pip install -r requirements.txt
```

---

# Running the Application

Launch the Streamlit application.

```bash
streamlit run Home.py
```

After Streamlit starts, open the local URL shown in the terminal (typically `http://localhost:8501`).

---

# Project Workflow

```
Data Collection
        │
        ▼
Data Cleaning
        │
        ▼
Exploratory Data Analysis
        │
        ▼
Feature Engineering
        │
        ▼
Feature Selection
        │
        ▼
Model Training
        │
        ▼
Model Evaluation
        │
        ▼
Streamlit Application
```

---

# Future Improvements

The project will continue to be enhanced with additional functionality.

Planned improvements include:

- Insights Module
- Additional interactive market insights
- More visualization dashboards
- Further model optimization and experimentation

---

# Author

**Umang Chourasia**

GitHub: https://github.com/Umang-Chourasia

---

# Acknowledgements

This project was developed as part of the **Data Science Mentorship Program (DSMP)** to demonstrate an end-to-end machine learning workflow on a real-world residential real estate dataset.

---