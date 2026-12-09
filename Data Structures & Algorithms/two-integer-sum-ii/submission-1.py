class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        i = 0


        for i in range(len(numbers)):
            j = len(numbers) - 1
            while j > i:
                num_i = numbers[i]
                num_j = numbers[j]
                if num_i != num_j and num_i + num_j == target:
                    return [i + 1, j + 1]
                j -= 1
        return False