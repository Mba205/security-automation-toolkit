import requests
import json
import os

def get_ip_info(ip):
    url = f"http://ip-api.com/json/{ip}"
    response = requests.get(url)

    if response.status_code == 200:
        return response.json()
    else:
        return {"error": "Failed to fetch data"}

def create_clean_report(data, ip):
    if "error" in data:
        return {
            "ip": ip,
            "status": "error",
            "message": data["error"]
        }      

    return {
        "ip": ip,
        "status": data.get("status"),
        "country": data.get("country"),
        "region": data.get("regionName"),
        "city": data.get("city"),
        "isp": data.get("isp"),
        "organiztion": data.get("org"),
        "as_number": data.get("as"),
        "timezone": data.get("timezone"),
    }          

def save_report(data, ip):
    os.makedirs("outputs", exist_ok=True)
    filename = f"outputs/{ip}_report.json"
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)
    print(f"Report saved as {filename}")

if __name__ == "__main__":
    ip = input ("Enter an IP address: ")
    raw_result = get_ip_info(ip)
    clean_result = create_clean_report(raw_result, ip)

    print("\nClean IP Report:")
    print(json.dumps(clean_result, indent=4))

    save_report(clean_result, ip)          