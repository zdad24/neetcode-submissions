class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = []
        prefix = []
        postfix = []

        count = 1
        for num in nums:
            count*=num
            prefix.append(count)

        count = 1
        for num in reversed(nums):
            count*=num
            postfix.append(count)

        postfix = postfix[::-1]
       
        for i in range(len(nums)):
            if (i-1 < 0):
                res.append(1*postfix[i+1])
            elif(i+1 > len(nums)-1):
                res.append(prefix[i-1]*1)
            else:
                res.append(prefix[i-1]*postfix[i+1])
        return res