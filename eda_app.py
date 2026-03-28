import streamlit as st
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt
import plotly.express as px

# Set page config
st.set_page_config(page_title="Auto EDA Tool", page_icon="📊", layout="wide")

st.title("📊 Automated Exploratory Data Analysis (EDA) Tool")
st.markdown("Upload a CSV file to automatically analyze and visualize your data.")

# Sidebar for Navigation & Upload
st.sidebar.header("📂 Data Source")
upload_type = st.sidebar.radio("Choose Data Source:", ("Upload CSV", "Use Sample Data (Titanic)"))

df = None

# --- STEP 1: LOAD DATA ---
if upload_type == "Upload CSV":
    uploaded_file = st.sidebar.file_uploader("Upload your CSV file", type=["csv"])
    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
else:
    # Load default sample data
    df = pd.read_csv('https://raw.githubusercontent.com/datasciencedojo/datasets/master/titanic.csv')
    st.sidebar.success("Loaded Titanic Sample Dataset!")

# If data is loaded successfully
if df is not None:
    
    # Sidebar navigation
    st.sidebar.header("🔍 Navigation")
    app_mode = st.sidebar.radio("Choose Analysis:", ["Data Overview", "Summary Statistics", "Interactive Visualizations"])

    # ---------------------------------------------------------
    # 📋 SECTION 1: DATA OVERVIEW
    # ---------------------------------------------------------
    if app_mode == "Data Overview":
        st.header("📋 Data Overview")
        
        col1, col2, col3 = st.columns(3)
        col1.metric("Total Rows", df.shape[0])
        col2.metric("Total Columns", df.shape[1])
        col3.metric("Duplicate Rows", df.duplicated().sum())

        st.subheader("👀 Preview Data (Head/Tail)")
        rows = st.slider("Select number of rows to preview:", 5, 50, 5)
        
        tab1, tab2 = st.tabs(["First Rows (Head)", "Last Rows (Tail)"])
        with tab1:
            st.dataframe(df.head(rows))
        with tab2:
            st.dataframe(df.tail(rows))

        st.subheader("🏷️ Column Data Types")
        dtype_df = pd.DataFrame(df.dtypes, columns=["Data Type"]).astype(str)
        st.dataframe(dtype_df)

    # ---------------------------------------------------------
    # 🔢 SECTION 2: SUMMARY STATISTICS
    # ---------------------------------------------------------
    elif app_mode == "Summary Statistics":
        st.header("🔢 Summary Statistics")

        st.subheader("📊 Numerical Statistics")
        numerical_df = df.select_dtypes(include=['float64', 'int64'])
        if not numerical_df.empty:
            st.dataframe(numerical_df.describe())
        else:
            st.write("No numerical columns found.")

        st.subheader("🔤 Categorical Statistics")
        categorical_df = df.select_dtypes(include=['object'])
        if not categorical_df.empty:
            st.dataframe(categorical_df.describe())
        else:
            st.write("No categorical columns found.")

        # Missing Values
        st.subheader("❓ Missing Values")
        missing_values = df.isnull().sum()
        missing_df = pd.DataFrame({'Column': missing_values.index, 'Missing Values': missing_values.values})
        missing_df = missing_df[missing_df['Missing Values'] > 0]

        if not missing_df.empty:
            st.write(missing_df)
            # Bar plot for missing values using Plotly
            fig = px.bar(missing_df, x='Column', y='Missing Values', title="Missing Values per Column")
            st.plotly_chart(fig)
        else:
            st.success("🎉 Zero missing values found!")

    # ---------------------------------------------------------
    # 📈 SECTION 3: VISUALIZATIONS
    # ---------------------------------------------------------
    elif app_mode == "Interactive Visualizations":
        st.header("📈 Interactive Visualizations")

        # Get column types
        numeric_cols = df.select_dtypes(include=['float64', 'int64']).columns.tolist()
        categorical_cols = df.select_dtypes(include=['object', 'category']).columns.tolist()

        viz_type = st.selectbox("Select Chart Type:", ["Distribution (Histogram)", "Correlation Heatmap", "Scatter Plot (Relationship)"])

        # Chart 1: Histogram
        if viz_type == "Distribution (Histogram)":
            selected_col = st.selectbox("Select Column to plot distribution:", numeric_cols)
            if selected_col:
                fig = px.histogram(df, x=selected_col, nbins=30, marginal="box", title=f"Distribution of {selected_col}")
                st.plotly_chart(fig)

        # Chart 2: Correlation Heatmap
        elif viz_type == "Correlation Heatmap":
            if len(numeric_cols) > 1:
                st.subheader("Heatmap of Numerical Columns")
                corr = df[numeric_cols].corr()
                
                fig, ax = plt.subplots(figsize=(10, 6))
                sns.heatmap(corr, annot=True, cmap="coolwarm", fmt=".2f", ax=ax)
                st.pyplot(fig)
            else:
                st.warning("Need at least two numerical columns to calculate correlation.")

        # Chart 3: Scatter Plot
        elif viz_type == "Scatter Plot (Relationship)":
            if len(numeric_cols) >= 2:
                col_x = st.selectbox("Select X-axis (Numerical):", numeric_cols)
                col_y = st.selectbox("Select Y-axis (Numerical):", numeric_cols)
                
                color_by = None
                if categorical_cols:
                    if st.checkbox("Color by a category?"):
                        color_by = st.selectbox("Select Categorical Column for color:", categorical_cols)

                fig = px.scatter(df, x=col_x, y=col_y, color=color_by, title=f"{col_x} vs {col_y}")
                st.plotly_chart(fig)
            else:
                st.warning("Need at least two numerical columns for a scatter plot.")

else:
    st.info("Please upload a CSV file or use the sample dataset to get started!")