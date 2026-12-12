class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        1. Group all anagrams together in sublsit
        - same freq characters go together
        1. Create a strs_dict = deafaultdict(list)
        2. loop through strs
        3. have a character list of 26 len for 26 letters we are trying to amke a key out of freq for characters
        3. loop throigh each cahracter in those
        4. add 1 to character index

        """

        strs_dict = defaultdict(list)

        for s in strs:
            characters = [0]*26

            for char in s:

                index = ord(char) - ord("a")
                characters[index] +=1
            
            key = tuple(characters)
            strs_dict[key].append(s)

        
        return [i for i in strs_dict.values()]