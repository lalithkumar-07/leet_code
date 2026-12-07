class Solution:
    def repeatedCharacter(self, s: str) -> str:
        dic={}
        k=""
        for i in s:
            dic[i]=dic.get(i,0)+1
            if dic.get(i)==2:
                k=i
                break
        return k