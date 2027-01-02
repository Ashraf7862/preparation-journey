'''Given an alphanumeric string s, return the second largest numerical digit that appears in s, or -1 if it does not exist.

An alphanumeric string is a string consisting of lowercase English letters and digits.

 

Example 1:

Input: s = "dfa12321afd"
Output: 2
Explanation: The digits that appear in s are [1, 2, 3]. The second largest digit is 2.'''

class Solution:
    def secondHighest(self, s: str) -> int:
        m=n=-1
        for i in s:
            if i.isdigit():
                if int(i)>m:
                    n,m=m,int(i)
                elif int(i)>n and int(i)<m:
                    n=int(i)
        return n

object=Solution()
print(object.secondHighest("dfa12321afd"))