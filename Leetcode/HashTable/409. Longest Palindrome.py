'''Given a string s which consists of lowercase or uppercase letters, return the length of the longest palindrome that can be built with those letters.

Letters are case sensitive, for example, "Aa" is not considered a palindrome.

 

Example 1:

Input: s = "abccccdd"
Output: 7
Explanation: One longest palindrome that can be built is "dccaccd", whose length is 7.
'''

class Solution:
    def longestPalindrome(self, s: str) -> int:
        d={}
        for i in s:
            d[i]=d.setdefault(i,0)+1
        found=False
        n=len(s)
        for i,j in d.items():
            if found and j%2!=0:
                n-=1
            if j%2!=0:
                found=True
        return n

object=Solution()
print(object.longestPalindrome("abccccdd"))