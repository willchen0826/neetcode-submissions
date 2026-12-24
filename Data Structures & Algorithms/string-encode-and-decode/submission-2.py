class Solution:

    def encode(self, strs: List[str]) -> str:
        result = []

        for element in strs:
            new_element = str(len(element)) + "#" + element
            result.append(new_element)

        return "".join(result)




    def decode(self, s: str) -> List[str]:
        result = []

        i = 0
        while i < len(s):
            j = i

            while s[j] != "#":
                j += 1
            
            length = int(int(s[i:j]))
            j += 1
            start = j
            end = j + length

            result.append(s[start:end])
            
            i = end
        return result