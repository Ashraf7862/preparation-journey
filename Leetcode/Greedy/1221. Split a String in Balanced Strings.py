'''Balanced strings are those that have an equal quantity of 'L' and 'R' characters.

Given a balanced string s, split it into some number of substrings such that:

Each substring is balanced.
Return the maximum number of balanced strings you can obtain.

 

Example 1:

Input: s = "RLRRLLRLRL"
Output: 4
Explanation: s can be split into "RL", "RRLL", "RL", "RL", each substring contains same number of 'L' and 'R'.'''

class Solution:
    def balancedStringSplit(self, s: str) -> int:
        count=0
        open=0
        for i in s:
            if i=='L':
                open+=1
            else:
                open-=1
            if open==0:
                count+=1
        return count

object=Solution()
print(object.balancedStringSplit('RLRRLLRRLL'))