'''You are given an array nums, where each number in the array appears either once or twice.

Return the bitwise XOR of all the numbers that appear twice in the array, or 0 if no number appears twice.

 

Example 1:

Input: nums = [1,2,1,3]

Output: 1

Explanation:

The only number that appears twice in nums is 1.'''

class Solution:
    def duplicateNumbersXOR(self, nums):
        vis=set()
        s=0
        for i in nums:
            if i in vis:
                s^=i
            vis.add(i)
        return s

object=Solution()
print(object.duplicateNumbersXOR([1,2,1,3]))