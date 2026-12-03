class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        hm = {}

        for ch in strs:
            s = "".join(sorted(ch))
            if s not in hm:
                hm[s] = []
            hm[s].append(ch)
        
        return list(hm.values())
        
