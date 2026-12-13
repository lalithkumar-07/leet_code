class Solution:
    def replaceDigits(self, s: str) -> str:
        l1=[]
        for i in range(len(s)):
            if i%2!=0:
                l1.append(int(s[i]))
            else:
                l1.append(s[i])
        for i in range(len(l1)):
            if i%2==0:
                continue
            k=l1[i]+ord(l1[i-1])
            l1[i]=chr(k)
        return "".join(l1)