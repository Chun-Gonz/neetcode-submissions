class Solution:
    def search(self, nums: List[int], target: int) -> int:

        if target not in nums:
            return -1
        
        for index in range(0, len(nums)):
            if nums[index]==target:
                return index
        