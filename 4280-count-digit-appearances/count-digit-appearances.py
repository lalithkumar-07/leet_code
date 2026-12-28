class Solution:
    def countDigitOccurrences(self, nums: list[int], digit: int) -> int:
        t=""
        for i in nums:
            t+=str(i)
        return t.count(str(digit))