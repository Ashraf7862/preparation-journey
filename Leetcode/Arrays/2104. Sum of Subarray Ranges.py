'''You are given an integer array nums. The range of a subarray of nums is the difference between the largest and smallest element in the subarray.

Return the sum of all subarray ranges of nums.

A subarray is a contiguous non-empty sequence of elements within an array.

 

Example 1:

Input: nums = [1,2,3]
Output: 4
Explanation: The 6 subarrays of nums are the following:
[1], range = largest - smallest = 1 - 1 = 0 
[2], range = 2 - 2 = 0
[3], range = 3 - 3 = 0
[1,2], range = 2 - 1 = 1
[2,3], range = 3 - 2 = 1
[1,2,3], range = 3 - 1 = 2
So the sum of all ranges is 0 + 0 + 0 + 1 + 1 + 2 = 4.'''


class Solution:
    def subArrayRanges(self, nums: list[int]) -> int:
        n=len(nums)
        s=0
        for i in range(n-1):
            min_elem=nums[i]
            max_elem=nums[i]
            for j in range(i+1,n):
                min_elem=min(min_elem,nums[j])
                max_elem=max(max_elem,nums[j])
                s+=max_elem-min_elem
        return s


object=Solution()
print(object.subArrayRanges([1,2,3]))