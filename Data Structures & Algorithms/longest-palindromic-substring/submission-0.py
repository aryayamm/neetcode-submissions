class Solution:
    def longestPalindrome(self, s: str) -> str:
        ans = [(0,0)]*len(s)
        bestest = 0
        best = 0
        for i in range(len(s)):
            cur = 1
            l = i-1
            r = i+1
            while 0 <= l and r < len(s):
                if s[l] == s[r]:
                    cur += 2
                else:
                    break
                l -= 1
                r += 1
            if cur > best:
                best = cur
                ans[i] = (l,r)
                bestest = i
                ans[i] = (l,r)
            cur = 0
            l = i
            r = i+1
            while 0 <= l and r < len(s):
                if s[l] == s[r]:
                    cur += 2
                else:
                    break
                l -= 1
                r += 1
            if cur > best:
                best = cur
                ans[i] = (l,r)
                bestest = i
        l = ans[bestest][0]
        if l == -1:
            l += 1
        if r == len(s):
            r -= 1
        l, r = ans[bestest]
        return s[l + 1 : r]

        