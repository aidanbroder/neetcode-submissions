class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        sums = []
        # After sorting: [-4,-1,-1,0,1,2]
        
        for i in range(len(nums) - 2):
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            m, j = i + 1, len(nums) - 1
            target = -1 * nums[i]

            while m < j:
                print(str(target) + " " + str(m) + " " + str(j))
                if nums[m] + nums[j] > target:
                    j -= 1

                elif nums[m] + nums[j] < target: 
                    m += 1

                elif nums[m] + nums[j] == target:
                    sums.append([nums[i], nums[m], nums[j]])
                    j -= 1
                    while nums[j] == nums[j + 1] and j > i:
                        j -= 1
        return sums
