from .base import SortAlgorithm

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
