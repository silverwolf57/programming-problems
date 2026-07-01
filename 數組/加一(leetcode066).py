class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        s="".join(digits)
        n=int(s)+1
        s1=str(n)
        return list(s1)
