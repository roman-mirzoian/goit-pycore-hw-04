import sys
from pathlib import Path
from colorama import Fore

def log_folder(message):
    print(f"{Fore.BLUE}{message}/{Fore.RESET}")

def log_file(message):
    print(f"{Fore.GREEN}{message}{Fore.RESET}")

def log_error(message):
    print(f"{Fore.RED} [ERROR] {message} {Fore.RESET}")

if len(sys.argv) < 2:
    log_error("Folder path is not provided.")
    sys.exit(1)

path = sys.argv[1]
log_folder(path)

def show_dir_structure(path: Path, spaces = 1) -> None:
    dir_path = Path(path)
    
    if not dir_path.exists():
        log_error("Path is not exist.")
        return
    elif not dir_path.is_dir():
        log_error("Path is not a folder.")
        return
    
    for path_data in dir_path.iterdir():
        prefix = "    " * spaces
        if path_data.is_dir():
            log_folder(f"{prefix}{path_data.name}")
            show_dir_structure(path_data, spaces + 1)
        else:
            log_file(f"{prefix}{path_data.name}")
    
show_dir_structure(path)