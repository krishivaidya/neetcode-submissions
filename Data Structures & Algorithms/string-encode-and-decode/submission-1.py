class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_string = ""
        for i in range(len(strs)):
            count = len(strs[i])
            encoded_string += str(count) +"#" + strs[i]

        return encoded_string


    def decode(self, s: str) -> List[str]:
        decoded = []
        i = 0
        while i < len(s):
            digits = ""
            while s[i] != '#':
                digits += s[i]
                i += 1

            digits = int(digits)       
            i += 1
            decoded.append(s[i: i + digits])
            i += digits


        return decoded

            

            
