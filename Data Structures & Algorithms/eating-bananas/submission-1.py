class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
            n = len(piles)
            k_max = max(piles)
            def test(self, piles, h, k) :
                L = piles[:]
                min_time = 0
                for i in range(n) :
                    min_time += L[i]//k if L[i]%k == 0 else L[i]//k + 1
                if min_time > h :
                    return False
                return True 
            l, r = 1, k_max
            while l < r :
                c = (r + l) // 2
                if test(self, piles, h, c) :
                    r = c
                else :
                    l = c + 1
            return(r)


