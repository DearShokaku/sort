from .base import SortAlgorithm

class BubbleSort(SortAlgorithm):
    def __init__(self, data):
        super().__init__(data)
        self.name = "冒泡排序"
        self.time_complexity = "O(n²)"
        self.space_complexity = "O(1)"
        self.i = 0
        self.j = 0
        self.max_i = len(data) - 1
        self.has_swapped = False

    def reset(self, data):
        super().reset(data)
        self.i = 0
        self.j = 0
        self.max_i = len(data) - 1
        self.has_swapped = False

    def step(self):
        if self.is_sorted:
            return None

        if self.i >= self.max_i:
            self.is_sorted = True
            return None

        if self.j == 0:
            self.has_swapped = False

        if self.j < self.max_i - self.i:
            self.comparisons += 1
            if self.data[self.j] > self.data[self.j + 1]:
                self.data[self.j], self.data[self.j + 1] = self.data[self.j + 1], self.data[self.j]
                self.swaps += 1
                self.has_swapped = True
                result = {"swap": [self.j, self.j + 1], "compare": [self.j, self.j + 1]}
            else:
                result = {"compare": [self.j, self.j + 1]}
            self.j += 1
            return result
        else:
            if not self.has_swapped:
                self.is_sorted = True
                return None
            
            self.i += 1
            self.j = 0
            return {"compare": []}
