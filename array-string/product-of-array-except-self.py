class Solution:
    def productExceptSelf(self, nums: list[int]) -> list[int]:
        left_multiplayer = 1
        right_multiplayer = 1
        n = len(nums)

        left = [0] * n
        right = [0] * n
        answer = [0] * n

        for i in range(n):
            j = -i - 1

            left[i] = left_multiplayer
            right[j] = right_multiplayer

            left_multiplayer *= nums[i]
            right_multiplayer *= nums[j]

        for i in range(n):
            answer[i] = left[i] * right[i]

        return answer

test = Solution()

print(test.productExceptSelf([1, 2, 3, 4]))