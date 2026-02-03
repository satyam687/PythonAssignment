import json
import math
import random
import csv
import glob
import os


# =====================================================
# Distance (Euclidean)
# =====================================================
def distance(p1, p2):
    return math.sqrt((p1[0]-p2[0])**2 + (p1[1]-p2[1])**2)


# =====================================================
# Normalize warehouses/agents
# (handles dict OR list format safely)
# =====================================================
def normalize(data):

    # warehouses
    if isinstance(data["warehouses"], list):
        warehouses = {w["id"]: w["location"] for w in data["warehouses"]}
    else:
        warehouses = data["warehouses"]

    # agents
    if isinstance(data["agents"], list):
        agents = {a["id"]: a["location"] for a in data["agents"]}
    else:
        agents = data["agents"].copy()

    return warehouses, agents


# =====================================================
# BONUS: random delay
# =====================================================
def random_delay():
    return random.randint(1, 10)


# =====================================================
# BONUS: ascii route visualization
# =====================================================
def visualize_route(agent, warehouse, dest):
    print(f"[ROUTE] {agent} -> {warehouse} -> {dest}")


# =====================================================
# BONUS: new agent joins mid-day
# =====================================================
def add_new_agent(agents, report):
    agent_id = "A99"
    agents[agent_id] = [20, 20]

    report[agent_id] = {
        "packages_delivered": 0,
        "total_distance": 0.0
    }

    print("\n New agent A99 joined mid-day!\n")


# =====================================================
# Find nearest agent
# =====================================================
def nearest_agent(agents, warehouse_loc):
    best_agent = None
    best_dist = float("inf")

    for aid, loc in agents.items():
        d = distance(loc, warehouse_loc)
        if d < best_dist:
            best_dist = d
            best_agent = aid

    return best_agent, best_dist


# =====================================================
# Simulation per file
# =====================================================
def simulate_file(filename):

    print("\n" + "="*60)
    print(f" Running Simulation for {filename}")
    print("="*60)

    with open(filename) as f:
        data = json.load(f)

    warehouses, agents = normalize(data)
    packages = data["packages"]

    # stats
    report = {
        aid: {"packages_delivered": 0, "total_distance": 0.0}
        for aid in agents
    }

    for i, pkg in enumerate(packages):

        # BONUS: new agent halfway through day
        if i == len(packages)//2:
            add_new_agent(agents, report)

        wid = pkg.get("warehouse") or pkg.get("warehouse_id")

        warehouse_loc = warehouses[wid]
        dest = pkg["destination"]

        aid, d1 = nearest_agent(agents, warehouse_loc)
        d2 = distance(warehouse_loc, dest)

        total_trip = d1 + d2
        delay = random_delay()

        report[aid]["packages_delivered"] += 1
        report[aid]["total_distance"] += total_trip

        visualize_route(aid, wid, dest)

        print(f"{pkg['id']} -> {aid} | dist={round(total_trip,2)} | delay={delay}m")

    # =================================================
    # Calculate efficiency
    # =================================================
    best_agent = None
    best_eff = float("inf")

    for aid, info in report.items():
        p = info["packages_delivered"]
        total = round(info["total_distance"], 2)

        eff = round(total/p, 2) if p else 0

        info["total_distance"] = total
        info["efficiency"] = eff

        if p and eff < best_eff:
            best_eff = eff
            best_agent = aid

    report["best_agent"] = best_agent

    # =================================================
    # Save JSON report
    # =================================================
    json_name = f"report_{filename.replace('.json','')}.json"

    with open(json_name, "w") as f:
        json.dump(report, f, indent=4)

    # =================================================
    # BONUS: save CSV top performer
    # =================================================
    csv_name = f"top_{filename.replace('.json','')}.csv"

    best = report["best_agent"]

    with open(csv_name, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["Agent", "Packages", "Distance", "Efficiency"])
        writer.writerow([
            best,
            report[best]["packages_delivered"],
            report[best]["total_distance"],
            report[best]["efficiency"]
        ])

    print(f"\n  Saved {json_name}")
    print(f"  Saved {csv_name}")
    print(f" Best Agent: {best_agent}")


# =====================================================
# MAIN → run ALL files automatically
# =====================================================
def main():

    files = []

    if os.path.exists("base_case.json"):
        files.append("base_case.json")

    test_files = glob.glob("test_case_*.json")

    # numeric sort (VERY IMPORTANT)
    test_files.sort(key=lambda x: int(x.split("_")[-1].split(".")[0]))

    files += test_files

    if not files:
        print("No test files found.")
        return

    for f in files:
        simulate_file(f)


# =====================================================
if __name__ == "__main__":
    main()
