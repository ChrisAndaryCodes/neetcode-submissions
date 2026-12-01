class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Do not return anything, modify nums1 in-place instead.
        """
        
        # Last available index in nums1
        last = m + n - 1
        # Compare elements while both arrays have remaining values
        while m > 0 and n > 0:
            # If the element from nums1 is larger
            if nums1[m - 1] > nums2[n - 1]:
                # Copy the nums1 element to the destination
                nums1[last] = nums1[m - 1]
                # Move to the previous element in nums1
                m -= 1
            else:
                # Copy the nums2 element to the destination
                nums1[last] = nums2[n - 1]
                # Move to the previous element in nums2
                n -= 1
            # Move the destination index backward
            last -= 1
        # Copy any leftover elements from nums2
        while n > 0:
            nums1[last] = nums2[n - 1]
            n -= 1
            last -= 1