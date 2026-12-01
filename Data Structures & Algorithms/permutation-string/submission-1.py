class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        char_freq = {}
        for ch in s1:
            char_freq[ch] = char_freq.get(ch, 0) + 1
        
        left = 0
        window = len(s1)
        window_freq = {}
        for right in range(len(s2)):
            ch = s2[right]
            window_freq[ch] = window_freq.get(ch,0) + 1
            if (right - left + 1) > window:

                window_freq[s2[left]] -= 1
                if window_freq[s2[left]] == 0:
                    del window_freq[s2[left]]
                left += 1

            
            if char_freq == window_freq:
                return True
        
        return False
            





        