from typing import List #Используем данный импорт, что бы понял, что метод возвращает и принимать список целых чисел

class Solution:
	def twoSum(self, nums: List[int], target: int) -> List[int]:
		seem = {} # Создаем пустой словарь, сложность с ним будет О(1). Список бы дал О(n)
		for i, num in enumerate(nums):
			com = target - num
			if com in seem:
				return [seem.get(com), i] # Возвращаем индексы
			seem[num] = i # Сохраняем текущий индекс в словарь

if __name__ == '__main__':
	s = Solution()
	nums = list(map(int, input().split()))
	target = int(input())

	result = s.twoSum(nums, target)
	
	print(result)
