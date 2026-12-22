import random

class Proc:
    def __init__(self, max_resources):
        self.max_resources = max_resources
        self.held_resources = 0
        self.running = True

    # The OS can grant a request for resources through this method
    def add_resources(self, r):
        self.held_resources += r

    def get_max_resources(self):
        return self.max_resources

    def get_held_resources(self):
        return self.held_resources

    # OS polls the process to know how many resources it wants to request.
    # Will only request up to the currently available amount, will not bother
    # with requests it knows it can't be granted.
    def resource_request(self, available):
        if self.running:
            # For simplicity we assume a process will only complete when it has acquired
            # the maximum resources it can need even though in reality a process can complete
            # without the full amount. If all resources are held, complete with some probability.
            if self.held_resources == self.max_resources and random.random() < 0.65:
                self.running = False
                curr_held = self.held_resources
                self.held_resources = 0  # Relinquish all resources, reset held_resources
                return -curr_held  # Let OS know it can have back the resources
            else:
                # request a random number of resources up to the max, or the available number
                return min(random.randint(0, self.max_resources - self.held_resources), available)
        else:  # not running, restart the process with some probability
            if random.random() < 0.2:
                self.running = True
            return 0