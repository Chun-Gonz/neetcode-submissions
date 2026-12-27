class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagrams = {}

        for word in strs:

            word_key = tuple(sorted(word))

            if word_key not in anagrams:
                anagrams[word_key]=[]
                anagrams[word_key].append(word)
            else:
                anagrams[word_key].append(word)
                
        return list(anagrams.values())
        
        