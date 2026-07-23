# sea_db.py
import requests

BASE_URL = "https://ebtisam.pythonanywhere.com"

# Store data
def store_data(data):
    data_str = str(data) # Convert dict to string
    r = requests.post(f"{BASE_URL}/store", data=data_str)
    return eval(r.text)

# Fetch data
def fetch_data():
    r = requests.get(f"{BASE_URL}/fetch")
    return eval(r.text)

def main():
    data = {"A": [3,3],"B": [6,6]}
    
    print(store_data(data))
    print(fetch_data())

    a_x, a_y = data["A"]
    b_x, b_y = data["B"]

if __name__ == "__main__":
    main()