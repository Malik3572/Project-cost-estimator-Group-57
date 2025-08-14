tests
import unittest
from task.task import Task
from estimator.estimator import CostEstimator
from analyzer.timeline import TimelineAnalyzer
from utilities.validator import validate_positive_float


class TestTask(unittest.TestCase):
    def test_task_creation(self):
        task = Task("Design", 10, 50)
        self.assertEqual(task.name, "Design")
        self.assertEqual(task.duration_days, 10)
        self.assertEqual(task.cost_per_day, 50)
        self.assertEqual(task.total_cost(), 500)

class TestCostEstimator(unittest.TestCase):
    def test_total_cost(self):
        estimator = CostEstimator()
        estimator.add_task(Task("Planning", 5, 100))
        estimator.add_task(Task("Development", 10, 200))
        self.assertEqual(estimator.total_project_cost(), 2500)

class TestTimelineAnalyzer(unittest.TestCase):
    def test_estimated_duration(self):
        tasks = [
            Task("Research", 3, 100),
            Task("Implementation", 7, 200)
        ]
        analyzer = TimelineAnalyzer(tasks)
        self.assertEqual(analyzer.estimated_duration(), 10)

class TestValidator(unittest.TestCase):
    def test_validate_positive_float(self):
        self.assertTrue(validate_positive_float("10"))
        self.assertFalse(validate_positive_float("-5"))
        self.assertFalse(validate_positive_float("abc"))


if __name__ == '__main__':
    unittest.main()