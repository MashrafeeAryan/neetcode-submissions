class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        """

        brute force wou be to try every one
Starting directly at that station can never give us more fuel than we already had when arriving there.

If we failed even with that extra fuel, starting there with an empty tank cannot help us

        """
        
        if sum(gas) < sum(cost):
            return -1
        
        tank = 0
        start = 0
        for i in range(len(gas)):
            tank+= gas[i] - cost[i]

            if tank < 0:
                start = i + 1
                tank = 0
        
        return start