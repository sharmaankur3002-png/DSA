# Given an array nums of n integers, find the most frequent element in it i.e., the element that occurs the maximum
# number of times. If there are multiple elements that appear a maximum number of times, find the smallest of them.


class Solution :
    def most_frequent_element(self,arr):
        
        if not arr :
            return None
        
        frequency = {}
        
        #found the frequence of all element
        
        for num in arr :
            frequency[num] = frequency.get(num, 0) + 1
            
        
        maximum = max(frequency.values()) 
        
        #found the smallest number with highest frequency
        
        minimum_number = min(num for num,count in frequency.items() 
                             if count == maximum )
        
        return minimum_number
                                     
def main():
    
    arr =[]
    n = int(input("Enter size of array : "))
    
    for i in range (n) :
        num = int(input("Enter number :"))
        
        arr.append(num)
    
    result = Solution()
    max_frequent = result.most_frequent_element(arr)
    print("Most Frequent Element:",max_frequent)
    
    
if __name__ == "__main__" :
    main()