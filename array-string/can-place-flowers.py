class Solution:
    def canPlaceFlowers(self, flowerbed: list[int], n: int) -> bool:
        canplant = 0
        for i, j in enumerate(flowerbed):
            if i == 0 and j == 0 and len(flowerbed) > 1 and flowerbed[i + 1] == 0:
                canplant += 1
                flowerbed[i] = 1
                continue
            if j == 0 and flowerbed[i - 1] == 0 and i < len(flowerbed) - 1 and flowerbed[i + 1] == 0:
                canplant += 1
                flowerbed[i] = 1
                continue
            if i == len(flowerbed) - 1 and j == 0 and flowerbed[i - 1] == 0:
                canplant += 1
                flowerbed[i] = 1
                continue
        if canplant >= n:
            return True
        return False