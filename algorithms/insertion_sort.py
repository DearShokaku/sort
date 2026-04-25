from .base import SortAlgorithm

class InsertionSort(SortAlgorithm):
    def __init__(self, data):
        super().__init__(data)
        self.name = "插入排序"
        self.time_complexity = "O(n²)"
        self.space_complexity = "O(1)"
        self.i = 1
        self.key = 0
        self.j = 0
        self.in_insertion = False
        self.max_i = len(data)

    def reset(self, data):
        super().reset(data)
        self.i = 1
        self.key = 0
        self.j = 0
        self.in_insertion = False
        self.max_i = len(data)

    def step(self):
        if self.is_sorted:
            return None

        if self.i >= self.max_i:
            self.is_sorted = True
            return None

        if not self.in_insertion:
            self.key = self.data[self.i]
            self.j = self.i - 1
            self.in_insertion = True

        if self.j >= 0 and self.data[self.j] > self.key:
            self.comparisons += 1
            self.data[self.j + 1] = self.data[self.j]
            self.swaps += 1
            result = {"swap": [self.j, self.j + 1], "compare": [self.j, self.j + 1]}
            self.j -= 1
            return result
        else:
            self.data[self.j + 1] = self.key
            self.in_insertion = False
            self.i += 1
            return {"compare": [self.j + 1, self.j] if self.j >= 0 else [self.i - 1, self.i - 1]}
