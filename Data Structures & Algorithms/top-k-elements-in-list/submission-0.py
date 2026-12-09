class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = defaultdict(int) # frequencies of each number

        for num in nums:
            freq[num] += 1

        freqList = list(freq.items())
        sortedList = sorted(freqList, key=lambda x: x[1], reverse=True)
        print(sortedList)

        return [x[0] for x in sortedList[:k]]
