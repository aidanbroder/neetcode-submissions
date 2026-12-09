class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        output = []
        total_product = 1
        zero_count = 0

        # find total product, ignoring zeroes
        for num in nums:
            if num == 0:
                zero_count +=1
            else: 
                total_product *= num 

        if zero_count > 1:
            return [0] * len(nums)

        # create new array
        for num in nums:
            if num == 0:
                output.append(total_product)
            elif zero_count == 1:
                output.append(0)
            else: 
                output.append(total_product // num)

        return output
        
        