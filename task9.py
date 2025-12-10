def process_commands():
    """
    Обрабатывает команды телефонной книги и выводит результаты.
    
    params:
    Ввод из стандартного потока
    
    returns:
    Вывод в стандартный поток результатов обработки команд
    """
    n = int(input())
    phone_book = {}
    results = []
    
    for _ in range(n):
        parts = input().split()
        
        if len(parts) < 2:
            results.append("ERROR")
            continue
            
        command = parts[0]
        user = parts[1]
        
        if command == "ADD":
            if len(parts) != 3:
                results.append("ERROR")
                continue
            number = parts[2]
            if user in phone_book:
                results.append("ERROR")
            else:
                phone_book[user] = number
                
        elif command == "DELETE":
            if user not in phone_book:
                results.append("ERROR")
            else:
                del phone_book[user]
                
        elif command == "EDITPHONE":
            if len(parts) != 3:
                results.append("ERROR")
                continue
            number = parts[2]
            if user not in phone_book:
                results.append("ERROR")
            else:
                phone_book[user] = number
                
        elif command == "PRINT":
            if user not in phone_book:
                results.append("ERROR")
            else:
                results.append(f"{user} {phone_book[user]}")
                
        else:
            results.append("ERROR")
    
    for result in results:
        print(result)


if __name__ == "__main__":
    process_commands()