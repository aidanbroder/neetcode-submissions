class Solution:
    def trap(self, height: List[int]) -> int:
        # sliding window or two pointer
        l_bounds = []
        r_bounds = []
        l_max = 0
        r_max = 0
        water = 0

        # left bounds
        for h in height:
            l_bounds.append(l_max)
            l_max = max(l_max, h)

        # right bounds
        for i in range(len(height) - 1, -1, -1):
            r_bounds.append(r_max)
            r_max = max(r_max, height[i])

        # print(l_bounds)
        # print(r_bounds)

        for i in range(len(height)):
            water += max(min(l_bounds[i], r_bounds[len(r_bounds) - 1 - i]) - height[i], 0)
        
        return water