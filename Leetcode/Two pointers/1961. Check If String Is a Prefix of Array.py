'''Given a string s and an array of strings words, determine whether s is a prefix string of words.

A string s is a prefix string of words if s can be made by concatenating the first k strings in words for some positive k no larger than words.length.

Return true if s is a prefix string of words, or false otherwise.

 

Example 1:

Input: s = "iloveleetcode", words = ["i","love","leetcode","apples"]
Output: true
Explanation:
s can be made by concatenating "i", "love", and "leetcode" together.'''


class Solution:
    def isPrefixString(self, s: str, words: list[str]) -> bool:
        ind=0
        n=len(s)
        for word in words:
            word_len=len(word)
            for j in range(word_len):
                if word[j]!=s[ind]:
                    return False
                ind+=1
                if ind==n and j<(word_len-1):
                    return False
            if ind==n:
                break
        if ind<n:
            return False
        return True

object=Solution()
print(object.isPrefixString("iloveleetcode",["i","love","leetcode","apples"]))