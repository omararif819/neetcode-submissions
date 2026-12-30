class Solution:
    def search(self, nums: List[int], target: int) -> int:
       left = 0
       right = len(nums) - 1

       for i in range(len(nums)):
            if target > nums[left]:
                left = left +1
            elif target == nums[left]:
                return left
            if target < nums[right]:
                right = right -1
            elif target ==nums[right]:
                return right
       return -1
