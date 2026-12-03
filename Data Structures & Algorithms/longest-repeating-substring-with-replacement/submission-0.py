class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        res = 0
        for c in set(s):
            l = 0
            autres = 0                 # nb de lettres ≠ c dans [l, r]
            for r in range(len(s)):
                if s[r] != c:
                    autres += 1
                while autres > k:      # fenêtre invalide : on rétrécit
                    if s[l] != c:
                        autres -= 1
                    l += 1
                res = max(res, r - l + 1)
        return res