class Solution:
    def longestCommonPrefix(self, strs: list[str]) -> str:
        res = strs[0]
        for st in strs:
            i = len(res)
            while res != st[:i]:
                i-=1
                if i == 0:
                    return ""
                res = res[:i]
        return res