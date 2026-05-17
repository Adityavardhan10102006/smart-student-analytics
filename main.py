import streamlit as st
import pandas as pd
from src.data_generator import DataGenerator
from src.data_processor import DataProcessor
from src.visualizer import Visualizer
from src.predictor import PerformancePredictor
from src.snitch_integration import snitch_logger

# Setup page config
st.set_page_config(page_title="Smart Student Analytics", page_icon="🎓", layout="wide")

@st.cache_data
def initialize_data():
    """Generates and loads data with caching for UI performance."""
    try:
        dg = DataGenerator()
        dg.generate_data()
        
        dp = DataProcessor()
        df = dp.load_data()
        dp.clean_data()
        return df, dp
    except Exception as e:
        snitch_logger.logger.error("Initialization Failed", exc_info=True)
        st.error(f"Error loading system: {e}")
        return None, None

def main():
    snitch_logger.structured_log("AppLoad", "Streamlit Application Started")
    st.title("🎓 Smart Student Performance Analysis System")
    st.markdown("A purely professional B.Tech mini-project demonstration integrating Pandas, Scikit-Learn, and custom Snitch MCP tracking.")
    
    df, dp = initialize_data()
    if df is None:
        return

    # Tabs for modern UI
    tab1, tab2, tab3 = st.tabs(["📊 Dashboard & Analytics", "📈 Visualizations", "🧠 ML Predictor"])
    
    with tab1:
        st.header("Dataset Overview")
        
        # Summary Metrics
        metrics = dp.summary_metrics
        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Total Students", metrics["Total_Students"])
        col2.metric("Avg. Percentage", f"{metrics['Average_Percentage']:.2f}%")
        col3.metric("Highest Score", f"{metrics['Highest_Score']:.2f}%")
        col4.metric("Avg. Attendance", f"{metrics['Average_Attendance']:.1f}%")
        
        st.markdown("---")
        colA, colB = st.columns([2, 1])
        with colA:
            st.subheader("Student Database (Sample)")
            st.dataframe(df.head(15), use_container_width=True)
        with colB:
            st.subheader("Top 5 Performers")
            st.dataframe(dp.get_top_students(), use_container_width=True)

    with tab2:
        st.header("Graphical Data Analysis")
        viz = Visualizer(df)
        
        c1, c2 = st.columns(2)
        with c1:
            st.pyplot(viz.plot_subject_performance())
            st.pyplot(viz.plot_attendance_vs_marks())
        with c2:
            st.pyplot(viz.plot_grade_distribution())
            st.pyplot(viz.plot_correlation_heatmap())
            
    with tab3:
        st.header("Linear Regression Predictor")
        st.markdown("Uses the historical dataset to predict a student's percentage based on their attendance and study habits.")
        
        model = PerformancePredictor(df)
        r2, mse = model.train_model()
        
        st.info(f"**Model Accuracy (R² Score)**: {r2:.2f} | **MSE**: {mse:.2f}")
        
        with st.form("prediction_form"):
            st.subheader("Enter Student Details:")
            in_attendance = st.slider("Attendance (%)", min_value=0, max_value=100, value=75, step=1)
            in_study_hours = st.slider("Study Hours (Daily)", min_value=0.0, max_value=12.0, value=3.5, step=0.5)
            
            submit = st.form_submit_button("Predict Marks")
            
        if submit:
            prediction = model.predict(in_attendance, in_study_hours)
            snitch_logger.structured_log("PredictionRequested", "User ran the ML Predictor form")
            st.success(f"### Predicted Percentage: {prediction}%")
            
            if prediction > 80:
                st.balloons()

if __name__ == "__main__":
    main()
