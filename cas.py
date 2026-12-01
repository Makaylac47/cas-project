
from automata.fa.dfa import DFA


dfa=DFA(

states = {'q0', 'q1', 'q2', 'q3'},
input_symbols = {"clap", "silence"},
transitions={
    'q0': {'clap': 'q1', 'silence': 'q0'},
    'q1': {'clap': 'q2', 'silence': 'q1'},
    'q2': {'clap': 'q3', 'silence': 'q2'},
    'q3': {'clap': 'q0', 'silence': 'q3'}
},
initial_state='q0',
final_states={'q2', 'q3'}
)

print(dfa.accepts_input(["clap", "silence", "clap", "silence"]))
print(dfa.accepts_input(["silence", "silence"]))