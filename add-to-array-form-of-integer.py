class Solution:
    def addToArrayForm(self, num, k):
        s=''.join(map(str,num))
        a=int(s)+k
        return [int(i) for i in str(a)]
