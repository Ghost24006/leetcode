class Solution:
    def strongPasswordCheckerII(self, password: str) -> bool:
        if len(password) < 8 :
            return False
        
        check = set("!@#$%^&*()-+")
        has_lower = has_upper = has_dig = has_spec = False

        for i , j in enumerate(password) :
            if i > 0 and j == password[i - 1] :
                return False
            if j.islower() :
                has_lower = True
            elif j.isupper() :
                has_upper = True
            elif j.isdigit() :
                has_dig = True
            elif j in check :
                has_spec = True
            
        return has_lower and has_upper and has_dig and has_spec