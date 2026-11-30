class Solution:
    def findPeakElement(self, nums: List[int]) -> int:
        #binary search o(logn) time , o(1) space 
        """1. Check boundaries first ( 0  and n - 1 ), then run binary search  on  [1, n - 2]
    2. Follow the  slope   
    if nums at mid is bigger than both  its neigborhs --> it is a peak --> we return it 
    

    if nums[mid] < nums[mid + 1] we are in increasing slope so peak is granted in  right  `l = mid + 1
    
   else r = mid - 1 """
         
        n=len(nums)
        if n==1: return 0
        if nums[0]>nums[1]: 
                return 0 
        if nums[n-1]> nums[n-2]: 
                return n-1 
        l=1
        r=n-2
        while l<=r:  
            mid =(l+r) //2 
            if nums[mid]>nums[mid-1]  and nums[mid]>nums[mid+1]: 
                return mid 
            elif nums[mid]<nums[mid+1]:
                l=mid+1
            else: 
                r=mid-1 
        return -1