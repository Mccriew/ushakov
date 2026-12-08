print("Hello, ushakov!")
print("Я работаю в ветке dev")

import requests

LINKS_FILE = "link.txt"
REPORT_FILE = "report.txt"

def check_sites():
    print("Читаем список сайтов из link.txt...\n")
    
    with open(LINKS_FILE, "r", encoding="utf-8") as f:
        links = f.readlines()

    with open(REPORT_FILE, "w", encoding="utf-8") as report:
        for url in links:
            url = url.strip()
            if not url: continue
            
            try:
                response = requests.get(url, timeout=5)
                
                if response.status_code < 400:
                    status = "Ok"
                else:
                    status = "Error"
            except Exception:
                status = "Error"
            
            result_line = f"{url} -> {status}"
            report.write(result_line + "\n")
            print(f"Проверен: {result_line}")

    print(f"\nГотово! Все результаты записаны в {REPORT_FILE}")

if __name__ == "__main__":
    check_sites()
