class Solution:
    def isNStraightHand(self, hand: List[int], groupSize: int) -> bool:
        """
            1. We are trying to rearrange them into groupSize
            2. We groupSize ahnds..
            1. freq  = Counter(hand)
 # we get frequencies of the cards we have
            2. make a min heap of the keys of freq
            3. we have a while condiion while minstack is still there
            4. a for loop to loop through hand
            5. we want to check from start = [min_heap[0]] to start+groupSize

        """
        if len(hand) % groupSize != 0:
            return False

        freq = Counter(hand) # to see how often card appeasrs
        min_stack = list(freq.keys())

        heapq.heapify(min_stack)

        while min_stack:
            start = min_stack[0]

            for card in range(start, start+groupSize):
                if card not in freq or freq[card] == 0:
                    return False
                
                freq[card]-=1
                if freq[card] == 0:
                    if card != min_stack[0]:
                        return False
                    heapq.heappop(min_stack)
        
        return True

