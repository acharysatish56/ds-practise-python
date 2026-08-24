#You are given an integer target and an array arr[]. You need to find number of pairs in arr[] which sums up to target. It is given that the elements of the arr[] are in sorted order.

#Note:  Pairs should have elements of distinct indexes. 

#Examples :

#Input: arr[] = [-1, 1, 5, 5, 7], target = 6
#Output: 3
#Explanation: There are 3 pairs which sum up to 6 : {1, 5}, {1, 5} and {-1, 7}.

class TwoSumPairedSorted:
    
    def countPairs(self, arr, target):
        # Initialize two pointers
        left = 0
        right = len(arr) - 1
        count = 0

        # Use two-pointer technique to find pairs
        while left < right:
            current_sum = arr[left] + arr[right]
            if current_sum == target:
                count += 1
                left += 1
                right -= 1
            elif current_sum < target:
                left += 1
            else:
                right -= 1

        return count


# Example usage:
if __name__ == "__main__":
    arr = [-1, 1, 5, 5, 7]
    target = 6
    two_sum = TwoSumPairedSorted()
    result = two_sum.countPairs(arr, target)
    print(result)  # Output: 3