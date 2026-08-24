#Given an array arr[] consisting of only 0’s and 1’s, return count of the maximum number of consecutive 1’s or 0’s present in the array. 

#Examples:

#Input: arr[] = [0, 1, 0, 1, 1, 1, 1]
#Output: 4
#Explanation: The maximum number of consecutive 1’s in the array is 4 from index 3-6.


# Input: arr[] = [0, 0, 1, 0, 1, 0]
# Output: 2
# Explanation: The maximum number of consecutive 0’s in the array is 2 from index 0-1.

class MaxConsecutiveOnes:

    def findMaxConsecutiveOnes(self, arr):
        max_count = 0
        current_count = 0

        for num in arr:
            if num == 1:
                current_count += 1
                max_count = max(max_count, current_count)
            else:
                current_count = 0

        return max_count

# Example usage:
if __name__ == "__main__":
    arr = [0, 1, 0, 1, 1, 1, 1]
    max_consecutive = MaxConsecutiveOnes()
    result = max_consecutive.findMaxConsecutiveOnes(arr)
    print(result)  # Output: 4