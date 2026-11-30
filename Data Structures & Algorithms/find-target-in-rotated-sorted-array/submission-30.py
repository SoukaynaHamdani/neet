class Solution:
    def search(self, nums: List[int], target: int) -> int:
    
        """
        time o(log n)   space o(1)
        binary search (while l <= r), returning mid immediately if nums[mid] == target.

Check which half is sorted (nums[l] <= nums[mid] means the left half is sorted; otherwise, the right half is sorted).

If target falls within the sorted half's bounds  
if nums[l] <= target < nums[mid]: , search inside that half; otherwise, eliminate it and search the other half. """

        l=0
        r=len(nums)-1 
        while l<=r:      #=!!
            mid= (r+l)//2   
            if target==nums[mid]:
                return mid 
                
            if nums[l] <= nums[mid]: #left sorted arry 
                if nums[l] <= target < nums[mid]:
                    r = mid - 1
                else:
                    l = mid + 1
                
        

            else:     #right sorted array     
                if nums[mid] < target <= nums[r]:
                    l = mid + 1
                else:
                    r = mid - 1
        return -1 