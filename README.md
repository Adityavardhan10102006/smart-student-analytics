# 🎓 Smart Student Performance Analysis System

A comprehensive, beginner-friendly yet highly professional Python project intended for B.Tech students. This system analyzes student performance data using **Pandas**, visualizes statistics with **Matplotlib/Seaborn**, runs predictive models using **Scikit-Learn (Linear Regression)**, and presents everything via an interactive **Streamlit** Web Dashboard. 

Additionally, it integrates a custom module (`SnitchMCP`) simulating an MCP logging interface for performance tracking, analytics, and debugging hooks.

## 🚀 Features

1. **Auto Data Generator**: Automatically seeds `students_data.csv` if missing.
2. **Data Processor**: Cleans data and calculates core metrics (Avg, Max, Min, Subject-wise means).
3. **Analytics Dashboard**: Interactive Streamlit UI displaying clean tables and metrics.
4. **Visualizations**: Auto-exports and displays subject performance, attendance impact, grade pie charts, and correlation heatmaps.
5. **Machine Learning Model**: Built-in Linear Regression predictor that forecasts percentage based on Attendance and Study Hours.
6. **Snitch MCP Integration**: Subsystem generating runtime tracking, error tracing, and structured JSON logs.

## 📁 Project Structure

```text
smart-student-analytics/
├── data/                       # Stores the generated students_data.csv
├── graphs/                     # Exported image files of generated plots
├── reports/                    # Log files and generated text reports
├── src/                        # Core Application Code
│   ├── data_generator.py       # Mock data generator
│   ├── data_processor.py       # Pandas operations 
│   ├── predictor.py            # Scikit-learn Linear Regression model
│   ├── snitch_integration.py   # Custom Snitch MCP Hooks for tracking and trace logging
│   └── visualizer.py           # Matplotlib & Seaborn generation code
├── main.py                     # Streamlit frontend application payload
├── requirements.txt            # System dependencies
└── README.md                   # This file
```

## 🛠️ Setup Instructions

Ensure you have Python 3.8+ installed on your system.

1. **Clone the repository or navigate to the directory**:
   ```bash
   cd smart-student-analytics
   ```

2. **Install the dependencies**:
   It is highly recommended to use a virtual environment.
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Dashboard**:
   Because the project uses Streamlit, you must run it through the Streamlit CLI.
   ```bash
   streamlit run main.py
   ```
   *The system will automatically generate the mock dataset if it does not exist.*

## 📸 Screenshots

*(Replace these placeholders with actual screenshots after running the app)*

### 1. Main Dashboard & Data View
*Placeholder image: Insert Image Here*

### 2. Analytical Visualizations
*Placeholder image: Insert Image Here*

### 3. ML Prediction Results
*Placeholder image: Insert Image Here*

---
**Authored for Academic Excellence** | Focus: Python, Data Science, Data Visualization, UI Dashboarding.
