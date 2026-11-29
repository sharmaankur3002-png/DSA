# You are given a string s. Return true if the string is palindrome, otherwise false.
# A string is called palindrome if it reads the same forward and backward.

class Solution:
    def palindrome_string(self,s):
        
        left = 0
        right = len(s)-1
        
        while left < right :
            if s[left] != s[right]:
                return False
            
            left+=1
            right-=1
            
        return True


def main():
    s = input("Give me any string : ")
    
    result = Solution()
    check = result.palindrome_string(s)
    if check :
        print(s," is palindrome.")
    else:
        print(s,"is not palindrome.")
    
if __name__ == "__main__":
    main()