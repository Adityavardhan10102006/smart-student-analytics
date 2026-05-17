import pandas as pd
import numpy as np
import os
from .snitch_integration import snitch_logger

class DataGenerator:
    """Class to auto-generate mock student data if missing."""
    
    def __init__(self, data_path="data/students_data.csv"):
        self.data_path = data_path

    @snitch_logger.trace_execution
    def generate_data(self, num_samples=100) -> str:
        """Generates mock student data and saves it to a CSV file."""
        if os.path.exists(self.data_path):
            snitch_logger.structured_log("DataCheck", f"Dataset already exists at {self.data_path}.")
            return self.data_path

        snitch_logger.structured_log("DataGenerationStart", f"Generating {num_samples} records of mock data.")
        
        np.random.seed(42)  # For reproducibility

        student_ids = [f"STU{str(i).zfill(3)}" for i in range(1, num_samples + 1)]
        first_names = ["John", "Alice", "Bob", "Emma", "Charlie", "David", "Eva", "Frank", "Grace", "Liam"]
        last_names = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller", "Davis", "Martinez", "Lopez"]
        
        names = [f"{np.random.choice(first_names)} {np.random.choice(last_names)}" for _ in range(num_samples)]
        
        # Generates realistic attendance (60-100)
        attendance = np.random.randint(60, 101, num_samples)
        
        # Generate study hours (correlated a bit with attendance)
        study_hours = np.round(np.random.uniform(1.0, 5.0, num_samples) + (attendance - 60) * 0.05, 1)
        study_hours = np.clip(study_hours, 1.0, 10.0)
        
        # Generation correlated with study hours and attendance
        math_score = np.clip(np.random.normal(loc=50 + study_hours * 5 + (attendance - 60) * 0.4, scale=10), 0, 100)
        science_score = np.clip(np.random.normal(loc=55 + study_hours * 4 + (attendance - 60) * 0.3, scale=12), 0, 100)
        english_score = np.clip(np.random.normal(loc=60 + study_hours * 3 + (attendance - 60) * 0.2, scale=15), 0, 100)
        
        df = pd.DataFrame({
            "Student_ID": student_ids,
            "Name": names,
            "Attendance": attendance,
            "Study_Hours": study_hours,
            "Math": np.round(math_score).astype(int),
            "Science": np.round(science_score).astype(int),
            "English": np.round(english_score).astype(int)
        })
        
        # Calculate derived metrics
        df["Total"] = df["Math"] + df["Science"] + df["English"]
        df["Percentage"] = np.round(df["Total"] / 3.0, 2)
        
        os.makedirs(os.path.dirname(self.data_path), exist_ok=True)
        df.to_csv(self.data_path, index=False)
        
        snitch_logger.log_analytics_event("Dataset Generated", {
            "num_rows": len(df),
            "file_path": self.data_path
        })
        
        return self.data_path

if __name__ == "__main__":
    dg = DataGenerator("../data/students_data.csv")
    dg.generate_data()
