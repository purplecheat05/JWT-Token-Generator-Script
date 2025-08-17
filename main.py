import os
import json
import requests
from colorama import init, Fore, Back, Style

# Initialize colorama for cross-platform colored output
init(autoreset=True)

def select_folder():
    folder = input(f"{Fore.CYAN}Enter the folder path containing .dat files: {Style.RESET_ALL}").strip()
    if not os.path.isdir(folder):
        print(f"{Fore.RED}❌ Invalid folder path.{Style.RESET_ALL}")
        return None
    return folder

def extract_accounts_from_dat(folder_path):
    output = []
    dat_files = [f for f in os.listdir(folder_path) if f.endswith(".dat")]

    for filename in dat_files:
        file_path = os.path.join(folder_path, filename)
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                content = f.read()
                data = json.loads(content)

                guest_info = data.get("guest_account_info", {})
                uid = guest_info.get("com.garena.msdk.guest_uid")
                password = guest_info.get("com.garena.msdk.guest_password")

                if uid and password:
                    output.append({
                        "uid": uid,
                        "password": password
                    })
        except Exception as e:
            print(f"{Fore.YELLOW}⚠️ Error reading {filename}: {e}{Style.RESET_ALL}")

    return output

def save_accounts_to_json(accounts, folder_path):
    base_name = "output"
    file_name = f"{base_name}.json"
    counter = 1

    while os.path.exists(os.path.join(folder_path, file_name)):
        file_name = f"{base_name}({counter}).json"
        counter += 1

    full_path = os.path.join(folder_path, file_name)
    with open(full_path, 'w', encoding='utf-8') as f:
        json.dump(accounts, f, indent=4)
    
    print(f"{Fore.GREEN}✅ Saved {len(accounts)} accounts to {file_name}{Style.RESET_ALL}")
    return full_path

def select_json_file():
    file_path = input(f"{Fore.CYAN}Enter path to the JSON file: {Style.RESET_ALL}").strip()
    if not os.path.isfile(file_path):
        print(f"{Fore.RED}❌ File not found.{Style.RESET_ALL}")
        return None
    return file_path

def generate_tokens(json_file_path):
    with open(json_file_path, 'r', encoding='utf-8') as f:
        accounts = json.load(f)

    tokens = []
    errors = []

    for idx, account in enumerate(accounts, 1):
        uid = account.get("uid")
        password = account.get("password")

        if not uid or not password:
            continue

        api_url = f"https://rafid-jwt-source.vercel.app/token?uid={uid}&password={password}"

        try:
            response = requests.get(api_url)
            if response.status_code == 200:
                data = response.json()
                token = data.get("token")

                if token:
                    tokens.append({"token": token})
                    print(f"{Fore.GREEN}[{idx}/{len(accounts)}] ✅ Token for UID: {uid}{Style.RESET_ALL}")
                else:
                    error = f"UID: {uid} | ERROR: Token missing"
                    errors.append(error)
                    print(f"{Fore.RED}[{idx}/{len(accounts)}] ❌ {error}{Style.RESET_ALL}")
            else:
                error = f"UID: {uid} | ERROR: HTTP {response.status_code}"
                errors.append(error)
                print(f"{Fore.RED}[{idx}/{len(accounts)}] ❌ {error}{Style.RESET_ALL}")
        except Exception as e:
            error = f"UID: {uid} | EXCEPTION: {e}"
            errors.append(error)
            print(f"{Fore.RED}[{idx}/{len(accounts)}] ❌ {error}{Style.RESET_ALL}")

    base_path = os.path.dirname(json_file_path)

    tokens_path = os.path.join(base_path, "jwt_tokens.json")
    with open(tokens_path, 'w', encoding='utf-8') as f:
        json.dump(tokens, f, indent=4)

    if errors:
        error_path = os.path.join(base_path, "error_list.txt")
        with open(error_path, 'w', encoding='utf-8') as f:
            f.write("\n".join(errors))

    print(f"\n{Fore.GREEN}✅ Done! {len(tokens)} tokens saved.{Style.RESET_ALL}")
    if errors:
        print(f"{Fore.YELLOW}⚠️ {len(errors)} errors logged.{Style.RESET_ALL}")

    print(f"{Fore.BLUE}--------------------------------{Style.RESET_ALL}")
    print(f"{Fore.CYAN}Press any key to exit...{Style.RESET_ALL}")
    input()

# -------- Main CLI --------
def main():
    print(f"{Fore.MAGENTA}    /$$$$$ /$$      /$$ /$$$$$$$${Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}   |__  $$| $$  /$ | $$|__  $$__/{Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}      | $$| $$/$$ $$ $$   | $$ {Style.RESET_ALL}")
    print(f"{Fore.MAGENTA} /$$  | $$| $$$$_  $$$$   | $$   {Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}| $$  | $$| $$$/ \  $$$   | $$  {Style.RESET_ALL}")
    print(f"{Fore.MAGENTA}|  $$$$$$/| $$/   \  $$   | $$   {Style.RESET_ALL}")
    print(f"{Fore.MAGENTA} \______/ |__/     \__/   |__/     {Style.RESET_ALL}")
    print("")
    print(f"{Fore.MAGENTA}              -@rafid_0009{Style.RESET_ALL}")

    print("")
    print(f"{Fore.MAGENTA}=== Garena Guest Token Extractor ==={Style.RESET_ALL}")
    print(f"{Fore.WHITE}1. Extract accounts from .dat files{Style.RESET_ALL}")
    print(f"{Fore.WHITE}2. Generate tokens from JSON file{Style.RESET_ALL}")
    print(f"{Fore.WHITE}0. Exit{Style.RESET_ALL}")

    choice = input(f"{Fore.CYAN}Choose an option: {Style.RESET_ALL}").strip()

    if choice == '1':
        folder = select_folder()
        if folder:
            accounts = extract_accounts_from_dat(folder)
            if accounts:
                save_accounts_to_json(accounts, folder)
            else:
                print(f"{Fore.YELLOW}⚠️ No valid accounts found.{Style.RESET_ALL}")

    elif choice == '2':
        json_file = select_json_file()
        if json_file:
            generate_tokens(json_file)

    elif choice == '0':
        print(f"{Fore.GREEN}Goodbye!{Style.RESET_ALL}")
        exit()
    else:
        print(f"{Fore.RED}Invalid option.{Style.RESET_ALL}")

if __name__ == "__main__":
    main()
