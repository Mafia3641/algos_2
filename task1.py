def max_possible_length(wires, K):
    """
    Находит максимальную целочисленную длину M, при которой можно 
    получить не менее K кусков длины M из заданных проводов.
    Мы берем левую границу 1 и правую max(wires) и двигаем их
    навстречу друг другу, уменьшая и увеличивая соответственно.
    mid = (1 + 15) // 2 = 8 - первая итерация -> right = mid-1
    
    params:
    wires: список целых чисел - длины исходных проводов
    K: целое число - необходимое количество кусков
    
    returns:
    целое число M - максимальная длина, удовлетворяющая условию
    """
    left, right = 1, max(wires)
    result = 0
    
    while left <= right:
        mid = (left + right) // 2
        total_pieces = sum(wire // mid for wire in wires)
        
        if total_pieces >= K:
            result = mid
            left = mid + 1
        else:
            right = mid - 1
    
    return result


if __name__ == "__main__":
    data = input().split()
    if not data:
        exit()
    
    N, K = map(int, data[:2])
    wires = []
    
    for _ in range(N):
        wires.append(int(input()))
    
    print()
    print(max_possible_length(wires, K))