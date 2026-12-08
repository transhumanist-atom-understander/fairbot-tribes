import statements as st

# Sentences are typeset, with the long defection triggers abbreviated.

symbols = {'⊡': r'\boxdot ', '□': r'\Box ', '¬': r'\lnot ', '∧': r'\land',
           '∨': r'\lor', '→': r'\rightarrow', '↔': r'\leftrightarrow',
           '≺': r'\prec', '≼': r'\preceq', '⊥': r'\bot', 'Ω': r'\Omega',
           'Τ': r'\mathrm{T}', 'π': r'\pi',
           '₁': '_1', '₂': '_2', '₃': '_3'}

def tex(sentence, abbreviations={}):
    for i, trigger in enumerate(abbreviations):
        sentence = sentence.replace(trigger, f'⟦{i}⟧')
    for symbol, command in symbols.items():
        sentence = sentence.replace(symbol, command)
    for i, name in enumerate(abbreviations.values()):
        sentence = sentence.replace(f'⟦{i}⟧', name)
    return sentence

def math(body):
    return f'```math\n{body}\n```'

def lines(sentences, abbreviations={}):
    rows = r' \\ '.join(tex(s, abbreviations).replace(r'\leftrightarrow', r'&\leftrightarrow', 1)
                        for s in sentences)
    return math(rf'\begin{{aligned}} {rows} \end{{aligned}}')

def rule(premises, conclusion, abbreviations={}):
    above = r' \\ '.join(tex(p, abbreviations) for p in premises)
    return math(rf'\frac{{\begin{{gathered}} {above} \end{{gathered}}}}'
                rf'{{{tex(conclusion, abbreviations)}}}')

by_label = {t[0]: t for t in st.theorems}

def show(label, abbreviations, names):
    _, name, premises, conclusion = by_label[label]
    if name == 'lemmas':
        return rule(premises, conclusion, abbreviations)
    return math(rf'{names[name]} \vdash {tex(conclusion, abbreviations)}')

def show_all(labels, abbreviations, names):
    return '\n\n'.join(show(label, abbreviations, names) for label in labels)

def triggers(w):
    return {st.defect_on(w, 'X', [2,3]): r'd_\Omega',
            st.defect_on(w, 'X', [1,3]): r'd_\mathrm{T}'}

def tribe(n, w, me, other, fairbot):
    sub = st.sub[other]
    own = st.sub[me]
    d_w = st.defect_on('X', w, [other,3])
    ab = triggers(w) | {d_w: f'd_{w}'}
    names = {'game': rf'\mathrm{{Game}}_{w}',
             'unfolded': rf'\mathrm{{Unfolded}}_{w}',
             'fairbots': 'F, G'}
    s = lambda *labels: show_all(labels, ab, names)
    rules = fairbot + [f'¬{w}{st.mini[other]}']
    _, _, fb_game, _ = by_label[f'{n}_fb_main_lemma']
    lemmas, goal = st.steps[n]
    return rf'''
## X vs a FairBot of tribe {me}

The FairBot is ${w}$, and its defection trigger is

{math(rf'd_{w} = {tex(d_w)}')}

$\mathrm{{Game}}_{w}$ is the definition of X above, with ${w}$ for $W$, and these:

{lines(rules, ab)}

$\mathrm{{Unfolded}}_{w}$ is the same with the unfolded definition of X.
It follows from $\mathrm{{Game}}_{w}$:

{s(f'{n}_unfold_1', f'{n}_unfold_2', f'{n}_unfold_3')}

Once ${tex(sub)}$ has returned 3, X is a FairBot of tribe {me}, with "defect" meaning "play {other} or 3".
${w}$ is one too, given that it never plays {other}.
Call the two definitions of a FairBot here $F$, the one for X after the arrow, and $G$, the one for ${w}$.

{s(f'{n}_x_is_fairbot', f'{n}_w_is_fairbot')}

FairBot vs FairBot from $F$ and $G$ alone, as in the FairBot post: persistence, the main lemma, and cooperation in $\mathrm{{PA}}+1$.

{s(f'{n}_fb_persistence_1', f'{n}_fb_persistence_2', f'{n}_fb_main_lemma', f'{n}_fb_vs_fb')}

Lemmas about the real game.
If $\mathrm{{PA}}+1$ is inconsistent ${w}$ halts, if $\mathrm{{PA}}$ is consistent X doesn't play 3, and X's cooperation is provable if true.

{s(f'{n}_halts', f'{n}_never_3', f'{n}_x_persistence')}

Now two cases, assuming two consistency statements.
If ${w}$ provably halts and X is not provably playing {me} or 3, then ${tex(sub)}$ finds its defection trigger first, so it returns 3, now and provably.

{s(f'{n}_case_comparison', f'{n}_case_resolved')}

Otherwise X provably plays {me} or 3.
Then X provably provably plays {me}, so ${w}$ provably provably plays {me}, so both play {me}.

{s(f'{n}_case_unresolved_1', f'{n}_case_unresolved_2', f'{n}_main_lemma')}

That ${w}$ provably halts follows from the goal being provable, which we may assume by Löb's theorem.

{s(f'{n}_induction')}

The step puts the lemmas together: if the goal is provable, it is true.
The lemmas are above the line as they are, not boxdotted, and $F$ and $G$ are left as letters.
With either spelled out the decider times out.

{rule(lemmas, f'□{goal} → {goal}', ab)}
'''

db_ab = triggers('W')
db_names = {'game': r'\mathrm{Game}_{DB}', 'unfolded': r'\mathrm{Unfolded}_{DB}'}
db = lambda *labels: show_all(labels, db_ab, db_names)

readme = rf'''
Two tribes of simultaneous search FairBots, each with its own signal for cooperation, and a bot that cooperates with both and defects on DefectBot.
This is the situation from [the Against Modal Agents post](https://github.com/transhumanist-atom-understander/against-modal-agents), where no modal agent can cooperate with both tribes, redone with the FairBots of [the simultaneous search post](https://github.com/transhumanist-atom-understander/fairbot-simultaneous-search).

Theorems checked in [the decider](https://github.com/transhumanist-atom-understander/decide-provability) for $\mathrm{{R}}^-$.
To run it yourself, clone the decider, set its directory as the environment variable `DECIDE_PROVABILITY`, then `uv sync` this repo and `sh run.sh`.
`uv run statements.py` prints each theorem as the decider takes it, in full.

## Notation

Actions are 1, 2 and 3.
A FairBot of tribe 1 cooperates by playing 1 and defects by playing 3; one of tribe 2 cooperates by playing 2 and defects by playing 3.
DefectBot always plays 3.

$X_1$ means X plays 1 against the opponent at hand, and so on.

$\Gamma \vdash A$ means that $\boxdot(\bigwedge \Gamma) \rightarrow A$ is a theorem of $\mathrm{{R}}^-$, checked in the decider.
Premises above a line and a conclusion below mean the same, with the premises written out.

## The bot

Against an opponent $W$, X runs two subagents at once.
$\Omega$ is a FairBot of tribe 1, which returns 1 or 3.
$\mathrm{{T}}$ is a FairBot of tribe 2, which returns 2 or 3.
Their triggers are about X's actions, not their own: it is X that the opponent plays.

The cooperation triggers are $\Box\Box W_1$ and $\Box\Box W_2$, and the defection triggers are

{math(r'\begin{aligned} d_\Omega &= ' + tex(st.defect_on('W', 'X', [2,3])) + r' \\ d_\mathrm{T} &= ' + tex(st.defect_on('W', 'X', [1,3])) + r' \end{aligned}')}

X plays 1 if $\Omega$ returns 1, and $\mathrm{{T}}$ has returned 3 or hasn't yet found its cooperation trigger.
It plays 2 if $\mathrm{{T}}$ returns 2, and $\Omega$ has returned 3 or hasn't yet found its cooperation trigger.
It plays 3 if both return 3.

{lines(st.x_bot('W'), db_ab)}

With the subagents unfolded:

{lines(st.x_unfolded('W'), db_ab)}

Results:

* X vs tribe 1 FairBot: $\mathrm{{PA}}+2$ proves both play 1
* X vs tribe 2 FairBot: $\mathrm{{PA}}+2$ proves both play 2
* X vs DefectBot: $\mathrm{{PA}}+3$ proves X plays 3

One more consistency assumption than FairBot needs in each case.
Against a tribe 1 FairBot, $\Box\Box Y_2$ is provable if $\mathrm{{PA}}+1$ is inconsistent, so there X can't tell the tribes apart.
What makes it work is that $\mathrm{{T}}$ returns 3: the FairBot's "play 1 or 3" is proved before X's, unless X provably plays 1 or 3 anyway.

The decider times out on each result stated outright, so each is split into lemmas.
It is much slower with the subagents defined than with them unfolded: lemmas that take a tenth of a second and two seconds unfolded take five and over thirty with $\Omega$ and $\mathrm{{T}}$.
So the first lemmas of each game unfold them, and the slow lemmas start from the unfolded definition.

## X vs DefectBot

$\mathrm{{Game}}_{{DB}}$ is the definition of X, and $W_3 \land \lnot W_1 \land \lnot W_2$.
$\mathrm{{Unfolded}}_{{DB}}$ is the same with the unfolded definition, which follows:

{db('db_unfold_1', 'db_unfold_2', 'db_unfold_3')}

With two consistency assumptions X doesn't play 1 or 2, and plays 3 if both defection triggers are provable.

{db('db_reduced')}

With three, they are, so X plays 3.

{db('db_trigger_1', 'db_trigger_2', 'vs_db')}

I don't know whether two assumptions are enough here.
{tribe('y', 'Y', 1, 2, [st.y_coop, st.y_defect])}{tribe('z', 'Z', 2, 1, [st.z_coop, st.z_defect])}
## Löb's theorem

Each step is "the lemmas, and the goal is provable, so the goal".
With $\pi$ for the boxdotted premises of a game, which are provable if true and give the lemmas, and $g$ for its goal, the goal follows:

{math(tex(by_label['loeb'][3]))}

So $\mathrm{{PA}}+2$ proves X and a FairBot of either tribe cooperate, in that tribe's signal.
'''

print(readme)
