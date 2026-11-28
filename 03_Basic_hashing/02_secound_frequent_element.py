# Given an array of n integers, find the second most frequent element in it.
# If there are multiple elements that appear second most frequent times, find the smallest of them.
# If second most frequent element does not exist return -1.

class Solution():
    def second_most_frequent(self,arr):
        frequency ={}
        
        if not arr:
            return -1
        
        for num in arr :
            frequency[num] = frequency.get(num,0)+1
            
        unique_frequency = set(frequency.values())
        
        sort_frequency = sorted(unique_frequency,reverse=True)
        
        if len(sort_frequency)<2:
            return -1
        
        second_max = sort_frequency[1]
        
        answer = min(num for num,frequency in frequency.items()
                     if frequency==second_max)
        
        
        return answer 

 
def main():
    arr = list(map(int,input("Enter element of array : ").split()))
    result = Solution()
    element =result.second_most_frequent(arr)
    print("Second most frequent element :",element)
      
if __name__ == "__main__":
    main()