'''You are given a 0-indexed integer array nums of size n.

Define two arrays leftSum and rightSum where:

leftSum[i] is the sum of elements to the left of the index i in the array nums. If there is no such element, leftSum[i] = 0.
rightSum[i] is the sum of elements to the right of the index i in the array nums. If there is no such element, rightSum[i] = 0.
Return an integer array answer of size n where answer[i] = |leftSum[i] - rightSum[i]|.

 

Example 1:

Input: nums = [10,4,8,3]
Output: [15,1,11,22]
Explanation: The array leftSum is [0,10,14,22] and the array rightSum is [15,11,3,0].
The array answer is [|0 - 15|,|10 - 11|,|14 - 3|,|22 - 0|] = [15,1,11,22].'''


class Solution:
    def leftRightDifference(self, nums):
        n=len(nums)
        ls=[0]*n
        rs=[0]*n
        r=n-2
        for i in range(1,n):
            ls[i]=ls[i-1]+nums[i-1]
            rs[r]=rs[r+1]+nums[r+1]
            r-=1
        res=[]
        for i,j in zip(ls,rs):
            res.append(abs(i-j))
        return res

object=Solution()
print(object.leftRightDifference([10,4,8,3]))