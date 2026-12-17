from typing import List

class Solution:
    def findMedianSortedArrays(self, nums1: List[int], nums2: List[int]) -> float:
        # 1. Always binary search on the smaller array to prevent IndexError on nums2
        if len(nums1) > len(nums2):
            nums1, nums2 = nums2, nums1
            
        m, n = len(nums1), len(nums2)
        low, high = 0, m
        half_len = (m + n + 1) // 2
        
        while low <= high:
            cut1 = (low + high) // 2
            cut2 = half_len - cut1
            
            # 2. Guard against index 0 and index len(arr) using -inf and +inf
            l1 = float('-inf') if cut1 == 0 else nums1[cut1 - 1]
            r1 = float('inf')  if cut1 == m else nums1[cut1]
            
            l2 = float('-inf') if cut2 == 0 else nums2[cut2 - 1]
            r2 = float('inf')  if cut2 == n else nums2[cut2]
            
            # 3. Check if partition is valid
            if l1 <= r2 and l2 <= r1:
                if (m + n) % 2 == 1:
                    return float(max(l1, l2))
                return (max(l1, l2) + min(r1, r2)) / 2.0
            elif l1 > r2:
                high = cut1 - 1
            else:
                low = cut1 + 1
                
        return 0.0
