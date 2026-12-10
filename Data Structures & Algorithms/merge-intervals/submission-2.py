class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        """
        CONDITION FOR OVERLAP
        is if 
        current interval first elemnt <= previous element last elemmnt
        we sort everything first by firt element of the intervals
        The question:
        We need to check the enxt one with new intrvals but how do i keep the new nervals
        """
        intervals.sort(key=lambda x:x[0])
        results = [intervals[0]]

        for i in range(1, len(intervals)):
            current = intervals[i]
            previous = results[-1]

            if current[0] <= previous[1]:
                # there is overlap
                new_end = max(current[1], previous[1])

                results[-1][1] = new_end
            else:
                results.append(intervals[i])
        
        return results

        

        