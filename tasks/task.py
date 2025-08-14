class Task:
    def __init__(self, name, duration, cost, resources):
        self.name = name
        self.duration = duration  # in days
        self.cost = cost  # in currency
        self.resources = resources  # list of resources
        self.completed = False

    def mark_completed(self):
        self.completed = True

    def update_task(self, name=None, duration=None, cost=None, resources=None):
        if name:
            self.name = name
        if duration:
            self.duration = duration
        if cost:
            self.cost = cost
        if resources:
            self.resources = resources

    def __str__(self):
        status = "Completed" if self.completed else "Pending"
        return f"Task: {self.name}, Duration: {self.duration} days, Cost: {self.cost}, Resources: {', '.join(self.resources)}, Status: {status}"
