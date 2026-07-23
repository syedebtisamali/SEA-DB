# bb3.curses.py
import curses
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

def main(stdscr):
    curses.curs_set(0)   # Hide cursor
    stdscr.nodelay(True) # don't wait for input
    stdscr.clear()

    # Create a box window **once**
    box_h, box_w = 10, 40
    box_y, box_x = 1, 1
    win = curses.newwin(box_h, box_w, box_y, box_x)
    win.keypad(True)  # enable arrow keys

    PLAYER = 'A'  # or 'B'

    key = ""
    while key != "q":
        win.clear()
        win.box()  # draw the box border
        win.addstr(0, 2, " Player Box ")  # title on top

        data = fetch_data()
        curses.napms(30)
        a_x, a_y = data['A']
        b_x, b_y = data['B']

        # Draw the player inside the box
        win.addstr(a_y, a_x, "A")
        win.addstr(b_y, b_x, "B")

        win.refresh()

        # Get input without stopping the loop
        try:
            key = win.getkey()
        except:
            key = ""

        # Move player **inside the box boundaries**
        if key == "KEY_UP" and a_y > 1:
            a_y -= 1
        elif key == "KEY_DOWN" and a_y < box_h - 2:
            a_y += 1
        elif key == "KEY_LEFT" and a_x > 1:
            a_x -= 1
        elif key == "KEY_RIGHT" and a_x < box_w - 2:
            a_x += 1
        
        data = {'A': (a_x, a_y)} if PLAYER == 'A' else {'B': (b_x, b_y)}
        store_data(data)
        curses.napms(30)
        
curses.wrapper(main)
