'''You are given an integer array nums.

You must replace exactly one element in the array with any integer value in the range [-105, 105] (inclusive).

After performing this single replacement, determine the maximum possible product of any three elements at distinct indices from the modified array.

Return an integer denoting the maximum product achievable.

 

Example 1:

Input: nums = [-5,7,0]

Output: 3500000

Explanation:

Replacing 0 with -105 gives the array [-5, 7, -105], which has a product (-5) * 7 * (-105) = 3500000. The maximum product is 3500000.'''

class Solution:
    def maxProduct(self, nums) -> int:
        n=len(nums)
        for i in range(n):
            if nums[i]<0:
                nums[i]*=-1
        nums.sort()
        return nums[-1]*nums[-2]*10**5

object=Solution()
print(object.maxProduct([-5,7,0]))