# Given an array arr[] with non-negative integers representing the height of blocks. 
# If the width of each block is 1, compute how much water can be trapped between the blocks during the rainy season. 

# Examples:

# Input: arr[] = [3, 0, 1, 0, 4, 0, 2]
# Output: 10
# Explanation: Total water trapped = 0 + 3 + 2 + 3 + 0 + 2 + 0 = 10 units.

class TrappingRainWater:

    def trap(self, arr):
        n = len(arr)
        if n == 0:
            return 0

        # Initialize two pointers and variables to keep track of the maximum heights
        left, right = 0, n - 1
        left_max, right_max = arr[left], arr[right]
        water_trapped = 0

        # Use two-pointer technique to calculate trapped water
        while left < right:
            if left_max < right_max:
                left += 1
                left_max = max(left_max, arr[left])
                water_trapped += left_max - arr[left]
            else:
                right -= 1
                right_max = max(right_max, arr[right])
                water_trapped += right_max - arr[right]

        return water_trapped

# Example usage:
if __name__ == "__main__":
    arr = [3, 0, 1, 0, 4, 0, 2]
    rain_water = TrappingRainWater()
    result = rain_water.trap(arr)
    print(result)  # Output: 10