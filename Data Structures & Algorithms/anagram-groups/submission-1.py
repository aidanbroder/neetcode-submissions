class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        group_dict = defaultdict(list)

        for s in strs:
            freq = [0] * 26

            for c in s:
                freq[ord(c) - ord('a')] += 1
                        
            group_dict[tuple(freq)].append(s)

        return list(group_dict.values())