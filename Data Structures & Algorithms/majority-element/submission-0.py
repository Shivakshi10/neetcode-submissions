class Solution:
    def majorityElement(self, nums: List[int]) -> int:
        nums.sort()
        n = int(len(nums)/2)
        return nums[n]