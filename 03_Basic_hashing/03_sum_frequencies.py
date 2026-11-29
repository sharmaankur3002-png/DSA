# Given an array of n integers, find the sum of the frequencies of the highest occurring number and 
# lowest occurring number.

class Solution():
    def addfrequency(self,arr):
        frequency ={}
        
        if not arr:
            return -1
        
        for num in arr :
            frequency[num] = frequency.get(num,0)+1
            
        minimum = min(frequency.values())
        maximum = max(frequency.values())
            
        return maximum + minimum            
        
def main():
    arr = list(map(int,input("Enter element of array(use space) : ").split()))
    result = Solution()
    element = result.addfrequency(arr)
    print("sum of the frequencies(high+low) :",element)
      
if __name__ == "__main__":
    main()