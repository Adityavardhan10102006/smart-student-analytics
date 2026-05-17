import pandas as pd
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, r2_score
from .snitch_integration import snitch_logger

class PerformancePredictor:
    """Class handling the Linear Regression machine learning model."""
    
    def __init__(self, df: pd.DataFrame):
        self.df = df
        self.model = LinearRegression()
        self.is_trained = False
        
    @snitch_logger.trace_execution
    def train_model(self):
        """Trains the model to predict Percentage based on Attendance & Study_Hours."""
        X = self.df[['Attendance', 'Study_Hours']]
        y = self.df['Percentage']
        
        X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)
        
        self.model.fit(X_train, y_train)
        self.is_trained = True
        
        # Evaluate
        predictions = self.model.predict(X_test)
        mse = mean_squared_error(y_test, predictions)
        r2 = r2_score(y_test, predictions)
        
        # Log analytics
        snitch_logger.log_analytics_event("Model Trained", {
            "mse": mse,
            "r2_score": r2,
            "data_size": len(self.df)
        })
        
        return r2, mse

    @snitch_logger.trace_execution
    def predict(self, attendance: float, study_hours: float) -> float:
        """Predicts percentage for a given attendance and study hours."""
        if not self.is_trained:
            self.train_model()
            
        prediction = self.model.predict(pd.DataFrame([[attendance, study_hours]], columns=['Attendance', 'Study_Hours']))
        result = round(prediction[0], 2)
        
        snitch_logger.debugging_hook({
            "input_attendance": attendance,
            "input_hours": study_hours,
            "prediction": result
        }, "prediction_made")
        
        return result
