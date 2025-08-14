class RiskAnalyzer:
    def __init__(self, estimator):
        self.estimator = estimator

    def assess_risks(self):
        if not self.estimator.tasks:
            return "No tasks to assess."

        risks = []
        for task in self.estimator.tasks:
            if task.duration > 10:
                risks.append(f"Task '{task.name}' might cause delays (duration: {task.duration} days).")
            if task.cost > 10000:
                risks.append(f"Task '{task.name}' is high-cost (₦{task.cost}).")
        return risks if risks else ["No major risks detected."]
