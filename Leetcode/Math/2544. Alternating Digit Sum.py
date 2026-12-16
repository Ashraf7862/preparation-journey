'''You are given a positive integer n. Each digit of n has a sign according to the following rules:

The most significant digit is assigned a positive sign.
Each other digit has an opposite sign to its adjacent digits.
Return the sum of all digits with their corresponding sign.

 

Example 1:

Input: n = 521
Output: 4
Explanation: (+5) + (-2) + (+1) = 4.'''


class Solution:
    def alternateDigitSum(self, n: int) -> int:
        s=0
        while n>0:
            r=n%10
            n//=10
            s=s*10+r
        pos=True
        res=0
        while s>0:
            r=s%10
            s//=10
            if pos:
                res+=r
                pos=False
            else:
                res-=r
                pos=True
        return res

object=Solution()
print(object.alternateDigitSum(531))