class Solution:
    def isPalindrome(self, x: int) -> bool:
        """ if(x<0 or (x%10==0 and x!=0)):return False
        reversed_no=0
        while(x>reversed_no):
            reversed_no=reversed_no*10+x%10
            x//=10
        return x==reversed_no or x==reversed_no//10*"""
        x= str(x)
        return x==x[::-1]