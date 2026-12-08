class Solution:
    def maxArea(self, heights: List[int]) -> int:
        left, right = 0, len(heights)-1
        max_water = 0

        while left < right:
            height = min(heights[left] , heights[right])
            length  = right - left
            area = height * length
            if  area > max_water:
                max_water = area
            if heights[left]< heights[right]:
                left += 1
            else:
                right -= 1
            
           
        return max_water
