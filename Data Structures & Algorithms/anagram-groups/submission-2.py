class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        
        lettercounts = dict()
        res = []
        for word in strs:
            letters = dict()
            for c in word:
                if c in letters:
                    letters[c]+=1
                else:
                    letters[c]=1
            
            letters = sorted(letters.items())

            if tuple(letters) in lettercounts:
                lettercounts[tuple(letters)] += [word]
            else:
                lettercounts[tuple(letters)] = [word]

        
        for key, value in lettercounts.items():
            res.append(value)
        
        return res
            