from task.task import Task
from estimator.estimator import ProjectEstimator
from analyzer.timeline import TimelineAnalyzer
from analyzer.risk import RiskAnalyzer
from analyzer.resource import ResourceAnalyzer
from report.report import ProjectReport
from utilities.filehandler import FileHandler
from utilities.validator import Validator

def main():
    estimator = ProjectEstimator()
    filename = "data/tasks.json"

    while True:
        print("\n--- PROJECT COST ESTIMATOR & TIMELINE ANALYZER ---")
        print("1. Add Task")
        print("2. View Tasks")
        print("3. Analyze Timeline")
        print("4. Assess Risks")
        print("5. Analyze Resources")
        print("6. Save Tasks to File")
        print("7. Load Tasks from File")
        print("8. Generate Project Report")
        print("9. Exit")

        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Task name: ").strip()
            duration = input("Task duration (days): ").strip()
            cost = input("Task cost (₦): ").strip()
            resources = input("Resources (comma separated): ").strip().split(",")

            if not Validator.validate_non_empty_string(name):
                print("Invalid task name.")
                continue
            if not Validator.validate_positive_number(duration):
                print("Invalid duration.")
                continue
            if not Validator.validate_positive_number(cost):
                print("Invalid cost.")
                continue

            task = Task(name, int(duration), float(cost), [r.strip() for r in resources if r.strip()])
            estimator.add_task(task)
            print("Task added successfully.")

        elif choice == "2":
            if not estimator.tasks:
                print("No tasks available.")
            else:
                for t in estimator.tasks:
                    print(t)

        elif choice == "3":
            print("Total Duration:", TimelineAnalyzer(estimator).calculate_total_duration(), "days")

        elif choice == "4":
            risks = RiskAnalyzer(estimator).assess_risks()
            if isinstance(risks, list):
                for r in risks:
                    print(r)
            else:
                print(risks)

        elif choice == "5":
            resources = ResourceAnalyzer(estimator).analyze_resources()
            if isinstance(resources, dict):
                for res, count in resources.items():
                    print(f"{res}: used in {count} tasks")
            else:
                print(resources)

        elif choice == "6":
            data = [t.to_dict() for t in estimator.tasks]
            result = FileHandler.save_to_file(data, filename)
            print("Tasks saved." if result is True else result)

        elif choice == "7":
            loaded_data = FileHandler.load_from_file(filename)
            estimator.tasks = [Task.from_dict(d) for d in loaded_data]
            print("Tasks loaded from file.")

        elif choice == "8":
            print(ProjectReport(estimator).generate_summary())

        elif choice == "9":
            print("Exiting...")
            break

        else:
            print("Invalid choice.")

if __name__ == "__main__":
    main()
