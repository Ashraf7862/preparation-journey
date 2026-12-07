'''You have n coins and you want to build a staircase with these coins. The staircase consists of k rows where the ith row has exactly i coins. The last row of the staircase may be incomplete.

Given the integer n, return the number of complete rows of the staircase you will build.

 

Example 1:


Input: n = 5
Output: 2
Explanation: Because the 3rd row is incomplete, we return 2.'''

class Solution:
    def arrangeCoins(self, n: int) -> int:
        r=1
        t=2
        count=1
        while r<n:
            r+=t
            t+=1
            count+=1
        return count if r==n else count-1

object=Solution()
print(object.arrangeCoins(5))