from typing import List
import heapq 

# Використовуємо min-heap (priority queue) для ефективного злиття

def merge_k_lists(lists: List[List[int]]) -> List[int]:
    # Об'єднує k відсортованих списків у один відсортований список.
    
    # Args:
    #     lists: Список відсортованих списків
        
    # Returns:
    #     Один відсортований список
        
    # Time Complexity: O(N log k), де N - загальна кількість елементів
    # Space Complexity: O(k)
    if not lists or not any(lists):
        return []
    
    # Створюємо купу з перших елементів кожного списку + індекс списку
    heap = []
    for i, lst in enumerate(lists):
        if lst:  # Пропускаємо порожні списки
            heapq.heappush(heap, (lst[0], i, 0))  # (значення, індекс_списку, індекс_елемента)
    
    result = []
    
    while heap:
        # Беремо найменший елемент
        val, list_idx, elem_idx = heapq.heappop(heap)
        result.append(val)
        
        # Якщо в цьому списку є наступний елемент, додаємо його в купу
        if elem_idx + 1 < len(lists[list_idx]):
            next_val = lists[list_idx][elem_idx + 1]
            heapq.heappush(heap, (next_val, list_idx, elem_idx + 1))
    
    return result


if __name__ == "__main__":
    # Приклад з завдання
    lists = [[1, 4, 5], [1, 3, 4], [2, 6]]
    merged_list = merge_k_lists(lists)
    print("Відсортований список:", merged_list)
    # Виведення відсортованого списку: [1, 1, 2, 3, 4, 4, 5, 6]
    
