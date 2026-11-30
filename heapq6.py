import heapq
numbers=[10,20,30,40]
heapq.heapify(numbers)
removed=heapq.heappushpop(numbers,5)
print(removed)
print(numbers)