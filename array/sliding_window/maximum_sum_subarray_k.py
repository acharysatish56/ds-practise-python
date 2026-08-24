#Given an array of integers arr[]  and a number k. Return the maximum sum of a subarray of size k.

# Note: A subarray is a contiguous part of any given array.

# Examples:

# Input: arr[] = [100, 200, 300, 400], k = 2
# Output: 700
# Explanation: arr2 + arr3 = 700, which is maximum.


class MaximumSumSubarrayK:

    def maxSumSubarray(self, arr, k):
        n = len(arr)
        if n < k:
            return -1  # Not enough elements for a subarray of size k

        # Calculate the sum of the first window of size k
        max_sum = sum(arr[:k])
        current_sum = max_sum

        # Slide the window from start to end of the array
        for i in range(k, n):
            current_sum += arr[i] - arr[i - k]  # Add next element and remove the first element of the previous window
            max_sum = max(max_sum, current_sum)  # Update max_sum if current_sum is greater

        return max_sum


# Example usage:
if __name__ == "__main__":
    arr = [100, 200, 300, 400]
    k = 2
    max_sum_subarray = MaximumSumSubarrayK()
    result = max_sum_subarray.maxSumSubarray(arr, k)
    print(result)  # Output: 700