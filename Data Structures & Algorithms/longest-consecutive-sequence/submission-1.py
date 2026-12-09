class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        # we know the longest possible sequence is len(nums)
        # we know that if nums[i] - 1 is in the array, it is not the start of the sequence
        
        num_set = set(nums)
        longest = 0

        for num in num_set:
            current = 1
            if num - 1 in num_set:
                continue
            else:
                current = 0
                while num + current in num_set:
                    current += 1

                longest = max(longest, current)
                
        return longest
