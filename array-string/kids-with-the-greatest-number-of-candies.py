class Solution:
    def kidsWithCandies(self, candies: list[int], extraCandies: int) -> list[bool]:
        greatest = candies[0]
        result = [False] * len(candies)
        for i in candies:
            if greatest < i:
                greatest = i
        
        for i, j in enumerate(candies):
            if j + extraCandies >= greatest:
                result[i] = True
        
        return result