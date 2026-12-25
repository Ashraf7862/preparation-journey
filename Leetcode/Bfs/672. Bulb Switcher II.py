'''There is a room with n bulbs labeled from 1 to n that all are turned on initially, and four buttons on the wall. Each of the four buttons has a different functionality where:

Button 1: Flips the status of all the bulbs.
Button 2: Flips the status of all the bulbs with even labels (i.e., 2, 4, ...).
Button 3: Flips the status of all the bulbs with odd labels (i.e., 1, 3, ...).
Button 4: Flips the status of all the bulbs with a label j = 3k + 1 where k = 0, 1, 2, ... (i.e., 1, 4, 7, 10, ...).
You must make exactly presses button presses in total. For each press, you may pick any of the four buttons to press.

Given the two integers n and presses, return the number of different possible statuses after performing all presses button presses.

 

Example 1:

Input: n = 1, presses = 1
Output: 2
Explanation: Status can be:
- [off] by pressing button 1
- [on] by pressing button 2'''

from collections import deque

class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        bulb=(1<<n)-1
        vis=set((bulb,0))
        q=deque([(bulb,0)])
        count=0
        while q:
            k,p=q.popleft()
            if p==presses:
                count+=1
                continue
            button1=k^bulb
            button2=k
            for i in range(2,n+1,2):
                button2^=(1<<(n-i))
            button3=k
            for i in range(1,n+1,2):
                button3^=(1<<(n-i))
            button4=k
            for i in range(1,n+1,3):
                button4^=(1<<(n-i))
            for i in [button1,button2,button3,button4]:
                if (i,p+1) not in vis:
                    vis.add((i,p+1))
                    q.append((i,p+1))
        return count

object=Solution()
print(object.flipLights(1,1))