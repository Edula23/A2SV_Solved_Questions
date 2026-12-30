class Solution:
    def isCovered(self, ranges: list[list[int]], left: int, right: int) -> bool:
        
        for i in range(left, right+1):
            included = False
            for r in ranges:
                if i >= r[0] and i <= r[1]:
                    included = True
                    break
            if not included:
                return False
        return True