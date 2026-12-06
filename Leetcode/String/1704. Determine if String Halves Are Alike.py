'''You are given a string s of even length. Split this string into two halves of equal lengths, and let a be the first half and b be the second half.

Two strings are alike if they have the same number of vowels ('a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'). Notice that s contains uppercase and lowercase letters.

Return true if a and b are alike. Otherwise, return false.

 

Example 1:

Input: s = "book"
Output: true
Explanation: a = "bo" and b = "ok". a has 1 vowel and b has 1 vowel. Therefore, they are alike.'''

class Solution:
    def halvesAreAlike(self, s: str) -> bool:
        n=len(s)
        t=n//2
        first=0
        second=0
        v={'a','e','i','o','u','A','E','I','O','U'}
        for i in range(n):
            if i<t:
                if s[i] in v:
                    first+=1
            else:
                if s[i] in v:
                    second+=1
        return True if first==second else False

object=Solution()
print(object.halvesAreAlike("book"))