class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        letters1 = dict()
        letters2 = dict()

        for c in s:
            if c in letters1:
                letters1[c] +=1
            else:
                letters1[c] = 1
        
        for c in t:
            if c in letters2:
                letters2[c] +=1
            else:
                letters2[c] = 1

        
        return letters1 == letters2