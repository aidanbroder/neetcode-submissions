class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        q = []
        for num in nums:
            if len(q) < k or num > q[0]:
                heapq.heappush(q, num)
            if len(q) > k:
                heapq.heappop(q)
        return q[0]