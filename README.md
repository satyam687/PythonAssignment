# Warehouse → Agent → Package Routing Assignment (Python)

##  Problem

Assign delivery agents to packages such that total travel distance is minimized.

Each delivery follows:

Agent → Warehouse → Destination

The nearest agent is selected using Euclidean distance.

---

## Requirements

- Python 3.13
- No external libraries required
- All JSON test files in same directory

---

##  How to Run

```bash
python assignment.py
```

---

##  Approach

For each package:

1. Compute distance from every agent to warehouse
2. Add warehouse to destination distance
3. Select minimum

Formula:

distance = dist(agent, warehouse) + dist(warehouse, destination)

Distance metric: Euclidean

---

##  Assumptions

If logic is ambiguous, these engineering decisions are used:

- Agents can deliver multiple packages
- No capacity/time constraints
- Greedy nearest-agent strategy
- Tie → first agent selected
- Supports both dict & list JSON formats
- Missing data safely skipped
- All test files processed automatically

---

##  Complexity

Time: O(P × A)  
Space: O(1)

Where:
- P = packages
- A = agents

---

#  Project Structure

```
assignment.py
README.md
base_case.json
test_case_1.json
test_case_2.json
test_case_3.json
test_case_4.json
test_case_5.json 
test_case_6.json
test_case_7.json
test_case_8.json
test_case_9.json
test_case_10.json

##   Example Output

```
P1 -> A1 | distance = 57.07
P2 -> A2 | distance = 43.03
Total Distance: 164.66
```

---

# Features

✔ Automatic file detection  
✔ Clean modular code  
✔ No dependencies  
✔ Deterministic results  
✔ Production-style structure  
Satyam Kushwaha  
Full Stack Python Developer  
Python • Django • REST APIs • React
