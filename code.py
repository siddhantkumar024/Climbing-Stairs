
class Solution:
    def climbStairs(self, n: int) -> int:
       #using fibnico series (only returning f2 last sum)
        f1=0
        f2=1
        c=0
        su=0
        if n<0:
            return null
        elif n==1:
            return 1
        else:
            while n>c:
                s=f1+f2
                
                f1=f2
                f2=s
                
                
                c+=1
        return (f2)
        
