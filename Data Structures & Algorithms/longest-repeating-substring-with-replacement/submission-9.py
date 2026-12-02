class Solution:
    def characterReplacement(self, s: str, k: int) -> int:
        maxFreq = 0
        left = 0
        wind = [0] * 128
        maxLen = 0

        for right in range(len(s)):
            ch = s[right]
            idx = ord(ch)
            wind[idx] += 1
            maxFreq = max(maxFreq, wind[idx])
            while left < right and ((right - left + 1) - maxFreq) > k:
                leftch = s[left]
                leftidx = ord(leftch)
                wind[leftidx] -= 1
                left += 1
            maxLen = max(maxLen, right - left + 1)

        return maxLen