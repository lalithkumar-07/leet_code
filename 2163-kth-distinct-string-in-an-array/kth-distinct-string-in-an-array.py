class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        dic={}
        for i in arr:
            dic[i]=dic.get(i,0)+1
        j=0
        for g,v in dic.items():
            if v==1:
                j+=1
            if j==k:
                return g
        return ""