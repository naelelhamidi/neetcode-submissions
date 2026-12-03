class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        lls = 0
        seq = 0
        first_pos = 0
        last_seen = {}
        n = len(s)
        L = list(s)
        for i in range(n) :
            Add = True
            if s[i] not in last_seen or last_seen[s[i]] < first_pos :
                seq += 1
            else :
                seq = i - last_seen[s[i]]
                first_pos = last_seen[s[i]] + 1
            if seq > lls :
                lls = seq
            last_seen[s[i]] = i
        return lls



        