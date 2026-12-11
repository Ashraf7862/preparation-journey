'''Given two strings s and t, determine if they are isomorphic.

Two strings s and t are isomorphic if the characters in s can be replaced to get t.

All occurrences of a character must be replaced with another character while preserving the order of characters. No two characters may map to the same character, but a character may map to itself.

 

Example 1:

Input: s = "egg", t = "add"

Output: true

Explanation:

The strings s and t can be made identical by:

Mapping 'e' to 'a'.
Mapping 'g' to 'd'.'''

class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(t)!=len(s):
            return False
        d={}
        seen=set()
        for i,j in zip(s,t):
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
print(object.isIsomorphic("egg","add"))