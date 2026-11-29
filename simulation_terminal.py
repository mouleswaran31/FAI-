import random
import time
import sys

# Ensure UTF-8 output encoding on Windows terminal if available
if sys.platform == "win32":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass

class Environment:
    """
    Represents the 2D room environment.
    Grid cell values:
        0: Clean
        1: Dirty
    """
    def __init__(self, width=3, height=3, dirt_probability=0.5):
        self.width = width
        self.height = height
        self.grid = [
            [1 if random.random() < dirt_probability else 0 for _ in range(width)]
            for _ in range(height)
        ]

    def display(self, agent_pos, battery=None):
        """Prints the visual grid layout to the console."""
        print("+" + "------+" * self.width)
        for r in range(self.height):
            row_str = "|"
            for c in range(self.width):
                cell_status = "D" if self.grid[r][c] == 1 else " "
                if (r, c) == agent_pos:
                    row_str += f" [{cell_status}] |"
                else:
                    row_str += f"  {cell_status}   |"
            print(row_str)
            print("+" + "------+" * self.width)
        if battery is not None:
            print(f"Battery: {battery}")
        print()

    def is_dirty(self, pos):
        r, c = pos
        return self.grid[r][c] == 1

    def clean_cell(self, pos):
        r, c = pos
        self.grid[r][c] = 0

    def is_completely_clean(self):
        return all(cell == 0 for row in self.grid for cell in row)

    def total_dirty_tiles(self):
        return sum(cell for row in self.grid for cell in row)


class VacuumAgent:
    """
    Simple Reflex Agent for room cleaning.
    Supports systematic scanning (zig-zag) or random walk.
    """
    def __init__(self, start_pos=(0, 0), strategy="systematic", battery=30):
        self.x, self.y = start_pos
        self.strategy = strategy  # 'systematic' or 'random'
        self.battery = battery
        self.performance_score = 0
        self.cleaned_count = 0
        self.moves_count = 0

    def has_battery(self):
        return self.battery > 0

    def perceive_and_act(self, env):
        if not self.has_battery():
            print("[Agent] Out of battery!")
            return False

        current_pos = (self.x, self.y)

        # Rule 1: SUCK dirt if cell is dirty
        if env.is_dirty(current_pos):
            print(f"[Agent at {current_pos}] Detected DIRT -> Action: SUCK")
            env.clean_cell(current_pos)
            self.performance_score += 10
            self.cleaned_count += 1
            self.battery -= 1
            return True

        # Rule 2: MOVE if cell is clean
        print(f"[Agent at {current_pos}] Cell is CLEAN -> Action: MOVE")
        self.performance_score -= 1
        self.moves_count += 1
        self.battery -= 1

        if self.strategy == "systematic":
            self._move_systematic(env)
        else:
            self._move_random(env)

        return True

    def _move_systematic(self, env):
        """Sweeps left-to-right, then next row."""
        if self.y < env.width - 1:
            self.y += 1
        elif self.x < env.height - 1:
            self.x += 1
            self.y = 0

    def _move_random(self, env):
        """Randomly picks one valid adjacent direction (Up, Down, Left, Right)."""
        directions = []
        if self.x > 0:
            directions.append((-1, 0))  # Up
        if self.x < env.height - 1:
            directions.append((1, 0))   # Down
        if self.y > 0:
            directions.append((0, -1))  # Left
        if self.y < env.width - 1:
            directions.append((0, 1))   # Right

        if directions:
            dx, dy = random.choice(directions)
            self.x += dx
            self.y += dy


def run_simulation(width=3, height=3, strategy="systematic", battery=30, max_steps=25, delay=0.3):
    print("=" * 55)
    print(f"STARTING VACUUM CLEANER SIMULATION ({strategy.upper()} MODE)")
    print("=" * 55)
    print("Legend: [D] = Dirt with Agent, [ ] = Clean with Agent, D = Dirt, Space = Clean\n")

    env = Environment(width=width, height=height, dirt_probability=0.6)
    agent = VacuumAgent(start_pos=(0, 0), strategy=strategy, battery=battery)

    steps = 0
    initial_dirt = env.total_dirty_tiles()
    print(f"Initial Dirty Tiles: {initial_dirt} / {width * height}\n")

    while not env.is_completely_clean() and steps < max_steps and agent.has_battery():
        steps += 1
        print(f"--- Step {steps} ---")
        env.display((agent.x, agent.y), battery=agent.battery)

        agent.perceive_and_act(env)
        time.sleep(delay)

    print("\n" + "=" * 55)
    print("SIMULATION COMPLETED")
    print("=" * 55)
    if env.is_completely_clean():
        print("[SUCCESS] Room is fully cleaned!")
    elif not agent.has_battery():
        print("[FAILURE] Agent ran out of battery before completing the task.")
    else:
        print("[TIMEOUT] Max step limit reached.")

    print(f"Steps Taken: {steps}")
    print(f"Tiles Cleaned: {agent.cleaned_count}")
    print(f"Remaining Battery: {agent.battery}")
    print(f"Final Performance Score: {agent.performance_score}")
    print("=" * 55 + "\n")


if __name__ == "__main__":
    # Run the systematic walk simulation
    run_simulation(width=3, height=3, strategy="systematic", battery=25, max_steps=20, delay=0.2)
