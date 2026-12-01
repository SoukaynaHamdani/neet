class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:

        """ Time Complexity: O(log(min(N1, N2))) — binary search runs exclusively on the shorter array A.
        Space Complexity: O(1) 
        
        Binary search on how many elements (mid1) to take from the smaller array A, automatically taking mid2 = (total + 1) // 2 - mid1 from B so both left halves hold half the total elements.

        Aleft = A[mid1 - 1] if mid1 > 0 else float("-inf")
        Aright = A[mid1] if mid1 < n1 else float("inf")... 
        
        Verify that the cross-borders are sorted (Aleft <= Bright and Bleft <= Aright) 
        if total number of elements is odd  return float(max(Aleft, Bleft)) else  return (max(Aleft, Bleft) + min(Aright, Bright)) / 2.0

        if Aleft > Bright, you took too much from A (high = mid1 - 1); otherwise, take more (low = mid1 + 1).
        """
        # Always binary search on the smaller array A
        A, B = nums1, nums2
        if len(A) > len(B):
            A, B = B, A

        n1, n2 = len(A), len(B)
        total = n1 + n2
        left_size = (total + 1) // 2  # Number of elements in the combined left half

        # Search space: number of elements we can take from A (from 0 up to n1)
        low, high = 0, n1

        while low <= high:
            mid1 = (low + high) // 2      # Elements taken from A
            mid2 = left_size - mid1       # Remaining elements taken from B

            # Border elements around the partition (use -inf / +inf if out of bounds)
            Aleft = A[mid1 - 1] if mid1 > 0 else float("-inf")
            Aright = A[mid1] if mid1 < n1 else float("inf")
            Bleft = B[mid2 - 1] if mid2 > 0 else float("-inf")
            Bright = B[mid2] if mid2 < n2 else float("inf")

            # Valid partition: every element on the left <= every element on the right
            if Aleft <= Bright and Bleft <= Aright:
                if total % 2 == 1:
                    return float(max(Aleft, Bleft))
                return (max(Aleft, Bleft) + min(Aright, Bright)) / 2.0

            # Took too many elements from A -> shrink left partition of A
            elif Aleft > Bright:
                high = mid1 - 1
            # Took too few elements from A -> expand left partition of A
            else:
                low = mid1 + 1

        return 0.0


"""
class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        A=nums1
        B=nums2
        if len(B)<len(A):
            A, B = B,A 
        l=0
        r=len(A)-1
        total = len(nums1)+len(nums2)
        half = total //2     # half LEFT = left partition + left partition of B 
        while True:
            i=(l+r)//2#the position of the last element in the left partition of A
            j=half-i-2 #the position of last element in the left partition of B
            
            Aleft=A[i] if i>=0 else float("-infinity")
            Aright=A[i+1] if (i+1)<len(A) else float("infinity")
            Bleft=B[j] if j>=0 else float("-infinity")
            Bright=B[j+1] if (j+1)<len(B) else float("infinity")
            
            if Aleft <= Bright and Bleft<= Aright:
                #odd 
                if total %2:
                    return min(Aright , Bright)   #min of the rights 
                else:
                    return (max(Aleft,Bleft)+min(Aright,Bright))/2  #not //
            elif Aleft>Bright:
                r=i-1 
            else: 
                l=i+1


"""