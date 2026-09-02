1class Solution(object):
2    def reverse(self, x):
3        """
4        :type x: int
5        :rtype: int
6        """
7        sign = [1,-1][x<0]
8        rst = sign * int(str(abs(x))[::-1])
9        return rst if -(2**31)-1 < rst < 2**31 else 0
10        