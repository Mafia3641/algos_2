def find_composite_strings(strings):
    """
    Находит строки, которые можно представить как конкатенацию двух 
    строк из заданного множества.
    Для каждой строки проверяем, поддается ли она разбиению.
    Для каждой строки длины больше 1 ставим указатель, что разбивает
    строку на 2 подстроки. Проверяем, есть ли хоть одна из подстрок в
    массиве, после чего двигаем указатель вправо (если можем).
    После сортируем результат в алфавитном неубывающем порядке.
    
    params:
    strings: список уникальных строк.
    
    returns:
    список строк, которые можно составить из двух строк множества, 
    отсортированный лексикографически.
    """
    string_set = set(strings)
    result = []
    
    for s in strings:
        for i in range(1, len(s)):
            left = s[:i]
            right = s[i:]
            if left in string_set and right in string_set:
                result.append(s)
                break
    
    return sorted(result)


if __name__ == "__main__":
    n = int(input())
    strings = [input().strip() for _ in range(n)]
    
    composite_strings = find_composite_strings(strings)
    print("--------------------------")
    for s in composite_strings:
        print(s)