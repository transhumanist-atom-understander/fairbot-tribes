def argument(theorems: list[str], conclusion: str) -> str:
    wrapped = [f'({i})' for i in theorems]
    conjunction = ' ∧ '.join(wrapped)
    return f'⊡({conjunction}) → ({conclusion})'

mini = dict({1: '₁',
             2: '₂',
             3: '₃'})

def disjoin(symbols: list[str]) -> str:
    if len(symbols) == 1:
        return symbols[0]
    else:
        disjunction = ' ∨ '.join(symbols)
        return f'({disjunction})'

def coop_on(opponent : str, number: int) -> str:
    # Statement meaning opponent cooperates
    opp_coop = f'{opponent}{mini[number]}'
    return f'□□{opp_coop}'

# Provability statements meaning trigger
# for defection/cooperation found
# (the trigger statement with a box)

def defect_on(opponent : str, self : str, numbers: [int]) -> str:
    # Statement meaning opponent defects
    opp_defect = disjoin([f'{opponent}{mini[n]}' for n in numbers])
    # Statement meaning self defects
    self_coop = disjoin([f'{self}{mini[n]}' for n in numbers])
    return f'□(□{opp_defect} ≺ □{self_coop})'

# Y is a FairBot from a tribe that interprets
# 1 to be cooperation
y_coop = f'Y₁ ↔ {coop_on('X', 1)} ≼ {defect_on('X', 'Y', [2,3])}'
y_defect = f'Y₃ ↔ {defect_on('X', 'Y', [2,3])} ≺ {coop_on('X', 1)}'

# Same but considers 2 to be cooperation
z_coop = f'Z₂ ↔ {coop_on('X', 2)} ≼ {defect_on('X', 'Z', [1,3])}'
z_defect = f'Z₃ ↔ {defect_on('X', 'Z', [1,3])} ≺ {coop_on('X', 2)}'


