class Solution(object):
    def singleNumber(self, nums):
        ans = 0
        for x in nums:
            ans ^= x
        return ans
        """
        :type nums: List[int]
        :rtype: int
        """
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna