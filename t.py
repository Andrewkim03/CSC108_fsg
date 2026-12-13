def lengthOfLongestSubstring(s: str) -> int:
        # use hashmap 
        hashmap = {}
        temp_string = 0
        longest_string = 0
        start = 0
        for index, char in enumerate(s):
            if char not in hashmap:
                hashmap[char] = index
            else:
                start = max(hashmap.values())
                hashmap[char] = index
            print(start)
            print(hashmap)
            
            str_len = index - start + 1
            
            if longest_string < str_len:
                longest_string = str_len

        return longest_string

print(lengthOfLongestSubstring("1R1T7"))