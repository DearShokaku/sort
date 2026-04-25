from .base import SortAlgorithm

class SelectionSort(SortAlgorithm):
    def __init__(self, data):
        super().__init__(data)
        self.name = "选择排序"
        self.time_complexity = "O(n²)"
        self.space_complexity = "O(1)"
        self.i = 0
        self.j = 0
        self.min_idx = 0
        self.max_i = len(data)

    def reset(self, data):
        super().reset(data)
        self.i = 0
        self.j = 0
        self.min_idx = 0
        self.max_i = len(data)

    def step(self):
        if self.is_sorted:
            return None

        if self.i >= self.max_i - 1:
            self.is_sorted = True
            return None

        if self.j == 0 and self.i < self.max_i:
            self.min_idx = self.i
            self.j = self.i + 1

        if self.j < self.max_i:
            self.comparisons += 1
            if self.data[self.j] < self.data[self.min_idx]:
                self.min_idx = self.j
            result = {"compare": [self.j, self.min_idx]}
            self.j += 1
            return result
        else:
            if self.min_idx != self.i:
                self.data[self.i], self.data[self.min_idx] = self.data[self.min_idx], self.data[self.i]
                self.swaps += 1
                result = {"swap": [self.i, self.min_idx], "compare": [self.i, self.min_idx]}
            else:
                result = {"compare": [self.i, self.min_idx]}
            self.i += 1
            self.j = 0
            return result
