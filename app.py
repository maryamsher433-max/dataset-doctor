import matplotlib.pyplot as plt
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Dataset Doctor", layout="wide")
st.title("🩺 Dataset Doctor — AI/ML Dataset Checker")
st.write("Upload a CSV dataset to inspect data quality, missing values, duplicates, and distributions.")

uploaded_file = st.file_uploader("Upload CSV file", type=["csv"])

if uploaded_file is not None:
    df = pd.read_csv(uploaded_file)

    # Top metrics
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Rows", df.shape[0])
    c2.metric("Columns", df.shape[1])
    c3.metric("Missing Cells", int(df.isna().sum().sum()))
    c4.metric("Duplicate Rows", int(df.duplicated().sum()))

    st.subheader("Dataset Preview")
    st.dataframe(df.head(20), use_container_width=True)

    col_left, col_right = st.columns(2)

    with col_left:
        st.subheader("Column Info & Missing Values")
        info_df = pd.DataFrame({
            "dtype": df.dtypes.astype(str),
            "missing_count": df.isna().sum().values,
            "missing_%": (df.isna().mean().values * 100).round(2),
            "unique_values": df.nunique(dropna=True).values,
        })
        st.dataframe(info_df, use_container_width=True)

    with col_right:
        st.subheader("Quality Report")
        issues = []
        missing_cols = df.columns[df.isna().any()].tolist()
        if missing_cols:
            issues.append(f"Missing values found in: {', '.join(missing_cols)}")
        dup_count = int(df.duplicated().sum())
        if dup_count > 0:
            issues.append(f"{dup_count} duplicate row(s) detected")
        constant_cols = [col for col in df.columns if df[col].nunique(dropna=False) <= 1]
        if constant_cols:
            issues.append(f"Constant/single-value columns: {', '.join(constant_cols)}")

        if issues:
            for item in issues:
                st.warning(item)
        else:
            st.success("No major data quality issues detected.")

    st.subheader("Summary Statistics (Numeric)")
    numeric_cols = df.select_dtypes(include="number").columns.tolist()
    if numeric_cols:
        st.dataframe(df[numeric_cols].describe().T, use_container_width=True)

        selected_col = st.selectbox("Select a numeric column for histogram", numeric_cols)
        fig, ax = plt.subplots()
        ax.hist(df[selected_col].dropna(), bins=15)
        ax.set_xlabel(selected_col)
        ax.set_ylabel("Count")
        ax.set_title(f"Distribution of {selected_col}")
        st.pyplot(fig)
    else:
        st.info("No numeric columns found for histograms.")