class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        left = 0
        right = len(numbers) - 1
        while left < right:
            num = numbers[left] + numbers[right]
            if target > num:
                left += 1
            elif target < num:
                right -= 1
            else:
                return [left + 1, right + 1]
        return False