class Solution:
    def reverseWords(self, s: str) -> str:
        i = len(s) - 1
        op = []

        while(i >= 0):
            while i >= 0 and s[i] == ' ':
                i -= 1

            if i < 0 :
                break

            j = i
            while i >= 0 and s[i] != ' ':
                i -= 1 
            op.append(s[i+1:j+1])
        
        return ' '.join(op)


        print(' '.join(op[::-1]))