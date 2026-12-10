'''Given an array nums of n integers where nums[i] is in the range [1, n], return an array of all the integers in the range [1, n] that do not appear in nums.

 

Example 1:

Input: nums = [4,3,2,7,8,2,3,1]
Output: [5,6]'''

class Solution:
    def findDisappearedNumbers(self, nums):
        n=len(nums)
        for i in range(n):
            while 1<=nums[i]<=n and nums[nums[i]-1]!=nums[i]:
                nums[nums[i]-1],nums[i]=nums[i],nums[nums[i]-1]
        r=1
        l=[]
        for i in range(n):
            if nums[i]!=r:
                l.append(r)
            r+=1
        return l

object=Solution()
print(object.findDisappearedNumbers([4,3,2,7,8,2,3,1]))