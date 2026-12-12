'''Given an array of integers nums, return the number of good pairs.

A pair (i, j) is called good if nums[i] == nums[j] and i < j.

 

Example 1:

Input: nums = [1,2,3,1,1,3]
Output: 4
Explanation: There are 4 good pairs (0,3), (0,4), (3,4), (2,5) 0-indexed.'''

class Solution:
    def numIdenticalPairs(self, nums: list[int]) -> int:
        d={}
        for i in nums:
            d[i]=d.setdefault(i,0)+1
        s=0
        for i in d.values():
            s+=(i*(i-1))//2
        return s

object=Solution()
print(object.numIdenticalPairs([1,2,3,1,1,3]))
