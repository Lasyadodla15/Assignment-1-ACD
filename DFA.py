from graphviz import Digraph

# DFA for strings that contain the substring "110"

transitions = {
    "q0": {"0": "q0", "1": "q1"},
    "q1": {"0": "q2", "1": "q3"},
    "q2": {"0": "q0", "1": "q4"},
    "q3": {"0": "q2", "1": "q3"},
    "q4": {"0": "q4", "1": "q4"}
}

start_state = "q0"
final_states = {"q4"}


# DFA string checking function
def dfa(string):
    current_state = start_state

    for symbol in string:
        if symbol not in transitions[current_state]:
            return False

        current_state = transitions[current_state][symbol]

    return current_state in final_states


# DFA visualization function
def visualize_dfa():
    dot = Digraph("DFA")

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
        for symbol, next_state in moves.items():
            dot.edge(state, next_state, label=symbol)

    # Generate DFA visualization as PNG
    dot.render("DFA_Visualization", format="png", cleanup=True)

    print("DFA visualization generated successfully!")
    print("File: DFA_Visualization.png")


# Main program
string = input("Enter a string containing 0 and 1: ")

if dfa(string):
    print("String is ACCEPTED")
else:
    print("String is REJECTED")

# Generate DFA visualization
visualize_dfa()
