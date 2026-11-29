# Given a string s, representing a large integer, the task is to return the largest-valued odd integer 
# (as a string) that is a substring of the given string s.
# The number returned should not have leading zero's. But the given input string may have leading zero. 
# (If no odd number is found, then return empty string.)


class Solution:
    def largestOdd(self,s):
   
        for num in range(len(s)-1,-1,-1) :
          if s[num] in "13579" :
            return s[:num+1].lstrip("0")
        
        return ""
                

def main():
    s = input("Give me any string : ")
    
    result = Solution()
    check = result.largestOdd(s)

    print(check," is largest odd number.")

    
if __name__ == "__main__":
    main()