class Solution:
    def trap(self, height: List[int]) -> int:
        #time o(n)   space o(1)
        l=0
        r=len(height)-1
        leftMax,rightMax=height[l],height[r]   ##not l,r
        res=0
        while l<r:
            if leftMax<rightMax:
                l+=1
                leftMax=max(leftMax, height[l])  # height[l] to avoid negative values 
                res+=leftMax-height[l]
            else:
                r-=1
                rightMax=max(rightMax, height[r])
                res+=rightMax-height[r]
        return res
 