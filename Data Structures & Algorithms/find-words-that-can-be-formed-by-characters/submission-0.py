class Solution:
    def countCharacters(self, words: List[str], chars: str) -> int:
        new_chars = {}
        result = 0
        for char in chars:
            new_chars[char] = new_chars.get(char, 0) + 1
        
        for word in words:
            temp_chars = new_chars.copy()
            valid = True
            for element in word:
                if element not in new_chars or temp_chars[element] == 0:
                    valid = False
                    break

                temp_chars[element] -= 1
            
            if valid == True:
                result += len(word)
        
        return result



        
            
            
