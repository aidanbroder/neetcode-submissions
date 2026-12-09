class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.numbers = [-x for x in nums]

    def add(self, val: int) -> int:
        self.numbers.append(val * - 1)
        return heapq.nsmallest(self.k, self.numbers)[self.k - 1] * -1
