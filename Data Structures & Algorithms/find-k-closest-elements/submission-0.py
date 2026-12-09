class Solution:
    def findClosestElements(self, arr: List[int], k: int, x: int) -> List[int]:
        l, r = 0, k - 1
        cur = 0
        for i in range(k):
            cur += abs(arr[i] - x)
        
        res = (cur, r)

        while r < len(arr) - 1:
            cur -= abs(arr[l] - x)
            r += 1
            cur += abs(arr[r] - x)
            l += 1
            
            if cur < res[0]:
                res = (cur, r)
                print(res)
        
        return arr[res[1] - k + 1: res[1] + 1]