# Given a string, the task is to reverse it. The string is represented by an array of characters s.
# Perform the reversal in place with O(1) extra memory.

class Solution:
    def reverse_string(self,s):
        
        if not s :
            return 
        
        left = 0 
        right = len(s)-1
        
        while left < right:
            s[left],s[right] = s[right],s[left]
            
            left+=1
            right-=1
            
        return s


def main():
    s = list(input("Give me any string : "))
    
    result = Solution()
    reverse = result.reverse_string(s)
    print(reverse)
    
if __name__ == "__main__":
    main()