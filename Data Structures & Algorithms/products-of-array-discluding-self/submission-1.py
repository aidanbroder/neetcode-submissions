class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        product = 1
        zero_count = 0

        for num in nums:
            if num == 0:
                zero_count += 1
            else:
                product *= num

        if zero_count > 1:
            return [0] * len(nums)

        sol = []
        for num in nums:
            if num == 0:
                sol.append(product // 1)
            elif zero_count == 1:
                sol.append(0)
            else:
                sol.append(product // num)
        
        return sol