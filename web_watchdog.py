import requests
import json
import os

# Directly define URLs here, removing reliance on environment variable for cron job simplicity
WATCH_URLS = ["https://jeffrey.idv.tw:9443"]

def check_website(url):
    try:
        response = requests.get(url, timeout=10) # 10 second timeout
        if response.status_code >= 200 and response.status_code < 300:
            return {"status": "ok", "url": url, "http_status": response.status_code}
        else:
            return {"status": "down", "url": url, "reason": f"HTTP Status {response.status_code}", "http_status": response.status_code}
    except requests.exceptions.Timeout:
        return {"status": "down", "url": url, "reason": "Timeout"}
    except requests.exceptions.ConnectionError:
        return {"status": "down", "url": url, "reason": "Connection Error"}
    except requests.exceptions.RequestException as e:
        return {"status": "down", "url": url, "reason": f"Request Error: {e}"}

def main():
    down_sites = []
    for url in WATCH_URLS:
        result = check_website(url)
        if result["status"] == "down":
            down_sites.append(result)
        else:
            pass

    if down_sites:
        alert_message = "🔴 *Web Watchdog Alert!* 網站監控器告警！\n\n發現以下網站異常：\n"
        for site in down_sites:
            alert_message += f"— {site['url']}\n  原因: {site['reason']}\n"
        print(alert_message)
    else:
        print("🌐 所有監控網站正常運行。")

if __name__ == "__main__":
    main()
