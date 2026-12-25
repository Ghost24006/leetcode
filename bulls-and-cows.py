class Solution(object):
    def getHint(self, secret, guess):
        """
        :type secret: str
        :type guess: str
        :rtype: str
        """
        bull = cow = 0
        
        # 0 se 9 tak ke digits ka count rakhne ke liye 10 size ka array banaya
        counts = [0] * 10
        
        for i in range(len(secret)):
            s_val = int(secret[i])
            g_val = int(guess[i])
            
            # Agar dono digits exact same position par match ho gaye toh Bull hai
            if s_val == g_val:
                bull += 1
            else:
                # Agar counts[s_val] < 0 hai, matlab guess string ne is digit ko 
                # pehle hi maanga tha (request kiya tha). Toh ab matching mil gayi -> Cow badhao!
                if counts[s_val] < 0:
                    cow += 1
                #update krp count ko
                counts[s_val] += 1
            
                # Agar counts[g_val] > 0 hai, matlab secret string ne ye digit 
                # pehle hi de rakha hai (supply available hai). Toh Cow badhao!
                if counts[g_val] > 0:
                    cow += 1
                # Guess digit ne ek number consume kiya, toh inventory me -1 karo (borrow/request)
                counts[g_val] -= 1
                
        return "{}A{}B".format(bull, cow)
