class Solution:
    def minWindow(self, s: str, t: str) -> str:
        arr = [0] * 128
        for i in range(len(t)):
            ch = t[i]
            idx = ord(ch)
            arr[idx] += 1
        
        require = 0
        for i in range(128):
            if arr[i] > 0:
                require += 1

        wind = [0] * 128
        have = 0
        minLen = float("inf")
        minLeft = 0
        left = 0

        for right in range(len(s)):
            ch = s[right]
            idxr = ord(ch)
            wind[idxr] += 1
            if arr[idxr] > 0 and arr[idxr] == wind[idxr]:
                have += 1
            while require == have:
                if right - left + 1 < minLen:
                    minLen = min(minLen, right - left + 1)
                    minLeft = left

                chleft = s[left]
                idxleft = ord(chleft)
                wind[idxleft] -= 1
                left += 1
                if arr[idxleft] > 0 and wind[idxleft] < arr[idxleft]:
                    have -= 1
        return s[minLeft: minLeft + minLen] if minLen != float("inf") else "" 