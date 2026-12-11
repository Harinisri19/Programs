class Solution(object):
    def intersect(self, nums1, nums2):
        ans = []
        for x in nums1:
            if x in nums2:
                ans.append(x)
                nums2.remove(x)
        return ans        

        """
        :type nums1: List[int]
        :type nums2: List[int]
        :rtype: List[int]
        """
        

# Synced seamlessly with LeetHub Pro
# Pro features: https://bit.ly/leethubpro | Free version: https://bit.ly/leethubv4
# Get it here: https://chromewebstore.google.com/detail/bcilpkkbokcopmabingnndookdogmbna