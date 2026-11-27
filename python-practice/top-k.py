import heapq 

def k_largest(num, k):
    heap = num[:k] # create a min heap with the first k elements
    heapq.heapify(heap) # convert the list into a heap

    for x in num[k:]: # iterate through the remaining elements
        if x > heap[0]: # if the current element is larger than the smallest element in the heap
            heapq.heappushpop(heap, x) # replace the smallest element with the current element
    return heap # return the k largest elements in the heap

# Example usage
numbers = [3, 1, 5, 12, 2, 11, 4]
k = 3

print(k_largest(numbers, k)) # Output: [5, 12, 11] (the order may vary)