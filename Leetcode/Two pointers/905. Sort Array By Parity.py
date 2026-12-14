'''Given an integer array nums, move all the even integers at the beginning of the array followed by all the odd integers.

Return any array that satisfies this condition.

 

Example 1:

Input: nums = [3,1,2,4]
Output: [2,4,3,1]
Explanation: The outputs [4,2,3,1], [2,4,1,3], and [4,2,1,3] would also be accepted.'''


class Solution:
    def sortArrayByParity(self, nums: list[int]) -> list[int]:
        k=0
        for i in range(1,len(nums)):
            if nums[i]%2==0:
                nums[k],nums[i]=nums[i],nums[k]
                k+=1
            elif nums[k]%2==0:
                k+=1
        return nums

object=Solution()
print(object.sortArrayByParity([3,1,2,4]))