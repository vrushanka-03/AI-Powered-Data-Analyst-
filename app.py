
import streamlit as st
import pandas as pd
import plotly.express as px

from analyzer import (
    validate_data,
    get_summary,
    detect_anomalies,
    get_top_category,
    monthly_trend
)

from ai_engine import ask_ai


# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="InsightAI - Data Analyst",
    page_icon="📊",
    layout="wide"
)

st.title("📊 InsightAI")
st.caption("Your AI-powered data analysis assistant")

# ---------------- SESSION STATE ----------------

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

if "datasets" not in st.session_state:
    st.session_state.datasets = {}


# ---------------- SIDEBAR ----------------

st.sidebar.title("⚙️ Data Workspace")

uploaded_files = st.sidebar.file_uploader(
    "Upload CSV file(s)",
    type=["csv"],
    accept_multiple_files=True
)

if uploaded_files:
    for file in uploaded_files:
        try:
            df = pd.read_csv(file)

            errors = validate_data(df)

            if errors:
                for error in errors:
                    st.sidebar.error(f"{file.name}: {error}")
            else:
                st.session_state.datasets[file.name] = df
                st.sidebar.success(f"Loaded: {file.name}")

        except Exception as e:
            st.sidebar.error(f"Could not read {file.name}: {e}")


# ---------------- DATASET SELECTION ----------------

if not st.session_state.datasets:
    st.info("👈 Upload a CSV file to get started.")

    st.markdown("""
    ### Welcome to InsightAI!

    Upload your dataset and explore:

    - Natural language data analysis
    - AI-powered business insights
    - Interactive visualizations
    - Statistical anomaly detection
    - Pandas and SQL generation
    """)

    st.stop()

selected_file = st.sidebar.selectbox(
    "Select dataset",
    list(st.session_state.datasets.keys())
)

df = st.session_state.datasets[selected_file]

# ---------------- DATASET INFORMATION ----------------

st.subheader(f"Dataset: {selected_file}")

summary = get_summary(df)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Rows", summary["rows"])
col2.metric("Total Columns", summary["columns"])
col3.metric("Missing Values", summary["missing_values"])
col4.metric("Duplicate Rows", summary["duplicates"])

# ---------------- NAVIGATION ----------------

tab1, tab2, tab3, tab4 = st.tabs([
    "📋 Data Explorer",
    "💬 AI Assistant",
    "📈 Visualizations",
    "🚨 Anomaly Detection"
])


# ---------------- TAB 1: DATA EXPLORER ----------------

with tab1:

    st.subheader("Dataset Preview")

    st.dataframe(df.head(100), use_container_width=True)

    st.subheader("Statistical Summary")

    st.dataframe(
        df.describe(include="all").T,
        use_container_width=True
    )

    st.subheader("Data Types")

    dtype_df = pd.DataFrame({
        "Column": df.columns,
        "Data Type": df.dtypes.astype(str).values,
        "Missing Values": df.isnull().sum().values
    })

    st.dataframe(dtype_df, use_container_width=True)


# ---------------- TAB 2: AI ASSISTANT ----------------

with tab2:

    st.subheader("Ask questions about your data")

    st.caption(
        "Example: Which region generated the highest revenue?"
    )

    for message in st.session_state.chat_history:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    question = st.chat_input(
        "Ask something about your dataset..."
    )

    if question:

        st.session_state.chat_history.append({
            "role": "user",
            "content": question
        })

        with st.chat_message("user"):
            st.markdown(question)

        with st.chat_message("assistant"):

            with st.spinner("Analyzing your data..."):

                try:
                    answer = ask_ai(
                        question,
                        df,
                        st.session_state.chat_history[:-1]
                    )

                    st.markdown(answer)

                except Exception as e:
                    answer = f"Analysis failed: {str(e)}"
                    st.error(answer)

        st.session_state.chat_history.append({
            "role": "assistant",
            "content": answer
        })


# ---------------- TAB 3: VISUALIZATIONS ----------------

with tab3:

    st.subheader("Interactive Data Visualization")

    numeric_cols = df.select_dtypes(
        include="number"
    ).columns.tolist()

    categorical_cols = df.select_dtypes(
        include=["object", "category"]
    ).columns.tolist()

    if numeric_cols:

        chart_type = st.selectbox(
            "Choose chart type",
            ["Bar Chart", "Line Chart", "Pie Chart", "Scatter Plot"]
        )

        if chart_type == "Pie Chart":

            if categorical_cols:
                category = st.selectbox(
                    "Select category",
                    categorical_cols
                )

                metric = st.selectbox(
                    "Select numerical value",
                    numeric_cols
                )

                chart_data = df.groupby(category)[metric].sum().reset_index()

                fig = px.pie(
                    chart_data,
                    names=category,
                    values=metric,
                    title=f"{metric} by {category}"
                )

                st.plotly_chart(fig, use_container_width=True)

            else:
                st.warning("Pie charts require a categorical column.")

        elif chart_type == "Scatter Plot":

            x_col = st.selectbox("X-axis", numeric_cols)
            y_col = st.selectbox("Y-axis", numeric_cols)

            fig = px.scatter(
                df,
                x=x_col,
                y=y_col,
                title=f"{y_col} vs {x_col}"
            )

            st.plotly_chart(fig, use_container_width=True)

        else:

            if categorical_cols:
                category = st.selectbox(
                    "Select category",
                    categorical_cols
                )

                metric = st.selectbox(
                    "Select metric",
                    numeric_cols
                )

                chart_data = df.groupby(category)[metric].sum().reset_index()

                if chart_type == "Bar Chart":
                    fig = px.bar(
                        chart_data,
                        x=category,
                        y=metric,
                        title=f"{metric} by {category}"
                    )

                else:
                    fig = px.line(
                        chart_data,
                        x=category,
                        y=metric,
                        markers=True,
                        title=f"{metric} by {category}"
                    )

                st.plotly_chart(fig, use_container_width=True)

            else:
                st.warning("This chart requires a categorical column.")

    else:
        st.warning("No numerical columns found.")


# ---------------- TAB 4: ANOMALY DETECTION ----------------

with tab4:

    st.subheader("Statistical Anomaly Detection")

    st.write(
        "Identify unusual numerical observations using "
        "Z-score based statistical analysis."
    )

    anomalies = detect_anomalies(df)

    if anomalies.empty:

        st.success("No anomalies detected.")

    else:

        st.warning(
            f"{len(anomalies)} potentially anomalous rows detected."
        )

        st.dataframe(
            anomalies,
            use_container_width=True
        )

        st.caption(
            "Rows are flagged when at least one numerical column "
            "has an absolute Z-score greater than 2."
        )


# ---------------- BUSINESS INSIGHTS ----------------

st.divider()

st.subheader("⚡ Quick Business Analysis")

if categorical_cols and numeric_cols:

    category = st.selectbox(
        "Business category",
        categorical_cols,
        key="business_category"
    )

    metric = st.selectbox(
        "Business metric",
        numeric_cols,
        key="business_metric"
    )

    if st.button("Find Top Performing Category"):

        result = get_top_category(df, category, metric)

        st.success(
            f"Top performer: {result.index[0]} "
            f"({result.iloc[0]:,.2f})"
        )

        st.dataframe(result.reset_index(), use_container_width=True)

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    "InsightAI | AI-Powered Data Analyst | Built with Python, "
    "Streamlit, Pandas and OpenAI"
)
