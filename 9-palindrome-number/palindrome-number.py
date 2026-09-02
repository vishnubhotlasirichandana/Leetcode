class Solution(object):
    def isPalindrome(self, x):
        temp = 0
        temp = x 
        rev = 0
        while x>0:
            digit = x%10
            rev = (rev*10) + digit
            x = x//10
        return rev == temp
            
        

        