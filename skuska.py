import tkinter as tk
import time

def end():
    root.withdraw()
    time.sleep(2)
    tk.Wm.deiconify(root)



root = tk.Tk()

frame = tk.Frame(root)
frame.pack()

cas = time.time()

    
button1 = tk.Button(root,text="end this", command=end).pack()



root.mainloop() 