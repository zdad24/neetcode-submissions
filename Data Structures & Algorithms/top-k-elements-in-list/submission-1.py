class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        seen = {}

        for num in nums:
            seen[num] = seen.get(num, 0) + 1
        
        bucket = [[] for i in range(len(nums)+1)]

        for n, c in seen.items():
            bucket[c].append(n)
        
        res = []

        for count in range(len(nums), 0, -1):
            for num in bucket[count]:
                res.append(num)
                if len(res) == k:
                    return res

        