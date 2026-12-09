class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        res = r

        def canShip(limit):
            cur_days = 1
            cur_weight = 0

            for w in weights:
                if cur_weight + w > limit:
                    cur_weight = 0
                    cur_days += 1
                
                cur_weight += w

                if cur_days > days:
                    return False
                
            return True
        
        while l <= r:
            mid = (l + r) // 2
            if canShip(mid):
                res = min(mid, res)
                r = mid - 1
            else:
                l = mid + 1
        
        return res