#You are given an array arr[] of non-negative integers. You have to move all the zeros in the array to the right end while maintaining the relative order of the non-zero elements. The operation must be performed in place, meaning you should not use extra space for another array.

#Examples:

#Input: arr[] = [1, 2, 0, 4, 3, 0, 5, 0]
#Output: [1, 2, 4, 3, 5, 0, 0, 0]
#Explanation: There are three 0s that are moved to the end.

class MovesZero:

    def pushZerosToEnd(self, arr):
        # Initialize a variable to keep track of the position of the next non-zero element
        count = 0

        # Traverse the array
        n = len(arr)
        for i in range(n):
            # If the current element is not zero, place it at the 'count' index
            if arr[i] != 0:
                arr[count] = arr[i]
                count += 1

        # After all non-zero elements have been moved to the front,
        # fill the remaining positions with zeros
        while count < n:
            arr[count] = 0
            count += 1

# Example usage:
if __name__ == "__main__":
    arr = [1, 2, 0, 4, 3, 0, 5, 0]
    mover = MovesZero()
    mover.pushZerosToEnd(arr)
    print(arr)  # Output: [1, 2, 4, 3, 5, 0, 0, 0]