# main.py
import sea_db

# Print the Play Ground
def playground():
    print((("#"*50+"\n")+("#"+" "*48+"#"+"\n")*10+("#"*50)))

def con(x, y, c):
    print(f"\033[{y};{x}H{c}", end='', flush=True)

def main():
    run = True
    while run:
        data = sea_db.fetch_data()

        a_x, a_y = data["A"]
        b_x, b_y = data["B"]
    
        

        # Print the Players
        con(a_x, a_y, "A")
        con(b_x, b_y, "B")



if __name__ == "__main__":
    main()