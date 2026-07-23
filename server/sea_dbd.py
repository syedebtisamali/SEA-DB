# sea_db.py

DB_FILE = "dictonary.py"

def fetch_data():
    try:
        with open(DB_FILE, "r") as f:
            data = f.read()
        return data
    except Exception as e:
        return f"Error: {e}"

def store_data(data_to_store):
    data = eval(fetch_data())
    data.update(data_to_store)
    try:
        with open(DB_FILE, "w") as f:
            f.write(str(data))
        return data
    except Exception as e:
        return f"Error: {e}"

def main():
    data = {"A": [4,3]}
    
    print(store_data(data))
    print(fetch_data())

if __name__ == "__main__":
    main()
