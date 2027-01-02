class Solution {
    public boolean checkPerfectNumber(int num) {
        int k=0;
        for(int i=1;i<=(int)num/2;i++){
            if(num%i==0){
                k+=i;
            }
        }
        if(k==num){
            return true;
        }
        return false;
    }
}