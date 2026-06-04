temperatures = [73,74,75,71,69,72,76,73] # [1,1,4,2,1,1,0,0]
n = len(temperatures)
count = 0
answer = [0] * n
stack = []
for i in range(n):
	while stack and temperatures[stack[-1]] < temperatures[i]:
		idx = stack.pop()
		answer[idx] = i - idx
	stack.append(i)
print(answer)
