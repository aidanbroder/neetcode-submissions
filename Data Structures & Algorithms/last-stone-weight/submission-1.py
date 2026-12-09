class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        stones = [-x for x in stones]
        heapq.heapify(stones)
        
        while len(stones) > 1:
            stone1 = heapq.heappop(stones) * -1
            stone2 = heapq.heappop(stones) * -1
            new_stone = stone1 - stone2
            if new_stone > 0:
                heapq.heappush(stones, new_stone * -1)
       
        if stones:
            return stones[0] *-1
        return 0