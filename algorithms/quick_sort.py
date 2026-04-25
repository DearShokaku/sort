import random
from .base import SortAlgorithm

class QuickSort(SortAlgorithm):
    def __init__(self, data):
        super().__init__(data)
        self.name = "快速排序"
        self.time_complexity = "O(n log n)"
        self.space_complexity = "O(log n)"
        self.stack = [(0, len(data) - 1)]
        self.current_partition = None
        self.in_partition = False
        self.pivot_idx = 0
        self.pivot_val = 0
        self.i = 0
        self.j = 0
        self.low = 0
        self.high = 0

    def reset(self, data):
        super().reset(data)
        self.stack = [(0, len(data) - 1)]
        self.current_partition = None
        self.in_partition = False
        self.pivot_idx = 0
        self.pivot_val = 0
        self.i = 0
        self.j = 0
        self.low = 0
        self.high = 0

    def step(self):
        if self.is_sorted:
            return None

        if not self.in_partition:
            if not self.stack:
                self.is_sorted = True
                return None
            self.low, self.high = self.stack.pop()
            if self.low < self.high:
                self.pivot_idx = random.randint(self.low, self.high)
                self.data[self.pivot_idx], self.data[self.high] = self.data[self.high], self.data[self.pivot_idx]
                self.swaps += 1
                self.pivot_val = self.data[self.high]
                self.i = self.low - 1
                self.j = self.low
                self.in_partition = True
                return {"swap": [self.pivot_idx, self.high], "compare": [self.pivot_idx, self.high]}
            else:
                return {"compare": []}

        if self.j < self.high:
            self.comparisons += 1
            if self.data[self.j] <= self.pivot_val:
                self.i += 1
                if self.i != self.j:
                    self.data[self.i], self.data[self.j] = self.data[self.j], self.data[self.i]
                    self.swaps += 1
                    result = {"swap": [self.i, self.j], "compare": [self.j, self.high]}
                else:
                    result = {"compare": [self.j, self.high]}
            else:
                result = {"compare": [self.j, self.high]}
            self.j += 1
            return result
        else:
            self.i += 1
            if self.i != self.high:
                self.data[self.i], self.data[self.high] = self.data[self.high], self.data[self.i]
                self.swaps += 1
                result = {"swap": [self.i, self.high], "compare": [self.i, self.high]}
            else:
                result = {"compare": [self.i, self.high]}
            
            pi = self.i
            self.stack.append((pi + 1, self.high))
            self.stack.append((self.low, pi - 1))
            self.in_partition = False
            return result
