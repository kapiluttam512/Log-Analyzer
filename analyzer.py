import re

# Keywords to search
KEYWORDS = ["ERROR", "WARNING", "CRITICAL"]

def analyze_logs(file_path):
    results = {
        "ERROR": [],
        "WARNING": [],
        "CRITICAL": []
    }

    try:
        with open(file_path, "r") as file:
            lines = file.readlines()

        for line in lines:
            for keyword in KEYWORDS:
                if re.search(keyword, line):
                    results[keyword].append(line.strip())

        return results

    except FileNotFoundError:
        print("❌ Log file not found.")
        return None


def display_results(results):
    print("\n📊 Log Analysis Summary\n")
    
    for key in results:
        print(f"{key} Count: {len(results[key])}")
        for entry in results[key]:
            print(f"   - {entry}")
        print()


if __name__ == "__main__":
    file_path = "sample.log"
    results = analyze_logs(file_path)

    if results:
        display_results(results)