class Solution(object):
    def majorityElement(self, nums):
        nums.sort()
        return nums[len(nums)//2]
        """
        :type nums: List[int]
        :rtype: int
        """
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna