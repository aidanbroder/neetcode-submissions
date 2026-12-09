class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {} # num: freq

        freq_list = [[] for _ in range(len(nums) + 1)]
        for num in nums:
            counts[num] = counts.get(num, 0) + 1
        
        for count in counts:
            freq_list[counts[count]].append(count)

        # reverse traversal
        solution = []
        for i in range(len(nums), 0, -1):
            for num in freq_list[i]:
                solution.append(num)
                k -= 1
                if k <= 0:
                    return solution
        
        return solution


