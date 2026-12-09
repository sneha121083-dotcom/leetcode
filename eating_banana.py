from typing import List


class Solution:

  def minEatingSpeed(self, piles: List[int], h: int) -> int:
    left, right = 1, max(piles)

    while left < right:
      mid = left + (right - left) // 2

      # Calculate total hours needed at eating speed 'mid'
      hours = sum((pile + mid - 1) // mid for pile in piles)

      if hours <= h:
        # Speed 'mid' works; try a slower speed on the left
        right = mid
      else:
        # Too slow; need a faster speed on the right
        left = mid + 1

    return left

