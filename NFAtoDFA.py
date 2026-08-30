from graphviz import Digraph

# NFA to DFA Conversion using Subset Construction

nfa = {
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

alphabet = {"0", "1", "2"}

start_state = frozenset({"q1"})
final_states = {"q5"}


def nfa_to_dfa():

    dfa = {}
    unprocessed = [start_state]
    dfa_states = {start_state}

    while unprocessed:

        current = unprocessed.pop(0)

        dfa[current] = {}

        for symbol in alphabet:

            next_state = set()

            for state in current:
                next_state.update(nfa[state][symbol])

            next_state = frozenset(next_state)

            dfa[current][symbol] = next_state

            if next_state not in dfa_states:
                dfa_states.add(next_state)
                unprocessed.append(next_state)

    return dfa


# Convert NFA to DFA
dfa = nfa_to_dfa()


# Display DFA transitions
print("DFA TRANSITIONS:")
print("----------------")

for state in dfa:
    for symbol in alphabet:
        print(
            set(state),
            "--", symbol, "-->",
            set(dfa[state][symbol])
        )


# Display DFA final states
print("\nDFA FINAL STATES:")
print("----------------")

for state in dfa:
    if "q5" in state:
        print(set(state))


# -------------------------------------------------
# DFA VISUALIZATION
# -------------------------------------------------

def state_name(state):
    """
    Convert a DFA state such as
    frozenset({'q1', 'q2'})
    into a readable name {q1,q2}.
    """

    if not state:
        return "∅"

    return "{" + ",".join(sorted(state)) + "}"


def visualize_dfa():
    dot = Digraph("NFA_to_DFA")

    # Add DFA states
    for state in dfa:

        if "q5" in state:
            dot.node(
                state_name(state),
                shape="doublecircle"
            )
        else:
            dot.node(
                state_name(state),
                shape="circle"
            )

    # Add states that appear only as destinations
    for state in dfa:
        for next_state in dfa[state].values():

            if state_name(next_state) not in dot.body:
                if "q5" in next_state:
                    dot.node(
                        state_name(next_state),
                        shape="doublecircle"
                    )
                else:
                    dot.node(
                        state_name(next_state),
                        shape="circle"
                    )

    # Add initial state arrow
    dot.node("start", shape="none", label="")
    dot.edge("start", state_name(start_state))

    # Add DFA transitions
    for state in dfa:

        for symbol, next_state in dfa[state].items():

            dot.edge(
                state_name(state),
                state_name(next_state),
                label=symbol
            )

    # Generate PNG
    dot.render(
        "NFA_to_DFA_Visualization",
        format="png",
        cleanup=True
    )

    print("\nDFA visualization generated successfully!")
    print("File: NFA_to_DFA_Visualization.png")


# Generate visualization
visualize_dfa()
