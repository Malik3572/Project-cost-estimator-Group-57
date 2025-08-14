class ProjectReport:
    def __init__(self, estimator):
        self.estimator = estimator

    def generate_summary(self):
        summary = []
        summary.append("PROJECT REPORT")
        summary.append("====================")
        summary.append(f"Total Tasks: {len(self.estimator.tasks)}")
        summary.append(f"Total Duration: {self.estimator.total_duration()} days")
        summary.append(f"Total Cost: ₦{self.estimator.total_cost()}")
        summary.append("\nTASK DETAILS:")
        for task in self.estimator.tasks:
            summary.append(str(task))
        return "\n".join(summary)
