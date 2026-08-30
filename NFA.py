from graphviz import Digraph

# NFA for strings containing 00, 11, or 22

transitions = {
    "q1": {
        "0": {"q1", "q2"},
        "1": {"q1", "q3"},
        "2": {"q1", "q4"}
    },

    "q2": {
        "0": {"q2", "q5"},
        "1": {"q2"},
        "2": {"q2"}
    },

    "q3": {
        "0": {"q3"},
        "1": {"q3", "q5"},
        "2": {"q3"}
    },

    "q4": {
        "0": {"q4"},
        "1": {"q4"},
        "2": {"q4", "q5"}
    },

    "q5": {
        "0": set(),
        "1": set(),
        "2": set()
    }
}

start_state = "q1"
final_states = {"q5"}


# NFA string checking function
def nfa(string):
    current_states = {start_state}

    for symbol in string:
        next_states = set()

        for state in current_states:
            if symbol in transitions[state]:
                next_states.update(transitions[state][symbol])

        current_states = next_states

    return bool(current_states & final_states)


# NFA visualization function
def visualize_nfa():
    dot = Digraph("NFA")

    # Add states
    for state in transitions:
        if state in final_states:
            dot.node(state, shape="doublecircle")
        else:
            dot.node(state, shape="circle")

    # Add arrow for initial state
    dot.node("start", shape="none", label="")
    dot.edge("start", start_state)

    # Add transitions
    for state, moves in transitions.items():
        for symbol, next_states in moves.items():
            for next_state in next_states:
                dot.edge(state, next_state, label=symbol)

    # Generate NFA visualization as PNG
    dot.render("NFA_Visualization", format="png", cleanup=True)

    print("NFA visualization generated successfully!")
    print("File: NFA_Visualization.png")


# Main program
string = input("Enter a string containing 0, 1 and 2: ")

if nfa(string):
    print("String is ACCEPTED")
else:
    print("String is REJECTED")

# Generate NFA visualization
visualize_nfa()
