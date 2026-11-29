class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        """ the number of array that sum into a k at a position prefix sum is eactly the number of subarrays to form prefix sum -k 

so we creat a hashmap  prefixsum_count_map  ( always starts with (0,1))  and at each prefixsum we look up the count  of prefixsum -k  in our hashmap  and we increment our count with this value  and add this prefixsum sum to the hashmap 

o(n) space and time """
        prefixsum_count_map=defaultdict(int) 
        prefixsum_count_map[0]=1 
        count=0 
        prefixsum=0
        for  num in nums:  
                prefixsum+=num 
                if prefixsum-k in prefixsum_count_map: 
                    count+= prefixsum_count_map[prefixsum-k]
                prefixsum_count_map[prefixsum]+=1 
            
        return count 
