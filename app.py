import requests
import time
import os
from datetime import datetime
from flask import Flask

app = Flask(__name__)

# Configuration
BOT_TOKEN = "8587906029:AAHWnStve6z8XoKS_nFiFV68lHqF1LI-d00"
CHANNEL_ID = "@kas_usd"

def get_kaspa_price():
    """Gets the current Kaspa price"""
    try:
        url = "https://api.coingecko.com/api/v3/simple/price?ids=kaspa&vs_currencies=usd"
        response = requests.get(url, timeout=10)
        data = response.json()
        return data['kaspa']['usd']
    except Exception as e:
        print(f"Error fetching price: {e}")
        return None

def send_message(text):
    """Sends message to channel"""
    try:
        url = f"https://api.telegram.org/bot{BOT_TOKEN}/sendMessage"
        payload = {
            'chat_id': CHANNEL_ID,
            'text': text
        }
        response = requests.post(url, json=payload, timeout=10)
        return response.status_code == 200
    except Exception as e:
        print(f"Error sending message: {e}")
        return False

def price_loop():
    """Main price loop"""
    while True:
        try:
            price = get_kaspa_price()
            if price:
                message = f"{price}"
                if send_message(message):
                    print(f"{datetime.now()} - Price sent: ${price}")
                else:
                    print(f"{datetime.now()} - Error sending message")
            else:
                print(f"{datetime.now()} - Could not get price")
            
            time.sleep(300)  # 5 minutes
            
        except Exception as e:
            print(f"Error in main loop: {e}")
            time.sleep(60)

@app.route('/')
def home():
    return "Kaspa Price Bot is running!"

@app.route('/health')
def health():
    return "OK"

if __name__ == "__main__":
    # Start price loop in separate thread
    import threading
    thread = threading.Thread(target=price_loop)
    thread.daemon = True
    thread.start()
    
    # Start Flask server
    app.run(host='0.0.0.0', port=10000)