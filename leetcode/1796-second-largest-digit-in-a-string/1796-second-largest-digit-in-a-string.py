class Solution:
    def secondHighest(self, s: str) -> int:
        largest, sec_largest = float("-inf"), float("-inf")
        for c in s:
            if c.isdigit():
                if int(c) > largest:
                    sec_largest = largest
                    largest = int(c)
                elif int(c) > sec_largest and int(c) < largest:
                    sec_largest = int(c)
        if sec_largest != float("-inf"):
            return sec_largest
        return -1
                