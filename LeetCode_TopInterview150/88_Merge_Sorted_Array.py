class Solution:
    def merge(self, nums1: List[int], m: int, nums2: List[int], n: int) -> None:
        """
        Time complexity: O(m+n)
        Space Complexity: O(m+n) {because of the new array}
        """
        i = 0
        j = 0
        k = 0
        total_length = m + n
        temp = [0] * total_length 
        while i < m and j < n:
            if nums1[i] <= nums2[j]:
                temp[k] = nums1[i]
                i += 1
                k += 1
            else:
                temp[k] = nums2[j]
                j += 1
                k += 1
        while i < m:
            temp[k] = nums1[i]
            i += 1
            k += 1
        while j < n:
            temp[k] = nums2[j]
            j += 1
            k += 1
        nums1[:] = temp #overwriting the contents in place



    