class Solution:
    def minLights(self, lights: list[int]) -> int:
        n = len(lights)
        diff = [0] * (n+1)

        for i, v in enumerate(lights):
            if v > 0:
                diff[max(0, i-v)] += 1
                diff[min(n, i+v+1)] -= 1
        diff[n]+=1
        dark_seg = 0
        ans = 0
        lit = 0
        for d in diff:
            lit += d
            if lit > 0:
                ans += (dark_seg + 2)//3
                dark_seg = 0
            else:
                dark_seg+=1
        return ans