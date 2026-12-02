# Write a function to find the longest common prefix string amongst an array of strings.
# If there is no common prefix, return an empty string "".

class Solution:
    def longestCommonPrefix(self,arr):
        
        if not arr :
            return ""
        arr = sorted(arr)
        
        first = arr[0]
        last = arr[-1]
        
        new_arr = ""
        
        for i in range(min(len(first),len(last))):
            if first[i]!=last[i]:
                break 
            
            new_arr += first[i]
            
        return new_arr
                
            
def main() -> None:
    arr = list((input("Enter strings(seperate by space): ").split()))
    
    solution = Solution()
    answer = solution.longestCommonPrefix(arr)
    
    print("Longest Common Prefix is :",answer)


    
if __name__ == "__main__":
    main()