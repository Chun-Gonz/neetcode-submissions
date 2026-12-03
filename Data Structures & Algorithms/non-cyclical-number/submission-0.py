class Solution:
    def isHappy(self, n: int) -> bool:

        seen = []
        
        while n!=1:

            n_str = str(n)
            sum_of_squared_digits = 0

            for str_digit in n_str:

                int_digit = int(str_digit)
                int_digit = int_digit*int_digit
                sum_of_squared_digits+=int_digit

            if sum_of_squared_digits in seen:
                return False
            else:
                seen.append(sum_of_squared_digits)
                n = sum_of_squared_digits
            
        return True




                    