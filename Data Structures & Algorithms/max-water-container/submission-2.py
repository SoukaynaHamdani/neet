class Solution:
    def maxArea(self, heights: List[int]) -> int:
        """move the pointer at the min height 
           Two Pointers at each ends, calculate distance between the ptrs and min of heights at the indices, then calculate max area = min of heights * diff, shift lptr if height less than right else rptr 
            Time:o(n)
            space:o(1)
            
             """
        l=0
        r=len(heights)-1
        res=0 
        while l<r: 
            Widht = r-l 
            height= min(heights[l],heights[r])
            res=max(res, height* Widht)
            if heights[l]<heights[r]: 
                l+=1
            else: 
                r-=1
        return res 