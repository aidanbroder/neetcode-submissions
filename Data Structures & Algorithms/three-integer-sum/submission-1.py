class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        sums = []
        # After sorting: [-4,-1,-1,0,1,2]
        
        for i in range(len(nums) - 2):
            m, j = i + 1, len(nums) - 1
            target = -1 * nums[i]

            while m < j:
                print(str(target) + " " + str(m) + " " + str(j))
                if nums[m] + nums[j] > target:
                    j -= 1

                elif nums[m] + nums[j] < target: 
                    m += 1

                elif nums[m] + nums[j] == target:
                    current_sum = [nums[i], nums[m], nums[j]]
                    if current_sum not in sums:
                        sums.append(current_sum)
                    j -= 1
                    
        
        return sums
