class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        """
        1. We need to group all strings that have same frequency of letters together
        2. create a dict to store the groups 
        we loop through strs
        3. declare a character list with len(26) because 
        3. loop through every char in a word of strs
        4. We find the index of char using
            index = ord(current char) - ord(a)
            character[index]+=1
        5. we use the character as a key in the dict we created and add the word
        6. if the word is already there append it or reate a new list
        7. return just the list values of the dict

        """
        strs_dict = defaultdict(list)

        for word in strs:
            character = [0]*26
            for char in word:
                index = ord(char) - ord("a")
                character[index]+=1

            key = tuple(character)

            strs_dict[key].append(word)
        

        return [i for i in strs_dict.values()]