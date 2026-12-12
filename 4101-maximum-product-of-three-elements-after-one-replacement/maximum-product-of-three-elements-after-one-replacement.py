class Solution:
    def maxProduct(self, nums: List[int]) -> int:
        arr=sorted(nums)
        l1=[]
        l=len(nums)
        l1.append(arr[0]*arr[1]*100000)
        l1.append(arr[l-2]*arr[l-1]*100000)
        l1.append(arr[0]*arr[l-1]*100000)
        l1.append(arr[0]*arr[1]*-100000)
        l1.append(arr[l-2]*arr[l-1]*-100000)
        l1.append(arr[0]*arr[l-1]*-100000)
        k=l1[0]
        for i in l1:
            if k<i:
                k=i
        return k