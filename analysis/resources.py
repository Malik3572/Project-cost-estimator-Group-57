class ResourceAnalyzer:
    def __init__(self, estimator):
        self.estimator = estimator

    def analyze_resources(self):
        if not self.estimator.tasks:
            return "No tasks to analyze."

        resource_usage = {}
        for task in self.estimator.tasks:
            for resource in task.resources:
                resource_usage[resource] = resource_usage.get(resource, 0) + 1

        return resource_usage
