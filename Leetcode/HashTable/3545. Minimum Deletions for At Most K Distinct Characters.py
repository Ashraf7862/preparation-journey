'''You are given a string s consisting of lowercase English letters, and an integer k.

Your task is to delete some (possibly none) of the characters in the string so that the number of distinct characters in the resulting string is at most k.

Return the minimum number of deletions required to achieve this.

 

Example 1:

Input: s = "abc", k = 2

Output: 1

Explanation:

s has three distinct characters: 'a', 'b' and 'c', each with a frequency of 1.
Since we can have at most k = 2 distinct characters, remove all occurrences of any one character from the string.
For example, removing all occurrences of 'c' results in at most k distinct characters. Thus, the answer is 1.'''


class Solution:
    def minDeletion(self, s: str, k: int) -> int:
        d={}
        for i in s:
            d[i]=d.setdefault(i,0)+1
        d=dict(sorted(d.items(),key = lambda x:x[1]))
        n=len(d)
        if n<=k:
            return 0
        r=0
        count=0
        for j in d.values():
            if r==n-k:
                return count
            count+=j
            r+=1


object=Solution()
print(object.minDeletion("abc",2))