'''Given a pattern and a string s, find if s follows the same pattern.

Here follow means a full match, such that there is a bijection between a letter in pattern and a non-empty word in s. Specifically:

Each letter in pattern maps to exactly one unique word in s.
Each unique word in s maps to exactly one letter in pattern.
No two letters map to the same word, and no two words map to the same letter.
 

Example 1:

Input: pattern = "abba", s = "dog cat cat dog"

Output: true

Explanation:

The bijection can be established as:

'a' maps to "dog".
'b' maps to "cat".'''


class Solution:
    def wordPattern(self, pattern: str, s: str) -> bool:
        s=s.split(' ')
        if len(pattern)!=len(s):
            return False
        d={}
        seen=set()
        for i,j in zip(pattern, s):
            if i in d:
                if d[i]!=j:
                    return False
            else:
                if j in seen:
                    return False
                seen.add(j)
                d[i]=j
        return True

object=Solution()
print(object.wordPattern("abba","dog cat cat dog"))