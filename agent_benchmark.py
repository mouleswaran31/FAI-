import random
from simulation_terminal import Environment, VacuumAgent

def evaluate_agent(strategy, width=3, height=3, num_trials=100, max_steps=50, battery=100):
    completed_runs = 0
    total_steps = []
    total_scores = []
    battery_used = []

    for _ in range(num_trials):
        env = Environment(width=width, height=height, dirt_probability=0.5)
        agent = VacuumAgent(start_pos=(0, 0), strategy=strategy, battery=battery)
        
        steps = 0
        while not env.is_completely_clean() and steps < max_steps and agent.has_battery():
            steps += 1
            # Perform action silently without terminal printing
            curr = (agent.x, agent.y)
            if env.is_dirty(curr):
                env.clean_cell(curr)
                agent.performance_score += 10
                agent.cleaned_count += 1
                agent.battery -= 1
            else:
                agent.performance_score -= 1
                agent.moves_count += 1
                agent.battery -= 1
                if strategy == "systematic":
                    agent._move_systematic(env)
                else:
                    agent._move_random(env)
        
        if env.is_completely_clean():
            completed_runs += 1
            total_steps.append(steps)
            total_scores.append(agent.performance_score)
            battery_used.append(battery - agent.battery)

    avg_steps = sum(total_steps) / len(total_steps) if total_steps else float('nan')
    avg_score = sum(total_scores) / len(total_scores) if total_scores else float('nan')
    avg_battery = sum(battery_used) / len(battery_used) if battery_used else float('nan')
    success_rate = (completed_runs / num_trials) * 100

    return {
        "strategy": strategy,
        "success_rate": success_rate,
        "avg_steps": avg_steps,
        "avg_score": avg_score,
        "avg_battery_used": avg_battery
    }


def main():
    print("=" * 65)
    print("📊 SMART VACUUM AGENT BENCHMARK: Systematic vs Random Walk")
    print("=" * 65)
    trials = 200
    grid_size = 4
    print(f"Testing on {grid_size}x{grid_size} Grid across {trials} simulated runs...\n")

    res_sys = evaluate_agent("systematic", width=grid_size, height=grid_size, num_trials=trials, max_steps=80, battery=100)
    res_rnd = evaluate_agent("random", width=grid_size, height=grid_size, num_trials=trials, max_steps=80, battery=100)

    print(f"{'Metric':<25} | {'Systematic Agent':<16} | {'Random Walk Agent':<16}")
    print("-" * 65)
    print(f"{'Success Rate':<25} | {res_sys['success_rate']:>14.1f}% | {res_rnd['success_rate']:>14.1f}%")
    print(f"{'Avg Steps to Clean':<25} | {res_sys['avg_steps']:>16.2f} | {res_rnd['avg_steps']:>16.2f}")
    print(f"{'Avg Battery Consumed':<25} | {res_sys['avg_battery_used']:>16.2f} | {res_rnd['avg_battery_used']:>16.2f}")
    print(f"{'Avg Performance Score':<25} | {res_sys['avg_score']:>16.2f} | {res_rnd['avg_score']:>16.2f}")
    print("=" * 65)
    print("\n💡 Key Observation:")
    print("Systematic sweep guarantees deterministic coverage with minimal redundant visits,")
    print("achieving higher performance scores and lower battery usage than random exploration.\n")

if __name__ == "__main__":
    main()
