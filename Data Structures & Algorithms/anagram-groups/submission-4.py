class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        anagrams = {}

        for string in strs:

            char_freq = {}  

            for char in string:
                if char not in char_freq:
                    char_freq[char]=1
                else:
                    char_freq[char]+=1
            
            char_freq_key = tuple(sorted(char_freq.items()))

            if char_freq_key not in anagrams:
                anagrams[char_freq_key]=[]
                anagrams[char_freq_key].append(string)
            else:
                anagrams[char_freq_key].append(string)

        return list(anagrams.values())
        


        

        
        