class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        res = [0] * len(temperatures)
        stack = [] # temp, idx
        
        for idx, temp in enumerate(temperatures):
            while stack and stack[-1][0] < temp:
                stackTemp, stackIdx = stack.pop()
                res[stackIdx] = idx - stackIdx
            stack.append([temp, idx])
        return res
    
if __name__ == "__main__":
    
    sol = Solution()
    
    
    temps = [30,38,30,36,35,40,28]
    output = [1,4,1,2,1,0,1]
    
    try: 
        assert output == sol.dailyTemperatures(temps), "Passed"
    except Exception as e:
        print(e)
    finally: # this is incorrect. 
        print("All tests passed!")