# main.py
import requests

BASE_URL = "https://ebtisam.pythonanywhere.com"

def main():
    # Example data to store
    data = {"A": [3,3],"B": [6,6]}

    data_str = str(data) # Convert dict to string

    # Store data
    r = requests.post(f"{BASE_URL}/store", data=data_str)
    print("Store response:", r.text)

    # Fetch data
    r = requests.get(f"{BASE_URL}/fetch")
    fetched_data_str = r.text
    print("Fetched raw data:", fetched_data_str)

    # Access coordinates
    a_x, a_y = data["A"]
    b_x, b_y = data["B"]
    print(f"A coordinates: x={a_x}, y={a_y}")
    print(f"B coordinates: x={b_x}, y={b_y}")
    return

if __name__ == "__main__":
    main()