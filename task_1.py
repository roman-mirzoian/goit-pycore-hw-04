def total_salary(path: str) -> tuple:
    if not isinstance(path, str):
        raise TypeError("Path should be a string value.")
    
    total = 0
    developer_length = 0

    try:
        with open(path, 'r', encoding='utf-8') as file:
            salary_data = file.readlines()
            developer_length = len(salary_data)
            if developer_length == 0:
                print("File is probably empty.")
                return (0, 0)

            for salary_item in salary_data:
                salary = int(salary_item.strip().split(",")[-1])
                total += salary

        average = round(total / developer_length)
    except FileNotFoundError:
        print("File not found.")
        return (0, 0)
    except ValueError:
        print("Invalid salary format.")
        return (0, 0)
        
    return (total, average)
