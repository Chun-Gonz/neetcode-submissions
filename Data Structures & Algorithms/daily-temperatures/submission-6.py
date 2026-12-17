class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:

        result = [0]*len(temperatures)
        stack = []

        for i in range(0, len(temperatures)):

            if stack == []:
                stack.append(i)
                continue

            if temperatures[stack[-1]] >= temperatures[i]:
                stack.append(i)
                continue

            if temperatures[stack[-1]] < temperatures[i]:
                while True:
                    days_count = i-stack[-1]
                    result[stack[-1]] = days_count
                    stack.pop()
                    if stack==[] or temperatures[stack[-1]] >= temperatures[i]:
                        stack.append(i)
                        break
  
        return result

                

            


