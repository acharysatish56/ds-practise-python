#Given an array arr[] and an integer target, determine if there exists a triplet in the array whose sum equals the given target.

#Return true if such a triplet exists, otherwise, return false.

#Examples: 

#Input: arr[] = [1, 4, 45, 6, 10, 8], target = 13
#Output: true 
#Explanation: The triplet {1, 4, 8} sums up to 13.

class TripletSumArray:

    def hasTripletWithSum(self, arr, target):
        # Sort the array to use two-pointer technique
        arr.sort()
        n = len(arr)

        # Iterate through the array
        for i in range(n - 2):
            left = i + 1
            right = n - 1

            # Use two-pointer technique to find the other two elements
            while left < right:
                current_sum = arr[i] + arr[left] + arr[right]
                if current_sum == target:
                    return True
                elif current_sum < target:
                    left += 1
                else:
                    right -= 1

        return False

# Example usage:
if __name__ == "__main__":
    arr = [1, 4, 45, 6, 10, 8]
    target = 13
    triplet_sum = TripletSumArray()
    result = triplet_sum.hasTripletWithSum(arr, target)
    print(result)  # Output: True