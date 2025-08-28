from argparse import ArgumentParser
import requests
import os
from colorama import Fore, Style, init
import json
import pandas
import time

init(autoreset=True) # To reset color after each print


SECURITY_HEADERS = {
    "Content-Security-Policy": "Prevents XSS, clickjacking, and other code injection attacks",
    "Strict-Transport-Security": "Forces HTTPS connections",
    "X-Content-Type-Options": "Prevents MIME-type sniffing",
    "X-Frame-Options": "Prevents clickjacking via framing",
    "X-XSS-Protection": "Enables browser XSS filter (deprecated in modern browsers)",
    "Referrer-Policy": "Controls how much referrer information is sent",
    "Permissions-Policy": "Controls which browser features can be used",
    "Expect-CT": "Enables Certificate Transparency enforcement",
    "Cross-Origin-Resource-Policy": "Restricts cross-origin resource sharing",
}

#  --FILES/-F  FUNCTIONS
def save_to_csv_and_excel_file(data):
    if not os.path.exists("./src/"):
        os.mkdir("./src/")
    
    df = pandas.DataFrame(data)
    df.to_csv("./src/output_file.csv", index=False)
    df.to_excel("./src/output_file.xlsx", index=False)

def save_to_json_file(data):
    if not os.path.exists("./src/"):
        os.mkdir("./src/")

    with open("./src/output_file.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

#  ONE URL FUNCTIONS
def save_to_csv_and_excel(data):
    if not os.path.exists("./src/"):
        os.mkdir("./src/")
    
    df = pandas.DataFrame(data)
    df.to_csv("./src/output.csv", index=False)
    df.to_excel("./src/output.xlsx", index=False)

def save_to_json(data):
    if not os.path.exists("./src/"):
        os.mkdir("./src/")

    with open("./src/output.json", "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)

def intro():
    print("\n")
    print("\n")
    print(Fore.CYAN + "="*60)
    print(Fore.CYAN + "        " + Style.BRIGHT + "~ H E A D E R S   A U D I T     T O O L ~")
    print(Fore.CYAN + "-"*60)
    print(Fore.GREEN + "         Basic Website Security Headers Scanner")

    print(Fore.CYAN + "-"*60)
    print(Fore.LIGHTWHITE_EX + "   Scan HTTP headers of websites or multiple URLs from file")
    print(Fore.LIGHTWHITE_EX + "   Developed as a mini CLI tool for bug hunting practice")
    print(Fore.CYAN + "="*60)
    print("\n")


def file_checker(file) -> bool:
    if os.path.exists(file):
        return True
    else:
        print(Fore.LIGHTRED_EX + "> File was not found! Check the path")
        return False

def website_checker(url) -> bool:
    if not url.startswith("http://") and not url.startswith("https://"):
        url = "http://" + url

    try:
        res = requests.get(url, timeout=5)
        return True

    except Exception as e:
        return False

def cli():
    parser = ArgumentParser()
    
    # Creates a group of arguments, from which only one can be chosen
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument(
        "url",
        nargs="?",
        type=str,
        help="URL of a single website to scan."
    )
    group.add_argument(
        "-f", "--file",
        type=str,
        help="Path to a text file containing multiple URLs, one per line."
    )

    return parser.parse_args()



def main():
    intro()
    args = cli()

    if args.url:
        print(f'{Fore.LIGHTYELLOW_EX}> Cheking if "{args.url}" exists...')
        checker_response = website_checker((args.url).strip())

        if checker_response:
            print(f"{Fore.LIGHTGREEN_EX}> {args.url} is reachable! Proceeding to scan headers...")

            url = "http://" + args.url
            response = requests.get(url)
            headers = response.headers

            req_headers = []

            # My note: Вот это интересно уже!
            for k,v in SECURITY_HEADERS.items():
                if k in headers:
                    print(f"{Fore.CYAN}{k} is present!")
                    req_headers.append(
                        {
                            "source": url,
                            k: headers[k],
                            "tyn_hint": v
                        }
                    )

                else:
                    print(f"{Fore.RED}{k} is absent!")
            # to JSON
            save_to_json(req_headers)
            save_to_csv_and_excel(req_headers)

            print(f"{Fore.YELLOW}{url} is done!")
            time.sleep(2)

        else:
            print(f"{Fore.LIGHTRED_EX}> {args.url} is unreachable! Check the URL")
    elif args.file:
        print(f'{Fore.LIGHTYELLOW_EX}> Cheking if "{args.file}" exists...')
        file_checker_response = file_checker((args.file).strip())

        if file_checker_response:
            print(f"{Fore.LIGHTGREEN_EX}> {args.file} was found! Proceeding to scan security headers...")

            with open(f"{args.file}", "r" ,encoding="utf-8") as file:
                reader:list = file.readlines()
                
                for i in reader:
                    new_url = "http://" + i.strip()

                    response = requests.get(new_url)
                    file_headers = response.headers

                    req_file_headers = []

                    # My note: Вот это интересно уже!
                    for key,value in SECURITY_HEADERS.items():
                        if key in file_headers:
                            print(f"{Fore.CYAN}{key} is present!")
                            req_file_headers.append(
                                {
                                    "file_source": new_url,
                                    key: file_headers[key],
                                    "tyn_hint": value
                                }
                            )
                        else:
                            print(f"{Fore.RED}{key} is absent!")
                    # to JSON
                    save_to_json_file(req_file_headers)
                    save_to_csv_and_excel_file(req_file_headers)
                    
                    print("\n")
                    print(f"{Fore.YELLOW}{new_url} is done!")
                    print("Next URL now...")
                    print("\n")
                    time.sleep(2)

        else:
            print(f"{Fore.LIGHTRED_EX}> {args.file} was not found! Check the RELATIVE PATH")
    else:
        print(Fore.LIGHTRED_EX + "> Please provide either a URL or a file with -f.")



if __name__ == "__main__":
    main()
