'''A distinct string is a string that is present only once in an array.

Given an array of strings arr, and an integer k, return the kth distinct string present in arr. If there are fewer than k distinct strings, return an empty string "".

Note that the strings are considered in the order in which they appear in the array.

 

Example 1:

Input: arr = ["d","b","c","b","c","a"], k = 2
Output: "a"
Explanation:
The only distinct strings in arr are "d" and "a".
"d" appears 1st, so it is the 1st distinct string.
"a" appears 2nd, so it is the 2nd distinct string.
Since k == 2, "a" is returned. '''

class Solution:
    def kthDistinct(self, arr, k) :
        d={}
        for i in arr:
            d[i]=d.setdefault(i,0)+1
        count=0
        for i,j in d.items():
            if j==1:
                count+=1
                if count==k:
                    return i
        return ""

object=Solution()
print(object.kthDistinct(["d","b","c","b","c","a"],2))