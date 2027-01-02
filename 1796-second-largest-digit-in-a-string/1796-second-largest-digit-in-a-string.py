class Solution:
    def secondHighest(self, s: str) -> int:
        temp=a=-1
        l=()
        for i in s:
            if i>='0' and i<='9':
                l+=(int(i),)
        for i in l:
            if a<i:
                a,temp=i,a
            elif a>i>temp:
                temp=i 
        return temp