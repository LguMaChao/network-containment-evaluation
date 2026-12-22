"""Trace schedules on a small synthetic network. No dependencies."""
CHILDREN = {'root': ['A', 'B'], 'A': ['C'], 'B': ['D']}
VALUES = {'A': 4, 'B': 5, 'C': 8, 'D': 2}


def replay(moves):
    infected = {'root'}
    protected = set()
    for turn, node in enumerate(moves, 1):
        if node not in VALUES or node in infected or node in protected:
            return 0, f'illegal move {node} in round {turn}'
        protected.add(node)
        infected.update({v for u in infected for v in CHILDREN.get(u, [])
                         if v not in protected})
        if all(v in infected or v in protected
               for u in infected for v in CHILDREN.get(u, [])):
            return sum(w for v, w in VALUES.items() if v not in infected), 'valid'
    return 0, 'incomplete'


if __name__ == '__main__':
    for schedule in ['AB', 'AC', 'AD', 'BC']:
        saved, status = replay(schedule)
        print(f'{schedule}: {status}, saved {saved}/{sum(VALUES.values())}')
