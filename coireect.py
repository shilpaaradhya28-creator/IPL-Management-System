import tkinter as tk
import random
import json
import os

# ---------------- DATA ----------------
players = [
    "Virat Kohli", "Faf du Plessis", "Rajat Patidar",
    "Glenn Maxwell", "Cameron Green", "Dinesh Karthik"
]

shots = {
    "Defend": [0,1],
    "Drive": [1,2,4],
    "Pull": [2,4,6],
    "Loft": [0,4,6]
}

# ---------------- SOUND ----------------
def play_sound():
    try:
        import winsound
        winsound.Beep(800, 100)
    except:
        pass

# ---------------- SAVE SYSTEM ----------------
def save_score(score):
    data = {"last_score": score}
    with open("score.json", "w") as f:
        json.dump(data, f)

def load_score():
    if os.path.exists("score.json"):
        with open("score.json") as f:
            return json.load(f).get("last_score", "No data")
    return "No data"

# ---------------- UI ----------------
root = tk.Tk()
root.title("🏏 IPL ULTRA GAME")
root.geometry("900x700")
root.configure(bg="#0f172a")

title = tk.Label(root, text="🏏 IPL ULTRA DASHBOARD",
                 fg="cyan", bg="#0f172a",
                 font=("Arial", 22, "bold"))
title.pack(pady=10)

# Glow animation
def glow():
    colors = ["cyan", "#00ffcc", "#00ffaa"]
    def loop(i=0):
        title.config(fg=colors[i % len(colors)])
        root.after(300, loop, i+1)
    loop()
glow()

frame = tk.Frame(root, bg="#0f172a")
frame.pack(fill="both", expand=True)

def clear():
    for w in frame.winfo_children():
        w.destroy()

# ---------------- GAME ----------------
def start_game():
    clear()

    score = {"runs":0, "wk":0, "balls":0}
    striker = 0

    commentary = tk.Text(frame, height=18, bg="black", fg="lime")
    commentary.pack()

    score_lbl = tk.Label(frame, text="", fg="white", bg="#0f172a", font=("Arial",14))
    score_lbl.pack()

    player_lbl = tk.Label(frame, text="", fg="gold", bg="#0f172a", font=("Arial",16))
    player_lbl.pack(pady=5)

    def update():
        overs = f"{score['balls']//6}.{score['balls']%6}"
        score_lbl.config(text=f"{score['runs']}/{score['wk']} ({overs})")
        player_lbl.config(text=f"Striker: {players[striker]}")

    def ai_bowl(shot):
        base = shots[shot]
        wicket_chance = 0.1

        if shot == "Loft":
            wicket_chance = 0.3
        elif shot == "Defend":
            wicket_chance = 0.05

        if random.random() < wicket_chance:
            return "W"
        return random.choice(base)

    def play(shot):
        nonlocal striker

        if score["wk"] >= 10 or score["balls"] >= 120:
            commentary.insert("end", "\n🏁 Innings Over\n")
            save_score(score_lbl.cget("text"))
            return

        score["balls"] += 1
        play_sound()

        result = ai_bowl(shot)

        if result == "W":
            score["wk"] += 1
            commentary.insert("end", f"\n❌ OUT! {players[striker]} gone!")
            striker = (striker + 1) % len(players)
        else:
            score["runs"] += result
            commentary.insert("end", f"\n🏏 {players[striker]} plays {shot} → {result} runs")

            if result % 2 == 1:
                striker = (striker + 1) % len(players)

        update()
        commentary.see("end")

    btns = tk.Frame(frame, bg="#0f172a")
    btns.pack(pady=10)

    for s in shots:
        tk.Button(btns, text=s,
                  command=lambda x=s: play(x),
                  bg="#22c55e", fg="white").pack(side="left", padx=5)

    update()

# ---------------- TOURNAMENT ----------------
def tournament():
    clear()
    teams = ["RCB","MI","CSK","KKR"]

    box = tk.Text(frame, height=15)
    box.pack()

    def run():
        box.delete(1.0,"end")
        for i in range(5):
            t1, t2 = random.sample(teams,2)
            winner = random.choice([t1,t2])
            box.insert("end", f"{t1} vs {t2} → {winner}\n")

    tk.Button(frame, text="Start Tournament", command=run).pack()

# ---------------- DASHBOARD ----------------
def dashboard():
    clear()
    tk.Label(frame, text="📊 DASHBOARD", fg="white", bg="#0f172a",
             font=("Arial",18)).pack(pady=10)

    tk.Label(frame, text=f"Last Score: {load_score()}",
             fg="cyan", bg="#0f172a").pack()

# ---------------- PLAYERS ----------------
def show_players():
    clear()
    for p in players:
        tk.Label(frame, text=p,
                 fg="gold" if p=="Virat Kohli" else "cyan",
                 bg="#0f172a", font=("Arial",14)).pack()

# ---------------- MENU ----------------
menu = tk.Frame(root, bg="#0f172a")
menu.pack()

tk.Button(menu, text="Dashboard", command=dashboard).grid(row=0,column=0,padx=5)
tk.Button(menu, text="Players", command=show_players).grid(row=0,column=1,padx=5)
tk.Button(menu, text="🎮 Play", bg="#f59e0b", command=start_game).grid(row=0,column=2,padx=5)
tk.Button(menu, text="🏆 Tournament", bg="#a855f7", command=tournament).grid(row=0,column=3,padx=5)

dashboard()
root.mainloop()