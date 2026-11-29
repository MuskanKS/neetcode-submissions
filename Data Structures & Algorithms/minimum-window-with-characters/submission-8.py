class Solution:
    def minWindow(self, s: str, t: str) -> str:
        require = 0
        arr = [0] * 128

        for i in range(len(t)):
            ch = t[i]
            idx = ord(ch)
            arr[idx] += 1

        for i in range(128):
            if arr[i] > 0:
                require += 1

        left = 0
        have = 0
        wind = [0] * 128
        minLen = float("inf")
        minLeft = 0

        for right in range(len(s)):
            ch = s[right]
            idxr = ord(ch)
            wind[idxr] += 1

            if arr[idxr] > 0 and arr[idxr] == wind[idxr]:
                have += 1
            
            while require == have:
                if right - left + 1 < minLen:
                    minLen = right - left + 1
                    minLeft = left
                leftch = s[left]
                leftidx = ord(leftch)
                wind[leftidx] -= 1
                if arr[leftidx] > 0 and wind[leftidx] < arr[leftidx]:
                    have -= 1
                left += 1
        if minLen == float("inf"):
            return ""
        return s[minLeft: minLeft + minLen]