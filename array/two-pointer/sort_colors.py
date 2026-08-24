#Given an array arr[] containing only 0s, 1s, and 2s. Sort the array in ascending order.
#Note: You need to solve this problem without utilizing the built-in sort function.

#Examples:

#Input: arr[] = [0, 1, 2, 0, 1, 2]
#Output: [0, 0, 1, 1, 2, 2]
#Explanation: 0s, 1s and 2s are segregated into ascending order.


class SortColors:

    def sortColors(self, arr):
        # Initialize pointers for the current position of 0s, 1s, and 2s
        low = 0
        mid = 0
        high = len(arr) - 1

        # Traverse the array
        while mid <= high:
            if arr[mid] == 0:
                # Swap arr[low] and arr[mid]
                arr[low], arr[mid] = arr[mid], arr[low]
                low += 1
                mid += 1
            elif arr[mid] == 1:
                mid += 1
            else:  # arr[mid] == 2
                # Swap arr[mid] and arr[high]
                arr[mid], arr[high] = arr[high], arr[mid]
                high -= 1


#Example usage:
if __name__ == "__main__":
    arr = [0, 1, 2, 0, 1, 2]
    sorter = SortColors()
    sorter.sortColors(arr)
    print(arr)  # Output: [0, 0, 1, 1, 2, 2]


