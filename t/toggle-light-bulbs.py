class Solution:
    def toggleLightBulbs(self, bulbs: list[int]) -> list[int]:
        return sorted(
            b
            for b, c in Counter(bulbs).items() 
            if c % 2 == 1)
      
