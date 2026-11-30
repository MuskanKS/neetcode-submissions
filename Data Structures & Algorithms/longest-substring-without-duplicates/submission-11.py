class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        maxLen = 0
        hs = set()
        left = 0

        for right in range(len(s)):
            ch = s[right]
            while hs and ch in hs:
                idx = s[left]
                hs.remove(idx)
                left += 1

            hs.add(ch)
            maxLen = max(maxLen, right - left + 1)

        return maxLen