'''You are given an integer array nums where the largest integer is unique.

Determine whether the largest element in the array is at least twice as much as every other number in the array. If it is, return the index of the largest element, or return -1 otherwise.

 

Example 1:

Input: nums = [3,6,1,0]
Output: 1
Explanation: 6 is the largest integer.
For every other number in the array x, 6 is at least twice as big as x.
The index of value 6 is 1, so we return 1.'''


class Solution:
    def dominantIndex(self, nums: list[int]) -> int:
        n=len(nums)
        m=max(nums)
        ind=-1
        for i in range(n):
            if nums[i]==m:
                ind=i
            elif nums[i]*2>m:
                return -1
        return ind

object=Solution()
print(object.dominantIndex([3,6,1,0]))