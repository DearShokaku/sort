import random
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

    def reset(self, data):
        super().reset(data)
        self.i = 0
        self.j = 0
        self.max_i = len(data) - 1

    def step(self):
        if self.is_sorted:
            return None

        if self.i >= self.max_i:
            self.is_sorted = True
            return None

        if self.j < self.max_i - self.i:
            self.comparisons += 1
            if self.data[self.j] > self.data[self.j + 1]:
                self.data[self.j], self.data[self.j + 1] = self.data[self.j + 1], self.data[self.j]
                self.swaps += 1
                result = {"swap": [self.j, self.j + 1], "compare": [self.j, self.j + 1]}
            else:
                result = {"compare": [self.j, self.j + 1]}
            self.j += 1
            return result
        else:
            self.i += 1
            self.j = 0
            return self.step()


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
                return self.step()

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


class MergeSort(SortAlgorithm):
    def __init__(self, data):
        super().__init__(data)
        self.name = "归并排序"
        self.time_complexity = "O(n log n)"
        self.space_complexity = "O(n)"
        self.size = 1
        self.left_start = 0
        self.n = len(data)
        self.original_data = data.copy()
        self.merge_queue = []
        self.current_merge = None
        self.in_merge = False
        self.i = 0
        self.j = 0
        self.k = 0
        self.left = []
        self.right = []
        self.left_idx = 0
        self.right_idx = 0

    def reset(self, data):
        super().reset(data)
        self.size = 1
        self.left_start = 0
        self.n = len(data)
        self.original_data = data.copy()
        self.merge_queue = []
        self.current_merge = None
        self.in_merge = False
        self.i = 0
        self.j = 0
        self.k = 0
        self.left = []
        self.right = []
        self.left_idx = 0
        self.right_idx = 0
        self._generate_merge_queue()

    def _generate_merge_queue(self):
        self.merge_queue = []
        n = self.n
        size = 1
        while size < n:
            for left_start in range(0, n - size, 2 * size):
                mid = min(left_start + size - 1, n - 1)
                right_end = min(left_start + 2 * size - 1, n - 1)
                self.merge_queue.append((left_start, mid, right_end))
            size *= 2

    def step(self):
        if self.is_sorted:
            return None

        if not self.in_merge:
            if not self.merge_queue:
                self.is_sorted = True
                return None
            self.current_merge = self.merge_queue.pop(0)
            left_start, mid, right_end = self.current_merge
            self.left = self.data[left_start:mid + 1].copy()
            self.right = self.data[mid + 1:right_end + 1].copy()
            self.left_idx = 0
            self.right_idx = 0
            self.k = left_start
            self.in_merge = True

        left_start, mid, right_end = self.current_merge

        if self.left_idx < len(self.left) and self.right_idx < len(self.right):
            self.comparisons += 1
            if self.left[self.left_idx] <= self.right[self.right_idx]:
                self.data[self.k] = self.left[self.left_idx]
                self.left_idx += 1
            else:
                self.data[self.k] = self.right[self.right_idx]
                self.right_idx += 1
            self.swaps += 1
            result = {"swap": [self.k, self.k], "compare": [self.k, self.k]}
            self.k += 1
            return result
        elif self.left_idx < len(self.left):
            self.data[self.k] = self.left[self.left_idx]
            self.left_idx += 1
            self.swaps += 1
            result = {"swap": [self.k, self.k], "compare": [self.k, self.k]}
            self.k += 1
            return result
        elif self.right_idx < len(self.right):
            self.data[self.k] = self.right[self.right_idx]
            self.right_idx += 1
            self.swaps += 1
            result = {"swap": [self.k, self.k], "compare": [self.k, self.k]}
            self.k += 1
            return result
        else:
            self.in_merge = False
            return {"compare": [left_start, right_end]}
