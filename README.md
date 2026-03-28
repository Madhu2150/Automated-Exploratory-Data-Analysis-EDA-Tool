# 📊 Automated Exploratory Data Analysis (EDA) Tool

<!-- LIVE DEMO BADGE AT THE TOP -->
[![Streamlit App](https://static.streamlit.io/badges/streamlit_badge_shadow.svg)]
[![Python](https://img.shields.io/badge/Python-3.8%2B-blue.svg)](https://www.python.org/)

An interactive web application built with Python and Streamlit that automates the Exploratory Data Analysis (EDA) process. Users can upload any CSV file or use the built-in Titanic dataset to instantly generate data summaries, statistics, and interactive visualizations.

---

## 🔗 Live Demo
Check out the live interactive app here: 
### 👉 [Launch Automated EDA Tool](http://localhost:8501/)

---

## ✨ Features

- 📂 **Flexible Data Loading:** Upload your own CSV file or test using the pre-loaded Titanic dataset.
- 📋 **Data Overview:** View dimensions, data types, duplicate counts, and preview head/tail rows dynamically.
- 🔢 **Summary Statistics:** Automatic separation and profiling of numerical and categorical data.
- ❓ **Missing Value Profiling:** Visual graph and table analysis of null data.
- 📈 **Interactive Visualizations (Plotly & Seaborn):**
  - **Distribution Plots:** Zoomable histograms with box-plot margins.
  - **Correlation Heatmaps:** See how numerical variables relate to each other.
  - **Dynamic Scatter Plots:** Multi-axis selection with optional categorical color encoding.

---

## 🚀 How to Run Locally

### 1. Clone the repository
```bash
git clone https://github.com/Madhu2150/Automated-Exploratory-Data-Analysis-EDA-Tool.git
cd Automated-Exploratory-Data-Analysis-EDA-Tool

### 2. Install dependencies
It is recommended to use a virtual environment.
```bash
pip install -r requirements.txt

### 3. Run the application
```bash
python -m streamlit run eda_app.py