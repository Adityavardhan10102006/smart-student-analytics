import pandas as pd
from .snitch_integration import snitch_logger

class DataProcessor:
    """Class to clean and analyze the student dataset."""
    
    def __init__(self, data_path="data/students_data.csv"):
        self.data_path = data_path
        self.df = None

    @snitch_logger.trace_execution
    def load_data(self) -> pd.DataFrame:
        """Loads data into memory with exception handling."""
        try:
            self.df = pd.read_csv(self.data_path)
            snitch_logger.structured_log("DataLoad", f"Successfully loaded {len(self.df)} rows from {self.data_path}")
            return self.df
        except FileNotFoundError as e:
            snitch_logger.logger.error("Dataset not found", exc_info=True)
            raise e
        except Exception as e:
            snitch_logger.logger.error("Error reading dataset", exc_info=True)
            raise e

    @snitch_logger.trace_execution
    def clean_data(self) -> pd.DataFrame:
        """Handles missing values, though mock data won't have them."""
        if self.df is None:
            self.load_data()
        
        initial_rows = len(self.df)
        self.df = self.df.dropna()
        dropped = initial_rows - len(self.df)
        
        if dropped > 0:
            snitch_logger.structured_log("DataClean", f"Dropped {dropped} rows with missing values.")
            
        return self.df
        
    @property
    def summary_metrics(self) -> dict:
        """Calculate and return key statistics."""
        if self.df is None:
            self.load_data()
            self.clean_data()
        
        metrics = {
            "Total_Students": len(self.df),
            "Average_Percentage": self.df["Percentage"].mean(),
            "Highest_Score": self.df["Percentage"].max(),
            "Lowest_Score": self.df["Percentage"].min(),
            "Average_Attendance": self.df["Attendance"].mean(),
            "Average_Math": self.df["Math"].mean(),
            "Average_Science": self.df["Science"].mean(),
            "Average_English": self.df["English"].mean()
        }
        
        snitch_logger.debugging_hook(metrics, "summary_metrics_calculated")
        return metrics

    def get_subject_performance(self) -> pd.Series:
        """Returns subject-wise averages."""
        if self.df is None:
            self.load_data()
        return self.df[["Math", "Science", "English"]].mean()
        
    def get_top_students(self, n=5) -> pd.DataFrame:
        if self.df is None:
            self.load_data()
        return self.df.nlargest(n, 'Percentage')[['Name', 'Percentage', 'Attendance']]
