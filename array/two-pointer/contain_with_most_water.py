#Given an array arr[] of non-negative integers, where each element arr[i] represents the height of the vertical lines, find the maximum amount of water that can be contained between any two lines, together with the x-axis.

#Note: In the case of a single vertical line it will not be able to hold water.

#Examples:

#Input: arr[] = [1, 5, 4, 3]
#Output: 6
#Explanation: 5 and 3 are 2 distance apart. So the size of the base is 2. Height of container = min(5, 3) = 3. So, total area to hold water = 3 * 2 = 6.

class ContainWithMostWater:

    def maxArea(self, arr):
        # Initialize two pointers
        left = 0
        right = len(arr) - 1
        max_area = 0

        # Use two-pointer technique to find the maximum area
        while left < right:
            # Calculate the current area
            height = min(arr[left], arr[right])
            width = right - left
            current_area = height * width

            # Update max_area if current_area is greater
            max_area = max(max_area, current_area)

            # Move the pointer pointing to the shorter line inward
            if arr[left] < arr[right]:
                left += 1
            else:
                right -= 1

        return max_area


# Example usage:
if __name__ == "__main__":
    arr = [1, 5, 4, 3]
    container = ContainWithMostWater()
    result = container.maxArea(arr)
    print(result)  # Output: 6