class Solution:
    def findDifference(self, nums1: list[int], nums2: list[int]) -> list[list[int]]:
        l1,l2=set(nums1),set(nums2)
        a=[[],[]]
        for i in l1:
            if i not in l2:
                a[0].append(i)
        for i in l2:
            if i not in l1:
                a[1].append(i)
        return a