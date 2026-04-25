class SortAlgorithm:
    def __init__(self, data):
        self.data = data
        self.comparisons = 0
        self.swaps = 0
        self.is_sorted = False
        self.name = "Base Sort Algorithm"
        self.time_complexity = "O(n²)"
        self.space_complexity = "O(1)"

    def sort(self):
        pass

    def step(self):
        pass

    def reset(self, data):
        self.data = data.copy()
        self.comparisons = 0
        self.swaps = 0
        self.is_sorted = False

    def get_info(self):
        return {
            "name": self.name,
            "comparisons": self.comparisons,
            "swaps": self.swaps,
            "time_complexity": self.time_complexity,
            "space_complexity": self.space_complexity,
            "is_sorted": self.is_sorted
        }
