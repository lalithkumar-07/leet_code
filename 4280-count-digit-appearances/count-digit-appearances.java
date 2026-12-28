class Solution {
    public int countDigitOccurrences(int[] nums, int digit) {
        String k="";
        int g=0;
        for(int i:nums){
            k+=Integer.toString(i);
        }
        String j=Integer.toString(digit);
        for(int i=0;i<k.length();i++){
            if(k.substring(i,i+1).equals(j)){
                g+=1;
            }
        }
        return g;
    }
}