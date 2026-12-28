'''You are given an integer array lights of length n, representing positions 0 through n - 1 on a road.

For each position i:

If lights[i] = v, where v > 0, there is a working bulb at position i that illuminates every position from max(0, i - v) to min(n - 1, i + v), inclusive.
If lights[i] = 0, there is no working bulb at position i.
A position is visible if it is illuminated by at least one working bulb.

You may install additional bulbs at any positions. Each additional bulb installed at position j illuminates positions from max(0, j - 1) to min(n - 1, j + 1), inclusive.

Return the minimum number of additional bulbs required to make every position on the road visible.

 

Example 1:

Input: lights = [0,0,0,0]

Output: 2

Explanation:

One optimal placement is:

Install an additional bulb at position 1, illuminating positions [0, 1, 2].
Install an additional bulb at position 3, illuminating positions [2, 3].
Therefore, the minimum number of additional bulbs required is 2.'''

class Solution:
    def minLights(self, lights: list[int]) -> int:
        n=len(lights)
        if n==1 and lights[0]==0:
            return 1
        prefix=[0]*n
        prefix[0]=lights[0]+1 if lights[0]>0 else 0
        for i in range(1,n):
            if lights[i]>0:
                prefix[i]=max(lights[i]+1,prefix[i-1]-1)
            elif prefix[i-1]>0:
                prefix[i]=prefix[i-1]-1
        suffix=[0]*n
        suffix[-1]=lights[-1]+1 if lights[-1]>0 else 0
        for i in range(n-2,-1,-1):
            if lights[i]>0:
                suffix[i]=max(lights[i]+1,suffix[i+1]-1)
            elif suffix[i+1]>0:
                suffix[i]=suffix[i+1]-1
        count=0
        i=0
        while i<n:
            if prefix[i]==0 and suffix[i]==0:
                count+=1
                i+=3
            else:
                i+=1
        return count

object=Solution()
print(object.minLights([0,0,0,0]))