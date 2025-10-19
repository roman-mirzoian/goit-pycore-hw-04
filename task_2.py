def get_cats_info(path: str) -> list:
    if not isinstance(path, str):
        raise TypeError("Path should be a string value.")
    
    cats_info = []

    try:
        with open(path, 'r', encoding='utf-8') as file:
            cats_data = file.readlines()

            for cat in cats_data:
                try:
                    id, name, age = cat.strip().split(",")
                except ValueError:
                    print(f"Invalid line format: {cat.strip()}")
                    continue
                cats_info.append({ "id": id, "name": name, "age": age })
    except FileNotFoundError:
        print("File not found.")
        return []

    return cats_info
