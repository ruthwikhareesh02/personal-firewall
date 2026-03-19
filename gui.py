import tkinter as tk
from threading import Thread
import firewall

def log_message(msg):
    log_box.insert(tk.END, msg + "\n")
    log_box.see(tk.END)

def start():
    Thread(target=firewall.start_firewall, args=(log_message,), daemon=True).start()

def add_ip():
    ip = entry.get()
    firewall.BLOCKED_IPS.append(ip)
    log_message(f"[ADDED] Blocking IP: {ip}")
    entry.delete(0, tk.END)

root = tk.Tk()
root.title("Personal Firewall")

entry = tk.Entry(root)
entry.pack()

add_btn = tk.Button(root, text="Block IP", command=add_ip)
add_btn.pack()

start_btn = tk.Button(root, text="Start Firewall", command=start)
start_btn.pack()

log_box = tk.Text(root, height=20, width=60)
log_box.pack()

root.mainloop()