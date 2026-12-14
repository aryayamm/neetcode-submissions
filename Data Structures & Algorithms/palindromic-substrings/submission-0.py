class Solution:
    def countSubstrings(self, s: str) -> int:
        total = len(s)
        for i in range(len(s)):
            l = i-1
            r = i+1
            while 0 <= l and r < len(s):
                if s[l] == s[r]:
                    total += 1
                else:
                    break
                l -= 1
                r += 1
            l = i
            r = i+1
            while 0 <= l and r < len(s):
                if s[l] == s[r]:
                    total += 1
                else:
                    break
                l -= 1
                r += 1
        return total