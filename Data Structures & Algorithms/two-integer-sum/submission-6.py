class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = dict()
       
        for i in range(len(nums)):
            if target - nums[i] in seen.keys():
                return sorted([i, seen[target - nums[i]]])
            seen[nums[i]]= i 
        
