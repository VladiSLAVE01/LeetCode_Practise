prices = [73,74,75,71,69,72,76,73]
n = len(prices)
answer = [0] * n
stack = []
for i in range(n):

	while stack and prices[stack[-1]] >= prices[i]:
		print(prices[stack[-1]])
		idx = stack.pop()
		answer[idx] = prices[idx] - prices[i]
	stack.append(i)

while stack:
    idx = stack.pop()
    answer[idx] = prices[idx]

print(answer)
