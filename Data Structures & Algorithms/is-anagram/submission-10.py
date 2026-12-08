class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        hm = {}

        if len(s) != len(t):
            return False
            
        for ch in s:
            hm[ch] = hm.get(ch, 0) + 1
        
        for ch in t:
            if ch in hm:
                hm[ch] = hm.get(ch) - 1
                if hm.get(ch) == 0:
                    del hm[ch]

        return not hm