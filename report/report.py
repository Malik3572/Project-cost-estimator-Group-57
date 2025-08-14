report
# report/report.py

class ReportGenerator:
    def __init__(self, tasks, timeline_analysis, risk_assessment, resource_summary):
        self.tasks = tasks
        self.timeline_analysis = timeline_analysis
        self.risk_assessment = risk_assessment
        self.resource_summary = resource_summary

    def generate_summary(self):
        print("\n========== PROJECT SUMMARY REPORT ==========")
        print(f"Total Tasks: {len(self.tasks)}")
        print(f"Total Estimated Time: {self.timeline_analysis['total_duration']} days")
        print(f"Estimated Completion Date: {self.timeline_analysis['estimated_completion']}")
        print(f"Project Risk Level: {self.risk_assessment['risk_level']}")
        print("\n--- Resource Allocation ---")
        for resource, data in self.resource_summary.items():
            print(f"{resource}: {data['count']} task(s), ₦{data['total_cost']} total cost")
        print("============================================\n")