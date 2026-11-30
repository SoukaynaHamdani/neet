class Solution:
    def search(self, nums: List[int], target: int) -> int:
 
        #time o(log n)   space o(1)
        l=0
        r=len(nums)-1 
        while l<=r:      #=!!
            mid= (r+l)//2   
            if target==nums[mid]:
                return mid 
                
            if nums[mid] <= nums[l] :   #right sorted array 
                if nums[mid] <= target  <= nums[r] : 
                    l=mid+1   
                else: 
                    r=mid-1 

            else:      #nums[mid] >= nums[l]  left sorted arryx 
                if nums[l] <= target  <= nums[mid] : 
                    r=mid-1 
                       
                else: 
                    l=mid+1 
        return -1 