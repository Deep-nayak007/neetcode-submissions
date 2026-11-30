class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        for i in range(len(stones) -1):
            if(len(stones)<= 1 ):
                break
            stones.sort()
            x = stones[-1]
            y = stones[-2]
            stones = stones[:-2]  
            if x != y:
                stones.append(x - y)
        if len(stones) == 1:
            return stones[0]
        return 0                    