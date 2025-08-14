class TimelineAnalyzer:
    def __init__(self, estimator):
        self.estimator = estimator

    def calculate_timeline(self):
        total_days = self.estimator.total_duration()
        return f"Estimated project timeline: {total_days} days"

    def critical_path_analysis(self):
        # Placeholder for a real critical path method (CPM)
        if not self.estimator.tasks:
            return "No tasks to analyze."
        longest_task = max(self.estimator.tasks, key=lambda t: t.duration)
        return f"Critical Path Task: {longest_task.name} ({longest_task.duration} days)"
