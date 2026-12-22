class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        op = []
        d = {}

        for s in strs:
            sorted_word = ''.join((sorted(s)))
            if(sorted_word in d):
                d[sorted_word].append(s)
            else:
                d[sorted_word] = [s]

        for key in d:
            op.append(d[key])
        
        return op