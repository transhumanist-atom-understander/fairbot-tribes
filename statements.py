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



# X is a bot that speaks both dialects. Against an opponent W it
# searches for four proofs at once: the cooperation and defection
# triggers a tribe-1 FairBot would use, and those a tribe-2 FairBot
# would use.
#
# Each pair is a sub-search, which resolves to "cooperate" if its
# cooperation trigger is found first, and "defect" if its defection
# trigger is found first. X plays 1 if the tribe-1 sub-search is the
# first to resolve to cooperation, 2 if the tribe-2 sub-search is,
# and 3 if both resolve to defection.

def x_bot(w: str) -> list[str]:
    c1 = coop_on(w, 1)
    c2 = coop_on(w, 2)
    d1 = defect_on(w, 'X', [2,3])
    d2 = defect_on(w, 'X', [1,3])
    return [f'X₁ ↔ ({c1} ≼ {d1}) ∧ (({c1} ≼ {c2}) ∨ ({d2} ≺ {c2}))',
            f'X₂ ↔ ({c2} ≼ {d2}) ∧ (({c2} ≺ {c1}) ∨ ({d1} ≺ {c1}))',
            f'X₃ ↔ ({d1} ≺ {c1}) ∧ ({d2} ≺ {c2})']

theorems = []

def theorem(label: str, sentence: str) -> None:
    theorems.append((label, sentence))

# X vs DefectBot, which always plays 3

x_vs_db = x_bot('W') + ['W₃ ∧ ¬W₁ ∧ ¬W₂']
db_d1 = defect_on('W', 'X', [2,3])
db_d2 = defect_on('W', 'X', [1,3])
db_reduced = f'¬□□⊥ → ¬X₁ ∧ ¬X₂ ∧ (X₃ ↔ {db_d1} ∧ {db_d2})'
db_trigger_1 = f'¬□□□⊥ → {db_d1}'
db_trigger_2 = f'¬□□□⊥ → {db_d2}'
theorem('db_reduced', argument(x_vs_db, db_reduced))
theorem('db_trigger_1', argument([db_reduced, 'W₃'], db_trigger_1))
theorem('db_trigger_2', argument([db_reduced, 'W₃'], db_trigger_2))
theorem('vs_db', argument([db_reduced, db_trigger_1, db_trigger_2],
                          '¬□□□⊥ → X₃'))

# X vs a FairBot W of the tribe whose signal is `me`,
# where `other` is the other tribe's signal

def vs_tribe(name: str, w: str, me: int, other: int,
             fairbot: list[str]) -> None:
    m = mini[me]
    o = mini[other]
    game = x_bot(w) + fairbot + [f'¬{w}{o}']
    c_me = coop_on(w, me)
    c_other = coop_on(w, other)
    d_me = defect_on(w, 'X', [other,3])
    d_other = defect_on(w, 'X', [me,3])
    p = coop_on('X', me)
    q = defect_on('X', w, [other,3])
    w_halts = f'□({w}{m} ∨ {w}₃)'
    x_not_other = f'□(X{m} ∨ X₃)'
    both = f'(X{m} ∧ {w}{m})'
    goal = f'(¬□□⊥ → {both})'
    # the other tribe's sub-search has resolved to defection
    resolved = f'{d_other} ≺ {c_other}'

    # Once the other tribe's sub-search has resolved to defection,
    # X is a FairBot of this tribe
    x_is_fb = (f'(X{m} ↔ {c_me} ≼ {d_me})'
               ' ∧ '
               f'((X{o} ∨ X₃) ↔ {d_me} ≺ {c_me})')
    w_is_fb = (f'({w}{m} ↔ {p} ≼ {q})'
               ' ∧ '
               f'(({w}{o} ∨ {w}₃) ↔ {q} ≺ {p})')
    theorem(f'{name}_x_is_fairbot', argument(game, f'{resolved} → {x_is_fb}'))
    theorem(f'{name}_w_is_fairbot', argument(game, w_is_fb))

    # FairBot vs FairBot, as in the FairBot post
    fb_game = [x_is_fb, w_is_fb]
    persistence = [f'X{m} → □X{m}', f'{w}{m} → □{w}{m}']
    fb_main = f'(□□X{m} ∧ □□{w}{m} ∧ ¬□⊥) → {both}'
    theorem(f'{name}_fb_persistence_1', argument(fb_game, persistence[0]))
    theorem(f'{name}_fb_persistence_2', argument(fb_game, persistence[1]))
    theorem(f'{name}_fb_main_lemma', argument(fb_game, fb_main))
    theorem(f'{name}_fb_vs_fb',
            argument([fb_main] + persistence, f'¬□⊥ → {both}'))

    # Lemmas about the real game
    halts = f'□□⊥ → ({w}{m} ∨ {w}₃)'
    never_3 = '¬□⊥ → ¬X₃'
    x_persistence = f'X{m} → □X{m}'
    theorem(f'{name}_halts', argument(game, halts))
    theorem(f'{name}_never_3', argument(game, never_3))
    theorem(f'{name}_x_persistence', argument(game, x_persistence))
    case_resolved = f'¬□□⊥ ∧ {w_halts} ∧ ¬{x_not_other} → ⊡({resolved})'
    theorem(f'{name}_case_resolved', argument([f'¬{w}{o}'], case_resolved))
    case_unresolved_1 = f'¬□□⊥ ∧ {x_not_other} → {p}'
    theorem(f'{name}_case_unresolved_1',
            argument([never_3, x_persistence], case_unresolved_1))
    case_unresolved_2 = f'¬□□⊥ ∧ {p} → {c_me}'
    theorem(f'{name}_case_unresolved_2', argument(game, case_unresolved_2))
    main = f'({p} ∧ {c_me} ∧ ¬□□⊥) → {both}'
    theorem(f'{name}_main_lemma', argument(game, main))

    # Löb's theorem: assume the goal is provable, show the goal
    induction = f'□{goal} → {w_halts}'
    theorem(f'{name}_induction', argument([halts], induction))
    # In the step, R stands for `resolved`, and F and G for
    # `x_is_fb` and `w_is_fb`: with those spelled out, the decider
    # is too slow. A theorem stays one when sentences are
    # substituted for its letters.
    lemmas = [induction,
              '⊡(R → F)',
              '⊡G',
              f'⊡(F ∧ G) → (¬□⊥ → {both})',
              f'¬□□⊥ ∧ {w_halts} ∧ ¬{x_not_other} → ⊡R',
              case_unresolved_1,
              case_unresolved_2,
              main]
    conjunction = ' ∧ '.join(f'({i})' for i in lemmas)
    theorem(f'{name}_step', f'{conjunction} → (□{goal} → {goal})')

vs_tribe('y', 'Y', 1, 2, [y_coop, y_defect])
vs_tribe('z', 'Z', 2, 1, [z_coop, z_defect])

# Löb's theorem, to get from each step to its goal: π stands for the
# boxdotted premises of a game, g for the goal
theorem('loeb', '⊡((π → □π) ∧ (π → (□g → g))) → (π → g)')

if __name__ == '__main__':
    for label, sentence in theorems:
        print(f'{label},{sentence}')
