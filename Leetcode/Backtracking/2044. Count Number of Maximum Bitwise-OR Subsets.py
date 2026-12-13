'''Given an integer array nums, find the maximum possible bitwise OR of a subset of nums and return the number of different non-empty subsets with the maximum bitwise OR.

An array a is a subset of an array b if a can be obtained from b by deleting some (possibly zero) elements of b. Two subsets are considered different if the indices of the elements chosen are different.

The bitwise OR of an array a is equal to a[0] OR a[1] OR ... OR a[a.length - 1] (0-indexed).

 

Example 1:

Input: nums = [3,1]
Output: 2
Explanation: The maximum possible bitwise OR of a subset is 3. There are 2 subsets with a bitwise OR of 3:
- [3]
- [3,1]'''


class Solution:
    def countMaxOrSubsets(self, nums) -> int:
        total=0
        for i in nums:
            total|=i
        n=len(nums)
        count=0
        def func(i,s,elem):
            nonlocal count
            if i>=n:
                if s==total and elem>0:
                    count+=1
                return
            func(i+1,s|nums[i],elem+1)
            func(i+1,s,elem)
        func(0,0,0)
        return count
object=Solution()
print(object.countMaxOrSubsets([3,1]))