class Solution {
    public int[] arrayChange(int[] nums, int[][] operations) {
        int k=0,i=0,j=0;
        Map<Integer,Integer> pos=new HashMap<>();
        for(i=0;i<nums.length;i++){
            if(!pos.containsKey(nums[i])){
            pos.put(nums[i],i);
            }
        }
        for(i=0;i<operations.length;i++){
            int ol=operations[i][0];
            int nl=operations[i][1];
            Integer idx=pos.remove(ol);
            if(idx==null){
                continue;
            }
            nums[idx]=nl;
            pos.put(nl,idx);
        }
        return nums;
    }
}