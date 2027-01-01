'''You are given a positive integer n.

Let digitSum be the sum of the digits of n, and let squareSum be the sum of the squares of the digits of n.

An integer is called good if squareSum - digitSum >= 50.

Return true if n is good. Otherwise, return false.

 

Example 1:

Input: n = 1000

Output: false

Explanation:

The digits of 1000 are 1, 0, 0, and 0.
The digitSum is 1 + 0 + 0 + 0 = 1.
The squareSum is 12 + 02 + 02 + 02 = 1.
The squareSum - digitSum is 1 - 1 = 0. As 0 is not greater than or equal to 50, the output is false.'''


class Solution:
    def checkGoodInteger(self, n: int) -> bool:
        ss=0
        ds=0
        while n>0:
            r=n%10
            n//=10
            ss+=(r**2)
            ds+=r
        return True if ss-ds>=50 else False

object=Solution()
print(object.checkGoodInteger(1000))