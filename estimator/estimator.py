from task.task import Task

class ProjectEstimator:
    def __init__(self):
        self.tasks = []

    def add_task(self, name, duration, cost, resources):
        task = Task(name, duration, cost, resources)
        self.tasks.append(task)

    def total_cost(self):
        return sum(task.cost for task in self.tasks)

    def total_duration(self):
        return sum(task.duration for task in self.tasks)

    def list_tasks(self):
        return [str(task) for task in self.tasks]

    def find_task(self, name):
        for task in self.tasks:
            if task.name.lower() == name.lower():
                return task
        return None

    def update_task(self, name, **kwargs):
        task = self.find_task(name)
        if task:
            task.update_task(**kwargs)
            return True
        return False

    def mark_task_completed(self, name):
        task = self.find_task(name)
        if task:
            task.mark_completed()
            return True
        return False
