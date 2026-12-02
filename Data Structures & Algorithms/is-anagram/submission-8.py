class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hm = {}

        if len(s) != len(t):
            return False
            
        for i in range(len(s)):
            hm[s[i]] = hm.get(s[i], 0) + 1
        
        for i in range(len(t)):
            ch = t[i]
            if ch in hm:
                hm[ch] = hm.get(ch) - 1
                if hm.get(ch) == 0:
                    del hm[ch]

        return not hm