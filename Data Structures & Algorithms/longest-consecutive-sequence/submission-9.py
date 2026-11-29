class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        #time O(n) , space o(n)
        """put all nmbrs in a  set; for each number check if it is the begining of a sequence( num - 1) not in seen:) if yes we start count= 1 and while num+1 in seen: we increment count and num +1 and  keep track of maxlenght= max(maxlenght, count)"""

        maxlenght=1
        seen= set(nums)
         
        for num in seen: 
            #start of a sequence 
            if (num-1) not in seen: 
                count=1 

                #inside if !!
                while (num+1)  in seen:    #or num+count in seen  
                    count+=1 
                    num+=1 
                maxlenght= max(maxlenght, count)
        return  maxlenght


"""
        #but this is o(N log N ) cuz of sorting we want o(n)
        if not nums: return 0
        nums.sort()
        lenght=1
        n=len(nums)
        maxlenght=1
        for i in range(n-1): 
            if nums[i + 1] == nums[i]:
                continue   
            elif nums[i+1]==nums[i]+1:
                lenght+=1
                maxlenght=max(lenght, maxlenght)
            else: 
                lenght=0
        
        return maxlenght
"""
