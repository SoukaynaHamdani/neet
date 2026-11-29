class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        Plan (Sort -> Fix i -> Squeeze j & k):
        1. Sort nums so duplicates sit together 

        2. Fix `i` from 0 to n-1, skipping duplicate  (`nums[i] == nums[i - 1]-->continue ).
        3. Squeeze `j = i + 1` and `k = n - 1`  
        Sum too large decrease k else increase j 
        on a match, record the triplet and skip duplicate `j` and `k`.

        Time Complexity: O(N^2) —> O(N log N) sort + O(N^2) outer loop with two-pointers. 
        Space Complexity: O(1) auxiliary space (or O(N) for Timsort, excluding the output list `res`).
        """
        nums.sort()
        n = len(nums)
        res = []

        for i in range(n):
            # Skip duplicate values for the first element
            if i > 0 and nums[i] == nums[i - 1]:
                continue

            j = i + 1
            k = n - 1

            while j < k:
                total = nums[i] + nums[j] + nums[k]

                if total > 0:
                    k -= 1  # Sum too large -> decrease right pointer
                elif total < 0:
                    j += 1  # Sum too small -> increase left pointer
                else:
                    res.append([nums[i], nums[j], nums[k]])
                    j += 1
                    k -= 1

                    # Skip duplicate values for the second and third elements
                    while j < k and nums[j] == nums[j - 1]:
                        j += 1
                    while j < k and nums[k] == nums[k + 1]:
                        k -= 1

        return res
