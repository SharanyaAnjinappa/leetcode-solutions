class Solution:
    def closestPrimes(self, left: int, right: int) -> list[int]:
        if right<2:return [-1,-1]
        is_prime=[True]*(right+1)
        is_prime[0]=False
        is_prime[1]=False
        for i in range(2,int(right*0.5)+1):
            if is_prime[i]:
                for j in range(i*i,right+1,i):
                    is_prime[j]=False
        answer=[-1,-1]
        previous=-1
        min_diff=float('inf')
        for num in range(max(left,2),right+1):
            if is_prime[num]:
                if previous!= -1:
                    diff= num-previous
                    if diff<min_diff:
                        min_diff=diff
                        answer=[previous,num]
                previous=num
        return answer