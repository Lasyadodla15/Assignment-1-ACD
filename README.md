# Assignment 1 — Automata & Compiler Design

**Name:** Dodla Lasya  
**Roll No.:** 24071A7215  
**Branch:** AI&DS

---

## 📌 Assignment Overview

This assignment demonstrates three fundamental concepts of Automata Theory using Python:

1. Deterministic Finite Automaton (DFA)
2. Nondeterministic Finite Automaton (NFA)
3. NFA to DFA conversion using **Subset Construction**

The programs implement the automata using transition tables, process input strings, determine acceptance/rejection, and convert the given NFA into an equivalent DFA.

---
## 🎥 Demonstration Video

Link: [Demo-Video](https://drive.google.com/file/d/1cTS80CcnU3r_QTBwMjuFYBnAjvuG4dxl/view?usp=sharing)

---

# 1. Deterministic Finite Automaton (DFA)

## Problem Statement

Design and implement a DFA over the alphabet `{0, 1}` and determine whether a given input string is accepted or rejected based on the given transition diagram.

### DFA Definition

- **States:** `{q0, q1, q2, q3, q4}`
- **Alphabet:** `{0, 1}`
- **Start State:** `q0`
- **Final State:** `q4`

## DFA Transition Graph

![DFA Transition Graph](DFA_Visualization.png)

## DFA Transition Table

| State | 0 | 1 |
|---|---|---|
| q0 | q0 | q1 |
| q1 | q2 | q3 |
| q2 | q0 | q4 |
| q3 | q2 | q3 |
| q4 | q4 | q4 |

The DFA reads the input string one symbol at a time. After the complete string is processed, the string is accepted if the machine ends in the final state `q4`.

## Sample Input 1 — Accepted

```text
101
```

### State Flow

```text
q0 → q1 → q2 → q4
```

### Output

```text
String is ACCEPTED
```

## Sample Input 2 — Rejected

```text
100
```

### State Flow

```text
q0 → q1 → q2 → q0
```

### Output

```text
String is REJECTED
```

---

# 2. Nondeterministic Finite Automaton (NFA)

## Problem Statement

Design and implement an NFA over the alphabet `{0, 1, 2}` that accepts strings containing at least one occurrence of two consecutive identical symbols:

```text
00
11
22
```

The NFA can have multiple possible transitions for the same state and input symbol.

### NFA Definition

- **States:** `{q1, q2, q3, q4, q5}`
- **Alphabet:** `{0, 1, 2}`
- **Start State:** `q1`
- **Final State:** `q5`

## NFA Transition Graph

![NFA Transition Graph](NFA_Visualization.png)

## NFA Transition Table

| State | 0 | 1 | 2 |
|---|---|---|---|
| q1 | `{q1,q2}` | `{q1,q3}` | `{q1,q4}` |
| q2 | `{q2,q5}` | `{q2}` | `{q2}` |
| q3 | `{q3}` | `{q3,q5}` | `{q3}` |
| q4 | `{q4}` | `{q4}` | `{q4,q5}` |
| q5 | `∅` | `∅` | `∅` |

For example, `δ(q1, 0) = {q1,q2}` means that when the NFA is in `q1` and reads `0`, it can move to either `q1` or `q2`.

## Sample Input 1 — Accepted

```text
00
```

### Possible State Flow

```text
{q1}
   ↓ 0
{q1,q2}
   ↓ 0
{q1,q2,q5}
```

Since `q5` is reached, the string is accepted.

### Output

```text
String is ACCEPTED
```

## Sample Input 2 — Accepted

```text
120021
```

The string contains `00`, so one possible path reaches `q5`.

### Output

```text
String is ACCEPTED
```

## Sample Input 3 — Rejected

```text
012
```

The string does not contain `00`, `11`, or `22`.

### Output

```text
String is REJECTED
```

---

# 3. NFA to DFA Conversion

## Problem Statement

Convert the given NFA into an equivalent DFA using the **Subset Construction Method**.

The main idea is that a **set of NFA states becomes one state of the DFA**.

For example:

```text
NFA states:
{q1,q2}

become one DFA state:
{q1,q2}
```

## Conversion Steps

1. Start with the NFA start state `{q1}`.
2. Treat `{q1}` as the start state of the DFA.
3. For each input symbol, find the destinations of all NFA states in the current set.
4. Combine all destinations into one set.
5. Treat every new set as a new DFA state.
6. Continue until no new reachable sets are produced.
7. Any DFA state containing the NFA final state `q5` is a final state.

## Example

Starting DFA state:

```text
{q1}
```

For input `0`:

```text
q1 → {q1,q2}
```

Therefore:

```text
{q1} --0--> {q1,q2}
```

For input `1`:

```text
q1 → {q1,q3}
```

Therefore:

```text
{q1} --1--> {q1,q3}
```

For input `2`:

```text
q1 → {q1,q4}
```

Therefore:

```text
{q1} --2--> {q1,q4}
```

The same process is repeated for every newly generated set.

## Reachable DFA States

```text
{q1}
{q1,q2}
{q1,q3}
{q1,q4}
{q1,q2,q5}
{q1,q2,q3}
{q1,q2,q4}
{q1,q3,q5}
{q1,q3,q4}
{q1,q4,q5}
{q1,q2,q3,q5}
{q1,q2,q3,q4}
{q1,q2,q4,q5}
{q1,q3,q4,q5}
{q1,q2,q3,q4,q5}
```

The DFA start state is `{q1}`.

The DFA final states are all states containing `q5`.

## Complete DFA Transition Table

| DFA State | 0 | 1 | 2 |
|---|---|---|---|
| `{q1}` | `{q1,q2}` | `{q1,q3}` | `{q1,q4}` |
| `{q1,q2}` | `{q1,q2,q5}` | `{q1,q2,q3}` | `{q1,q2,q4}` |
| `{q1,q3}` | `{q1,q2,q3}` | `{q1,q3,q5}` | `{q1,q3,q4}` |
| `{q1,q4}` | `{q1,q2,q4}` | `{q1,q3,q4}` | `{q1,q4,q5}` |
| `{q1,q2,q5}` | `{q1,q2,q5}` | `{q1,q2,q3}` | `{q1,q2,q4}` |
| `{q1,q2,q3}` | `{q1,q2,q3,q5}` | `{q1,q2,q3,q5}` | `{q1,q2,q3,q4}` |
| `{q1,q2,q4}` | `{q1,q2,q4,q5}` | `{q1,q2,q3,q4}` | `{q1,q2,q4,q5}` |
| `{q1,q3,q5}` | `{q1,q2,q3}` | `{q1,q3,q5}` | `{q1,q3,q4}` |
| `{q1,q3,q4}` | `{q1,q2,q3,q4}` | `{q1,q3,q4,q5}` | `{q1,q3,q4,q5}` |
| `{q1,q4,q5}` | `{q1,q2,q4}` | `{q1,q3,q4}` | `{q1,q4,q5}` |
| `{q1,q2,q3,q5}` | `{q1,q2,q3,q5}` | `{q1,q2,q3,q5}` | `{q1,q2,q3,q4}` |
| `{q1,q2,q3,q4}` | `{q1,q2,q3,q4,q5}` | `{q1,q2,q3,q4,q5}` | `{q1,q2,q3,q4,q5}` |
| `{q1,q2,q4,q5}` | `{q1,q2,q4,q5}` | `{q1,q2,q3,q4}` | `{q1,q2,q4,q5}` |
| `{q1,q3,q4,q5}` | `{q1,q2,q3,q4}` | `{q1,q3,q4,q5}` | `{q1,q3,q4,q5}` |
| `{q1,q2,q3,q4,q5}` | `{q1,q2,q3,q4,q5}` | `{q1,q2,q3,q4,q5}` | `{q1,q2,q3,q4,q5}` |

---

# 🧠 Important Concepts

### DFA

A DFA has exactly **one next state** for every state and input symbol.

```text
q0 --0--> q1
```

### NFA

An NFA can have **multiple possible next states**.

```text
q1 --0--> {q1,q2}
```

### NFA → DFA

A set of NFA states becomes **one DFA state**.

```text
{q1,q2} → one DFA state
```

If a DFA state contains the NFA final state `q5`, that DFA state is also final.

```text
{q1,q2,q5} → FINAL
```

---

# 📂 Assignment Files

```text
Assignment 1/
│
├── README.md
├── DFA.py
├── NFA.py
├── NFAtoDFA.py
├── NFA_to_DFA_Visualization.png
├── DFA_Visualization.png
└── NFA_Visualization.png
```

---

# ⚙️ Installation

Make sure **Python 3** is installed.

The DFA, NFA, and NFA-to-DFA programs use **Graphviz** to generate the automata visualization graphs.

### 1. Install the Python Graphviz library

Open the terminal in VS Code and run:

```bash
pip install graphviz
```

### 2. Install Graphviz software

Download and install Graphviz from the official website:

https://graphviz.org/download/

On Windows, choose the **64-bit installer** for a typical 64-bit system and enable the option to **add Graphviz to the system PATH** during installation.

After installation, restart VS Code and verify it by running:

```bash
dot -V
```

If the installation is successful, the terminal will display the installed Graphviz version.

---

# ▶️ How to Run

Make sure Python 3 is installed.

Run the DFA program:

```bash
python DFA.py
```

Run the NFA program:

```bash
python NFA.py
```

Run the NFA to DFA conversion:

```bash
python NFAtoDFA.py
```

Enter the input string when prompted.

---

# 🛠️ Technologies Used

- Python 3
- Graphviz
- Python `graphviz` library
- Automata Theory
- Finite Automata
- DFA
- NFA
- Subset Construction

The Python `graphviz` library and Graphviz software are required for generating the visualization images.

---

# 📚 Concepts Demonstrated

- Deterministic Finite Automata
- Nondeterministic Finite Automata
- DFA transition functions
- NFA transition relations
- Multiple active states
- String acceptance
- State transition tables
- Subset Construction
- NFA to DFA conversion
- Equivalent DFA generation

---

## 👤 Student Details

**Name:** Dodla Lasya  
**Roll No.:** 24071A7215  
**Branch:** AI&DS
