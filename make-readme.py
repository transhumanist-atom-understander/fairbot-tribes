import csv
from statements import x_bot

theorems = {}
with open('theorems.csv') as f:
    reader = csv.reader(f)
    for row in reader:
        theorems[row[0]] = row[1]

def block(*labels):
    sentences = '\n'.join(theorems[label] for label in labels)
    return f'```\n{sentences}\n```'

def tribe(n, w, me, other):
    return rf'''
### X vs a FairBot of tribe {me}

Writing ${w}$ for the FairBot, "the other sub-search" for X's tribe-{other} sub-search, and "resolved" for "its defection trigger is found before its cooperation trigger".

If the other sub-search has resolved, X is a FairBot of tribe {me}, with "defect" meaning "play {other} or 3".
The FairBot is one unconditionally, given that it never plays {other}.

{block(f'{n}_x_is_fairbot', f'{n}_w_is_fairbot')}

FairBot vs FairBot, from those two premises alone, as in the FairBot post: persistence, the main lemma, and cooperation in $\mathrm{{PA}}+1$.

{block(f'{n}_fb_persistence_1', f'{n}_fb_persistence_2', f'{n}_fb_main_lemma', f'{n}_fb_vs_fb')}

Lemmas about the real game.
If $\mathrm{{PA}}+1$ is inconsistent the FairBot halts, if $\mathrm{{PA}}$ is consistent X doesn't play 3, and X's cooperation is provable if true.

{block(f'{n}_halts', f'{n}_never_3', f'{n}_x_persistence')}

Now two cases, assuming two consistency statements.
If the FairBot provably halts and X is not provably playing {me} or 3, the other sub-search has resolved, now and provably.

{block(f'{n}_case_resolved')}

Otherwise X provably plays {me} or 3, and then X provably provably plays {me}, so the FairBot provably provably plays {me}, so both play {me}.

{block(f'{n}_case_unresolved_1', f'{n}_case_unresolved_2', f'{n}_main_lemma')}

That the FairBot provably halts follows from the goal being provable, which we may assume by Löb's theorem.

{block(f'{n}_induction')}

The step puts these together: if the goal is provable, it is true.
Here $R$ stands for "the other sub-search has resolved", and $F$ and $G$ for the two FairBot premises: with them spelled out the decider times out, and a theorem stays a theorem under substitution.
The lemmas are not boxed here, for the same reason; each is a theorem given the boxdotted premises of the game, so their conjunction is too.

{block(f'{n}_step')}
'''

readme = rf'''
Two tribes of simultaneous search FairBots, each with its own signal for cooperation, and a bot that cooperates with both and defects on DefectBot.
This is the situation from [the Against Modal Agents post](https://github.com/transhumanist-atom-understander/against-modal-agents), where no modal agent can cooperate with both tribes, redone with the FairBots of [the simultaneous search post](https://github.com/transhumanist-atom-understander/fairbot-simultaneous-search).

Theorems checked in [the decider](https://github.com/transhumanist-atom-understander/decide-provability) for $\mathrm{{R}}^-$.
To run it yourself, clone the decider, set its directory as the environment variable `DECIDE_PROVABILITY`, then `uv sync` this repo and `sh run.sh`.

## The game

Actions are 1, 2 and 3.
A FairBot of tribe 1 cooperates by playing 1 and defects by playing 3; one of tribe 2 cooperates by playing 2 and defects by playing 3.
DefectBot always plays 3.
$X_1$ means X plays 1 against the opponent at hand, and so on.

The tribe 1 FairBot $Y$ treats anything but 1 as defection:

* "I should cooperate" is $\Box\Box X_1$
* "I should defect" is $\Box(\Box(X_2 \lor X_3) \prec \Box(Y_2 \lor Y_3))$

The tribe 2 FairBot $Z$ is the same with 1 and 2 swapped.

## The bot

Against an opponent $W$, X searches for four proofs at once, the triggers of a tribe 1 FairBot and those of a tribe 2 FairBot:

* $c_1 = \Box\Box W_1$
* $d_1 = \Box(\Box(W_2 \lor W_3) \prec \Box(X_2 \lor X_3))$
* $c_2 = \Box\Box W_2$
* $d_2 = \Box(\Box(W_1 \lor W_3) \prec \Box(X_1 \lor X_3))$

Each pair is a sub-search, which resolves to cooperation if $c_i$ is found first and to defection if $d_i$ is.
X plays 1 if sub-search 1 is the first to resolve to cooperation, 2 if sub-search 2 is, and 3 if both resolve to defection:

```
{chr(10).join(x_bot('W'))}
```

Results:

* X vs tribe 1 FairBot: $\mathrm{{PA}}+2$ proves both play 1
* X vs tribe 2 FairBot: $\mathrm{{PA}}+2$ proves both play 2
* X vs DefectBot: $\mathrm{{PA}}+3$ proves X plays 3

One more consistency assumption than FairBot needs in each case.
Against a tribe 1 FairBot, $\Box\Box Y_2$ is provable if $\mathrm{{PA}}+1$ is inconsistent, so there X can't tell the tribes apart.
What makes it work is that X's other sub-search resolves to defection: the FairBot's "play 1 or 3" is proved before X's, unless X provably plays 1 or 3 anyway.

The decider times out on each result stated outright, so each is split into lemmas.

## X vs DefectBot

With two consistency assumptions X doesn't play 1 or 2, and plays 3 if both defection triggers are provable.
With three, they are.

{block('db_reduced', 'db_trigger_1', 'db_trigger_2', 'vs_db')}

I don't know whether two assumptions are enough here.
{tribe('y', 'Y', 1, 2)}{tribe('z', 'Z', 2, 1)}
## Löb's theorem

Each step is "premises, and the goal is provable, so the goal".
With $\pi$ for the boxdotted premises of a game, which are provable if true, and $g$ for its goal, the goal follows:

{block('loeb')}

So $\mathrm{{PA}}+2$ proves X and a FairBot of either tribe cooperate, in that tribe's signal.
'''

print(readme)
