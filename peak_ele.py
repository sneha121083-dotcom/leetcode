from typing import List


class Solution:

  def findPeakElement(self, nums: List[int]) -> int:
    left, right = 0, len(nums) - 1

    while left < right:
      mid = left + (right - left) // 2

      if nums[mid] < nums[mid + 1]:
        # Rising slope: a peak is guaranteed on the right
        left = mid + 1
      else:
        # Falling slope: a peak is at mid or on the left
        right = mid

    return left
