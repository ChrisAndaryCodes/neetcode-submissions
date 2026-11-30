class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        # Loop through every index in nums2
        for i in range(n):
            # Copy the current value from nums2
            # into the corresponding placeholder in nums1
            nums1[m + i] = nums2[i]

        # Sort the merged array in place 
        nums1.sort()



        # Time complexity: O((m+n)log(m+n))
        # Space complexity: O(1)

        # m is the number of elements initially in nums1
        # n is the number of elements in nums2