import matplotlib.pyplot as plt
import seaborn as plt_sns
import pandas as pd
import os
from .snitch_integration import snitch_logger

class Visualizer:
    """Class dedicated to generating analysis visualizations."""
    
    def __init__(self, df: pd.DataFrame, save_dir="graphs/"):
        self.df = df
        self.save_dir = save_dir
        os.makedirs(self.save_dir, exist_ok=True)
        # Use a modern seaborn style
        plt_sns.set_theme(style="darkgrid", palette="muted")
        
    @snitch_logger.trace_execution
    def plot_subject_performance(self):
        """Creates a bar chart for average subject marks."""
        fig, ax = plt.subplots(figsize=(8, 5))
        subjects = ['Math', 'Science', 'English']
        means = self.df[subjects].mean()
        
        plt_sns.barplot(x=subjects, y=means.values, ax=ax)
        ax.set_title("Average Subject-Wise Performance")
        ax.set_ylabel("Average Score")
        ax.set_ylim(0, 100)
        
        filepath = os.path.join(self.save_dir, "subject_performance.png")
        fig.savefig(filepath, bbox_inches='tight')
        return fig
        
    @snitch_logger.trace_execution
    def plot_attendance_vs_marks(self):
        """Creates a line/scatter graph showing impact of attendance on percentage."""
        fig, ax = plt.subplots(figsize=(8, 5))
        plt_sns.scatterplot(data=self.df, x="Attendance", y="Percentage", hue="Study_Hours", size="Study_Hours", ax=ax)
        ax.set_title("Impact of Attendance and Study Hours on Marks")
        
        filepath = os.path.join(self.save_dir, "attendance_vs_marks.png")
        fig.savefig(filepath, bbox_inches='tight')
        return fig

    @snitch_logger.trace_execution
    def plot_grade_distribution(self):
        """Creates a pie chart showing pass/fail or grades distribution."""
        fig, ax = plt.subplots(figsize=(7, 7))
        
        def get_grade(perc):
            if perc >= 80: return 'A (80-100)'
            elif perc >= 60: return 'B (60-79)'
            elif perc >= 40: return 'C (40-59)'
            return 'Fail (<40)'
            
        grades = self.df['Percentage'].apply(get_grade).value_counts()
        ax.pie(grades.values, labels=grades.index, autopct='%1.1f%%', colors=plt_sns.color_palette('pastel'))
        ax.set_title("Overall Grade Distribution")
        
        filepath = os.path.join(self.save_dir, "grade_distribution.png")
        fig.savefig(filepath, bbox_inches='tight')
        return fig
        
    @snitch_logger.trace_execution
    def plot_correlation_heatmap(self):
        """Creates a correlation heatmap between numeric variables."""
        fig, ax = plt.subplots(figsize=(8, 6))
        numeric_df = self.df[['Attendance', 'Study_Hours', 'Math', 'Science', 'English', 'Percentage']]
        
        plt_sns.heatmap(numeric_df.corr(), annot=True, cmap="coolwarm", linewidths=0.5, ax=ax)
        ax.set_title("Feature Correlation Heatmap")
        
        filepath = os.path.join(self.save_dir, "correlation_heatmap.png")
        fig.savefig(filepath, bbox_inches='tight')
        return fig
