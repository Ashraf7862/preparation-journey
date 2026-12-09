'''Given an integer num, repeatedly add all its digits until the result has only one digit, and return it.

 

Example 1:

Input: num = 38
Output: 2
Explanation: The process is
38 --> 3 + 8 --> 11
11 --> 1 + 1 --> 2 
Since 2 has only one digit, return it.'''

class Solution:
    def addDigits(self, num: int) -> int:
        res=0
        def func(p):
            nonlocal res
            if p<10:
                res=p
                return
            s=0
            while p>0:
                r=p%10
                p//=10
                s+=r
            func(s)
        func(num)
        return res

object=Solution()
print(object.addDigits(38))