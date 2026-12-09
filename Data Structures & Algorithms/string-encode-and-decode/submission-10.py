class Solution:

    def encode(self, strs: List[str]) -> str:
        encoded_str = ""
        for s in strs:
            encoded_str += str(len(s)) + "#" + s
        
        print(encoded_str)
        return encoded_str
        

    def decode(self, s: str) -> List[str]:
        decoded_arr = []

        pos = 0
        while pos < len(s):
            # set a var = to number of characters until the #
            next_length = ""
            while s[pos] != "#":
                next_length += s[pos]
                pos += 1
            next_length = int(next_length)

            # now , s[pos] = "#" 
            pos +=1
            end_word_pos = pos + int(next_length)
            current_word = ""
            
            while pos < end_word_pos:
                current_word += s[pos]
                pos += 1
            decoded_arr.append(current_word)

        return decoded_arr
            



