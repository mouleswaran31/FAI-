import tkinter as tk
from tkinter import ttk, messagebox
import random

class VacuumGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("🤖 Smart Vacuum Cleaner Agent Simulation (AI Project)")
        self.root.geometry("820x680")
        self.root.minsize(700, 600)
        self.root.configure(bg="#f4f6f9")

        # Simulation Parameters
        self.grid_size = 4
        self.max_battery = 50
        self.battery = self.max_battery
        self.agent_x = 0
        self.agent_y = 0
        self.score = 0
        self.steps = 0
        self.cleaned_count = 0
        self.is_running = False
        self.strategy = tk.StringVar(value="systematic")
        self.speed_ms = 400

        # Grid state: 1 = Dirty, 0 = Clean
        self.grid = [[0 for _ in range(self.grid_size)] for _ in range(self.grid_size)]

        self._setup_ui()
        self.reset_environment()

    def _setup_ui(self):
        # Header
        header_frame = tk.Frame(self.root, bg="#1e293b", padx=16, pady=12)
        header_frame.pack(fill=tk.X)
        title_lbl = tk.Label(header_frame, text="Smart Vacuum Cleaner - Simple Reflex Agent Simulation", 
                             font=("Segoe UI", 15, "bold"), fg="#ffffff", bg="#1e293b")
        title_lbl.pack(anchor="w")
        subtitle_lbl = tk.Label(header_frame, text="Introductory AI Project • Condition-Action Rules: [Dirty -> SUCK] | [Clean -> MOVE]", 
                                font=("Segoe UI", 9), fg="#94a3b8", bg="#1e293b")
        subtitle_lbl.pack(anchor="w")

        # Main layout: Left = Canvas, Right = Control Panel & Stats
        main_container = tk.Frame(self.root, bg="#f4f6f9", padx=12, pady=12)
        main_container.pack(fill=tk.BOTH, expand=True)

        # Left Column - Simulation Canvas
        canvas_frame = tk.LabelFrame(main_container, text=" Room Grid (Click tile to add/remove dirt) ", 
                                     font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#334155", padx=10, pady=10)
        canvas_frame.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(0, 10))

        self.canvas = tk.Canvas(canvas_frame, bg="#ffffff", highlightthickness=0)
        self.canvas.pack(fill=tk.BOTH, expand=True)
        self.canvas.bind("<Button-1>", self._on_canvas_click)
        self.canvas.bind("<Configure>", lambda e: self.draw_grid())

        # Right Column - Dashboard
        right_panel = tk.Frame(main_container, bg="#f4f6f9", width=280)
        right_panel.pack(side=tk.RIGHT, fill=tk.Y)

        # Stats Card
        stats_frame = tk.LabelFrame(right_panel, text=" Performance Metrics ", 
                                    font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#334155", padx=12, pady=10)
        stats_frame.pack(fill=tk.X, pady=(0, 10))

        self.lbl_status = tk.Label(stats_frame, text="Status: Ready", font=("Segoe UI", 10, "bold"), fg="#2563eb", bg="#ffffff")
        self.lbl_status.pack(anchor="w", pady=2)

        self.lbl_score = tk.Label(stats_frame, text="Score: 0", font=("Segoe UI", 10), bg="#ffffff")
        self.lbl_score.pack(anchor="w", pady=2)

        self.lbl_steps = tk.Label(stats_frame, text="Steps: 0", font=("Segoe UI", 10), bg="#ffffff")
        self.lbl_steps.pack(anchor="w", pady=2)

        self.lbl_cleaned = tk.Label(stats_frame, text="Cleaned: 0", font=("Segoe UI", 10), bg="#ffffff")
        self.lbl_cleaned.pack(anchor="w", pady=2)

        self.lbl_dirty_remaining = tk.Label(stats_frame, text="Dirty Left: 0", font=("Segoe UI", 10), bg="#ffffff")
        self.lbl_dirty_remaining.pack(anchor="w", pady=2)

        tk.Label(stats_frame, text="Battery Level:", font=("Segoe UI", 9, "bold"), bg="#ffffff").pack(anchor="w", pady=(6, 2))
        self.battery_bar = ttk.Progressbar(stats_frame, orient="horizontal", length=220, mode="determinate")
        self.battery_bar.pack(fill=tk.X, pady=(0, 4))
        self.lbl_battery = tk.Label(stats_frame, text=f"{self.max_battery}/{self.max_battery} (100%)", font=("Segoe UI", 8), bg="#ffffff", fg="#64748b")
        self.lbl_battery.pack(anchor="w")

        # Agent Configuration
        config_frame = tk.LabelFrame(right_panel, text=" Agent Strategy ", 
                                     font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#334155", padx=12, pady=10)
        config_frame.pack(fill=tk.X, pady=(0, 10))

        rb1 = tk.Radiobutton(config_frame, text="Systematic (Sweeping Scan)", variable=self.strategy, 
                             value="systematic", bg="#ffffff", font=("Segoe UI", 9))
        rb1.pack(anchor="w", pady=2)
        rb2 = tk.Radiobutton(config_frame, text="Random Walk (Stochastic)", variable=self.strategy, 
                             value="random", bg="#ffffff", font=("Segoe UI", 9))
        rb2.pack(anchor="w", pady=2)

        # Simulation Speed
        tk.Label(config_frame, text="Simulation Delay (ms):", font=("Segoe UI", 9, "bold"), bg="#ffffff").pack(anchor="w", pady=(8, 2))
        self.speed_slider = tk.Scale(config_frame, from_=50, to=1000, resolution=50, orient=tk.HORIZONTAL, bg="#ffffff", highlightthickness=0)
        self.speed_slider.set(350)
        self.speed_slider.pack(fill=tk.X)

        # Controls Card
        ctrl_frame = tk.LabelFrame(right_panel, text=" Controls ", 
                                   font=("Segoe UI", 10, "bold"), bg="#ffffff", fg="#334155", padx=12, pady=10)
        ctrl_frame.pack(fill=tk.X)

        btn_style = {"font": ("Segoe UI", 9, "bold"), "pady": 4}
        
        self.btn_start = tk.Button(ctrl_frame, text="▶ Start Simulation", bg="#22c55e", fg="white", activebackground="#16a34a", 
                                   command=self.toggle_start, **btn_style)
        self.btn_start.pack(fill=tk.X, pady=3)

        self.btn_step = tk.Button(ctrl_frame, text="⏭ Step Once", bg="#3b82f6", fg="white", activebackground="#2563eb", 
                                  command=self.step_agent, **btn_style)
        self.btn_step.pack(fill=tk.X, pady=3)

        self.btn_random_dirt = tk.Button(ctrl_frame, text="🎲 Randomize Dirt", bg="#f59e0b", fg="white", activebackground="#d97706", 
                                         command=self.randomize_dirt, **btn_style)
        self.btn_random_dirt.pack(fill=tk.X, pady=3)

        self.btn_reset = tk.Button(ctrl_frame, text="🔄 Reset All", bg="#ef4444", fg="white", activebackground="#dc2626", 
                                   command=self.reset_environment, **btn_style)
        self.btn_reset.pack(fill=tk.X, pady=3)

    def reset_environment(self):
        self.is_running = False
        self.btn_start.config(text="▶ Start Simulation", bg="#22c55e")
        self.agent_x = 0
        self.agent_y = 0
        self.battery = self.max_battery
        self.score = 0
        self.steps = 0
        self.cleaned_count = 0
        self.randomize_dirt()
        self.update_metrics(status="Environment Ready")

    def randomize_dirt(self):
        for r in range(self.grid_size):
            for c in range(self.grid_size):
                self.grid[r][c] = 1 if random.random() < 0.55 else 0
        self.draw_grid()
        self.update_metrics()

    def _on_canvas_click(self, event):
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        cell_w = w / self.grid_size
        cell_h = h / self.grid_size
        c = int(event.x // cell_w)
        r = int(event.y // cell_h)
        if 0 <= r < self.grid_size and 0 <= c < self.grid_size:
            # Toggle dirt status
            self.grid[r][c] = 0 if self.grid[r][c] == 1 else 1
            self.draw_grid()
            self.update_metrics()

    def draw_grid(self):
        self.canvas.delete("all")
        w = self.canvas.winfo_width()
        h = self.canvas.winfo_height()
        if w < 10 or h < 10:
            return

        cell_w = w / self.grid_size
        cell_h = h / self.grid_size

        for r in range(self.grid_size):
            for c in range(self.grid_size):
                x1 = c * cell_w
                y1 = r * cell_h
                x2 = x1 + cell_w
                y2 = y1 + cell_h

                # Cell color: Dirt vs Clean
                if self.grid[r][c] == 1:
                    bg_color = "#fef3c7"  # Warm dirty tile
                    border_color = "#f59e0b"
                    label_text = "DIRT"
                    text_color = "#b45309"
                else:
                    bg_color = "#f8fafc"  # Clean tile
                    border_color = "#cbd5e1"
                    label_text = "CLEAN"
                    text_color = "#94a3b8"

                self.canvas.create_rectangle(x1 + 3, y1 + 3, x2 - 3, y2 - 3, fill=bg_color, outline=border_color, width=2)
                self.canvas.create_text((x1 + x2) / 2, y1 + 22, text=label_text, font=("Segoe UI", 9, "bold"), fill=text_color)
                self.canvas.create_text(x1 + 16, y1 + 16, text=f"({r},{c})", font=("Segoe UI", 7), fill="#94a3b8")

                # If agent is here
                if (r, c) == (self.agent_x, self.agent_y):
                    cx = (x1 + x2) / 2
                    cy = (y1 + y2) / 2 + 6
                    radius = min(cell_w, cell_h) * 0.26
                    # Agent outer glow
                    self.canvas.create_oval(cx - radius - 3, cy - radius - 3, cx + radius + 3, cy + radius + 3, fill="#bfdbfe", outline="#3b82f6", width=2)
                    # Agent body
                    self.canvas.create_oval(cx - radius, cy - radius, cx + radius, cy + radius, fill="#1d4ed8", outline="#1e40af", width=2)
                    # Agent label
                    self.canvas.create_text(cx, cy, text="🤖 VAC", font=("Segoe UI", 8, "bold"), fill="#ffffff")

    def toggle_start(self):
        if self.is_running:
            self.is_running = False
            self.btn_start.config(text="▶ Resume", bg="#22c55e")
            self.update_metrics(status="Paused")
        else:
            self.is_running = True
            self.btn_start.config(text="⏸ Pause", bg="#f97316")
            self.run_loop()

    def run_loop(self):
        if not self.is_running:
            return

        is_done = self.step_agent()
        if not is_done and self.is_running:
            delay = self.speed_slider.get()
            self.root.after(delay, self.run_loop)

    def step_agent(self):
        """Executes one tick of the simple reflex agent."""
        if self.battery <= 0:
            self.is_running = False
            self.btn_start.config(text="▶ Start Simulation", bg="#22c55e")
            self.update_metrics(status="🪫 Out of Battery!")
            messagebox.showwarning("Out of Battery", "The vacuum cleaner ran out of battery before fully cleaning the room!")
            return True

        if self.is_all_clean():
            self.is_running = False
            self.btn_start.config(text="▶ Start Simulation", bg="#22c55e")
            self.update_metrics(status="🎉 Room is Clean!")
            messagebox.showinfo("Task Completed", f"🎉 Room is completely cleaned!\nSteps: {self.steps}\nFinal Score: {self.score}")
            return True

        self.steps += 1
        curr = (self.agent_x, self.agent_y)

        # Simple Reflex Rule 1: If Dirty -> SUCK
        if self.grid[self.agent_x][self.agent_y] == 1:
            self.grid[self.agent_x][self.agent_y] = 0
            self.score += 10
            self.cleaned_count += 1
            self.battery -= 1
            status_text = f"Action: SUCK dirt at {curr}"
        else:
            # Simple Reflex Rule 2: If Clean -> MOVE
            self.score -= 1
            self.battery -= 1
            if self.strategy.get() == "systematic":
                self._move_systematic()
                status_text = f"Action: MOVE (systematic) to ({self.agent_x}, {self.agent_y})"
            else:
                self._move_random()
                status_text = f"Action: MOVE (random walk) to ({self.agent_x}, {self.agent_y})"

        self.draw_grid()
        self.update_metrics(status=status_text)
        return False

    def _move_systematic(self):
        if self.agent_y < self.grid_size - 1:
            self.agent_y += 1
        elif self.agent_x < self.grid_size - 1:
            self.agent_x += 1
            self.agent_y = 0
        else:
            # Reset to start if finished sweep but dirt remains
            self.agent_x = 0
            self.agent_y = 0

    def _move_random(self):
        moves = []
        if self.agent_x > 0: moves.append((-1, 0))
        if self.agent_x < self.grid_size - 1: moves.append((1, 0))
        if self.agent_y > 0: moves.append((0, -1))
        if self.agent_y < self.grid_size - 1: moves.append((0, 1))

        if moves:
            dx, dy = random.choice(moves)
            self.agent_x += dx
            self.agent_y += dy

    def is_all_clean(self):
        return all(cell == 0 for row in self.grid for cell in row)

    def update_metrics(self, status=None):
        if status:
            self.lbl_status.config(text=f"Status: {status}")
        self.lbl_score.config(text=f"Score: {self.score}")
        self.lbl_steps.config(text=f"Steps Taken: {self.steps}")
        self.lbl_cleaned.config(text=f"Tiles Cleaned: {self.cleaned_count}")

        dirty_left = sum(cell for row in self.grid for cell in row)
        self.lbl_dirty_remaining.config(text=f"Dirty Left: {dirty_left} / {self.grid_size * self.grid_size}")

        # Battery Bar
        pct = max(0, int((self.battery / self.max_battery) * 100))
        self.battery_bar["value"] = pct
        self.lbl_battery.config(text=f"{self.battery}/{self.max_battery} ({pct}%)")


if __name__ == "__main__":
    root = tk.Tk()
    app = VacuumGUI(root)
    root.mainloop()
