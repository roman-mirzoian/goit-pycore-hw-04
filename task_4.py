from colorama import Fore

def log_base(message):
    print(f"{Fore.BLUE}{message}{Fore.RESET}")

def log_answer(message):
    print(f"{Fore.GREEN}{message}{Fore.RESET}")

def log_error(message):
    print(f"{Fore.RED} [ERROR] {message} {Fore.RESET}")

contacts = {}

def parse_input(user_input: str):
    cmd, *args = user_input.split()
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args):
    if len(args) < 2:
        return "Enter correct name and phone."
    
    name, phone = args
    contacts[name] = phone
    return "Contact added."

def change_contact(args):
    if len(args) < 2:
        return "Enter correct name and phone."

    name, phone = args

    if name not in contacts:
        return f"Contact '{name}' is not defined."

    contacts[name] = phone    
    return "Contact updated."

def show_phone(args):
    if len(args) < 1:
        return "Enter correct name."
    
    name = args[0]

    if name not in contacts:
        return f"Contact '{name}' is not defined."

    return contacts[name]

def show_all():
    if not contacts:
        return "No contacts saved."
    
    result = "Contact list:\n"
    for name, phone in contacts.items():
        result += f"{name}: {phone}\n"
    return result.strip()

def main():
    log_base("Welcome to the assistant bot!")

    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            log_answer("Good bye!")
            break
        elif command == "hello":
            log_answer("How can I help you?")
        elif command == "add":
            log_answer(add_contact(args))
        elif command == "change":
            log_answer(change_contact(args))
        elif command == "phone":
            log_answer(show_phone(args))
        elif command == "all":
            log_answer(show_all())
        else:
            log_error("Invalid command.")

if __name__ == "__main__":
    main()