# A bot that cooperates with two tribes of FairBot


Two tribes of simultaneous search FairBots, each with its own signal for cooperation, and a bot that cooperates with both and defects on DefectBot.
This is the situation from [the Against Modal Agents post](https://github.com/transhumanist-atom-understander/against-modal-agents), where no modal agent can cooperate with both tribes, redone with the FairBots of [the simultaneous search post](https://github.com/transhumanist-atom-understander/fairbot-simultaneous-search).

[The canonicalized bot](canonicalized.md) is another bot for the same game, with nothing but triggers: three sentences, one for each action, and the first one proved decides.

This README is made from `README.qmd`, a notebook.
Every `assert` below was checked in [the decider](https://github.com/transhumanist-atom-understander/decide-provability) for $\mathrm{R}^-$ when the notebook was rendered.
To render it yourself, clone the decider, set its directory as the environment variable `DECIDE_PROVABILITY`, then `uv sync` this repo and `uv run quarto render README.qmd`.

``` python
import os
from rtableau import Decider

decider = Decider(os.environ['DECIDE_PROVABILITY'], timeout=10)
```

## Chains of lemmas

The decider times out on each result stated outright, so each is proved by a chain of lemmas.

A lemma is a pair: a list of premises, and a conclusion.
It holds if the conclusion follows from the premises, where the premises are boxdotted, that is, true and provable.

A chain is a list of lemmas.
`decider.proved` takes the premises of a game, a result, and a chain, and checks three things.
Each premise of each lemma is a premise of the game, or the conclusion of an earlier lemma.
Each lemma holds, in the decider.
The last conclusion is the result.

Each section below starts an empty chain, adds lemmas to it, and checks it at the end.

## The game

Actions are 1, 2 and 3.
A FairBot of tribe 1 cooperates by playing 1 and defects by playing 3.
A FairBot of tribe 2 cooperates by playing 2 and defects by playing 3.
DefectBot always plays 3.

`X₁` means X plays 1 against the opponent at hand, and so on.

Y is a FairBot of tribe 1.
It searches for proofs of two sentences at once: `cY`, its cooperation trigger, and `dY`, its defection trigger.
So `□cY ≼ □dY` says that a proof of `cY` is found, and no proof of `dY` before it.
To Y, anything but 1 is defection.

``` python
cY = '□X₁'
dY = '(□(X₂ ∨ X₃) ≺ □(Y₂ ∨ Y₃))'

tribe1 = [f'Y₁ ↔ □{cY} ≼ □{dY}',
          f'Y₃ ↔ □{dY} ≺ □{cY}',
          '¬Y₂']
```

Z is a FairBot of tribe 2, the same with 1 and 2 swapped.

``` python
cZ = '□X₂'
dZ = '(□(X₁ ∨ X₃) ≺ □(Z₁ ∨ Z₃))'

tribe2 = [f'Z₂ ↔ □{cZ} ≼ □{dZ}',
          f'Z₃ ↔ □{dZ} ≺ □{cZ}',
          '¬Z₁']
```

Δ is DefectBot.

``` python
defectbot = ['Δ₃', '¬Δ₁', '¬Δ₂']
```

## The bot

Against an opponent W, X searches for proofs of four sentences at once.
`c1` and `d1` are the triggers a tribe 1 FairBot would use against W, and `c2` and `d2` those a tribe 2 FairBot would use.

``` python
def triggers(W):
    c1 = f'□{W}₁'
    d1 = f'(□({W}₂ ∨ {W}₃) ≺ □(X₂ ∨ X₃))'
    c2 = f'□{W}₂'
    d2 = f'(□({W}₁ ∨ {W}₃) ≺ □(X₁ ∨ X₃))'
    return c1, d1, c2, d2
```

`□c1 ≼ □d1` is what it takes for a tribe 1 FairBot to cooperate, and `□c2 ≼ □d2` for a tribe 2 FairBot.
X plays 1 if the first holds, unless the second holds and got there first.
It plays 2 the other way round.
It plays 3 if both defection triggers come before their cooperation triggers.

``` python
def x_bot(W):
    c1, d1, c2, d2 = triggers(W)
    return [f'X₁ ↔ (□{c1} ≼ □{d1}) ∧ (□{c2} ≼ □{d2} → □{c1} ≼ □{c2})',
            f'X₂ ↔ (□{c2} ≼ □{d2}) ∧ (□{c1} ≼ □{d1} → □{c2} ≺ □{c1})',
            f'X₃ ↔ (□{d1} ≺ □{c1}) ∧ (□{d2} ≺ □{c2})']
```

The logic doesn’t know that two proofs are never found together, so one of the comparisons between `c1` and `c2` is strict.
That way X plays at most one action.

``` python
exclusive = '¬(X₁ ∧ X₂) ∧ ¬(X₁ ∧ X₃) ∧ ¬(X₂ ∧ X₃)'
assert decider.follows(x_bot('W'), exclusive)
```

The first two lines say the same without the conditionals.
One lemma below is easier for the decider that way.

``` python
def x_unconditional(W):
    c1, d1, c2, d2 = triggers(W)
    return [f'X₁ ↔ (□{c1} ≼ □{d1}) ∧ ((□{d2} ≺ □{c2}) ∨ (□{c1} ≼ □{c2}))',
            f'X₂ ↔ (□{c2} ≼ □{d2}) ∧ ((□{d1} ≺ □{c1}) ∨ (□{c2} ≺ □{c1}))']

for line in x_unconditional('W'):
    assert decider.follows(x_bot('W'), line)
```

Results:

- X vs a tribe 1 FairBot: $\mathrm{PA}+2$ proves both play 1
- X vs a tribe 2 FairBot: $\mathrm{PA}+2$ proves both play 2
- X vs DefectBot: $\mathrm{PA}+2$ proves X plays 3

$\mathrm{PA}+n$ is Peano arithmetic with $n$ consistency assumptions.
That $\mathrm{PA}+2$ proves a sentence `A` is written `¬□□⊥ → A`.
Against DefectBot that is what FairBot needs, and against a FairBot it is one more than FairBot needs.
Against a tribe 1 FairBot, `□□Y₂` is provable if $\mathrm{PA}+1$ is inconsistent, so there X can’t tell the tribes apart.

## X vs DefectBot

``` python
c1, d1, c2, d2 = triggers('Δ')
x = x_bot('Δ')
game = x + defectbot

vs_defectbot = '¬□□⊥ → X₃'

chain = []
```

With two consistency assumptions X doesn’t play 1 or 2, and plays 3 if both defection triggers are provable.

``` python
reduced = f'¬□□⊥ → ¬X₁ ∧ ¬X₂ ∧ (X₃ ↔ □{d1} ∧ □{d2})'
chain.append((game, reduced))
```

X plays at most one action.

``` python
chain.append((x, exclusive))
```

What is left is to show that both triggers are provable, `d1` first.

Suppose `d1` isn’t provable.
`d1` says that “Δ plays 2 or 3” is proved before “X plays 2 or 3”, and the first of those is proved.
So the second is proved too, and no later.

``` python
x_2_or_3 = '□(X₂ ∨ X₃)'
x_1_or_3 = '□(X₁ ∨ X₃)'

late = f'{x_2_or_3} ≼ □(Δ₂ ∨ Δ₃)'
not_d1 = f'¬□{d1} → {late}'
chain.append((['Δ₃'], not_d1))
```

If so, and $\mathrm{PA}$ is consistent, X doesn’t play 3.

``` python
not_3 = f'¬□⊥ ∧ {late} → ¬X₃'
chain.append((game, not_3))
```

But X provably plays 2 or 3.
So if $\mathrm{PA}+1$ is consistent, it is consistent that X plays 2.

``` python
maybe_2 = f'¬□□⊥ ∧ {late} → ¬□¬X₂'
chain.append(([not_3], maybe_2))
```

Then X doesn’t provably play 1 or 3.

``` python
not_1_or_3 = f'¬□□⊥ ∧ {late} → ¬{x_1_or_3}'
chain.append(([not_3, exclusive], not_1_or_3))
```

That makes `d2` provable, since “Δ plays 1 or 3” is proved.

``` python
then_d2 = f'¬{x_1_or_3} → □{d2}'
chain.append((['Δ₃'], then_d2))
```

With two consistency assumptions `c2` is not provable, so `d2` comes first, and X provably doesn’t play 2.

``` python
d2_no_2 = f'¬□□⊥ ∧ □{d2} → □¬X₂'
chain.append((game, d2_no_2))

never_2 = f'¬□□⊥ ∧ ¬{x_1_or_3} → □¬X₂'
chain.append(([then_d2, d2_no_2], never_2))
```

That is a contradiction.

``` python
not_late = f'¬□□⊥ → ¬({late})'
chain.append(([maybe_2, not_1_or_3, never_2], not_late))
```

So `d1` is provable.

``` python
d1_found = f'¬□□⊥ → □{d1}'
chain.append(([not_d1, not_late], d1_found))
```

Now the same for `d2`.
Suppose it isn’t provable.
`d2` says that “Δ plays 1 or 3” is proved before “X plays 1 or 3”, and the first of those is proved.
So the second is proved too, and no later.

``` python
late = f'{x_1_or_3} ≼ □(Δ₁ ∨ Δ₃)'
not_d2 = f'¬□{d2} → {late}'
chain.append((['Δ₃'], not_d2))
```

If so, and $\mathrm{PA}$ is consistent, X doesn’t play 3.

``` python
not_3 = f'¬□⊥ ∧ {late} → ¬X₃'
chain.append((game, not_3))
```

But X provably plays 1 or 3.
So if $\mathrm{PA}+1$ is consistent, it is consistent that X plays 1.

``` python
maybe_1 = f'¬□□⊥ ∧ {late} → ¬□¬X₁'
chain.append(([not_3], maybe_1))
```

Then X doesn’t provably play 2 or 3.

``` python
not_2_or_3 = f'¬□□⊥ ∧ {late} → ¬{x_2_or_3}'
chain.append(([not_3, exclusive], not_2_or_3))
```

That makes `d1` provable, since “Δ plays 2 or 3” is proved.

``` python
then_d1 = f'¬{x_2_or_3} → □{d1}'
chain.append((['Δ₃'], then_d1))
```

With two consistency assumptions `c1` is not provable, so `d1` comes first, and X provably doesn’t play 1.

``` python
d1_no_1 = f'¬□□⊥ ∧ □{d1} → □¬X₁'
chain.append((game, d1_no_1))

never_1 = f'¬□□⊥ ∧ ¬{x_2_or_3} → □¬X₁'
chain.append(([then_d1, d1_no_1], never_1))
```

That is a contradiction.

``` python
not_late = f'¬□□⊥ → ¬({late})'
chain.append(([maybe_1, not_2_or_3, never_1], not_late))
```

So `d2` is provable.

``` python
d2_found = f'¬□□⊥ → □{d2}'
chain.append(([not_d2, not_late], d2_found))
```

So X plays 3.

``` python
chain.append(([reduced, d1_found, d2_found], vs_defectbot))

assert decider.proved(game, vs_defectbot, chain)
```

## X vs a FairBot of tribe 1

``` python
c1, d1, c2, d2 = triggers('Y')
x = x_bot('Y')
game = x + tribe1

both = 'X₁ ∧ Y₁'
vs_tribe1 = f'¬□□⊥ → {both}'

chain = []
```

### When X is a FairBot

If `d2` is found before `c2`, the tribe 2 half of X is out of the way, and X is a FairBot of tribe 1.
To it, playing 2 or 3 is defection.

``` python
d2_first = f'□{d2} ≺ □{c2}'
x_is_fairbot = f'(X₁ ↔ □{c1} ≼ □{d1}) ∧ ((X₂ ∨ X₃) ↔ □{d1} ≺ □{c1})'
if_d2_first = f'{d2_first} → {x_is_fairbot}'
chain.append((x, if_d2_first))
```

Y is one, given that it never plays 2.

``` python
y_is_fairbot = f'(Y₁ ↔ □{cY} ≼ □{dY}) ∧ ((Y₂ ∨ Y₃) ↔ □{dY} ≺ □{cY})'
chain.append((tribe1, y_is_fairbot))
```

### Cooperation is provable if true

For X, that is easier for the decider without the conditional in X’s definition.
A comparison that holds is provable.

``` python
x_plays_1 = x_unconditional('Y')[0]
chain.append((x, x_plays_1))

x_persists = 'X₁ → □X₁'
chain.append(([x_plays_1], x_persists))
```

For Y it is immediate.

``` python
y_persists = 'Y₁ → □Y₁'
chain.append((tribe1, y_persists))
```

### FairBot vs FairBot

If `d2` is found before `c2`, it is FairBot vs FairBot, as in the simultaneous search post.
There is the main lemma.

``` python
fairbot_lemma = f'{d2_first} ∧ □□X₁ ∧ □□Y₁ ∧ ¬□⊥ → {both}'
chain.append(([if_d2_first, y_is_fairbot], fairbot_lemma))
```

From that, they cooperate in $\mathrm{PA}+1$.

``` python
fairbots_cooperate = f'{d2_first} ∧ ¬□⊥ → {both}'
```

The decider times out on this as one lemma, so it is spelled out, by Löb’s theorem.
Suppose it is provable that they cooperate.
`d2` found before `c2` is a comparison, so it is provable if it holds.
Then it is provable that if $\mathrm{PA}$ is consistent, both play 1.

``` python
stays = f'{d2_first} → □({d2_first})'
chain.append(([], stays))

below = f'□({fairbots_cooperate}) ∧ {d2_first} → □(¬□⊥ → {both})'
chain.append(([stays], below))
```

Then both provably provably play 1.
If $\mathrm{PA}$ is inconsistent, everything is provable.
If it is consistent, both play 1, and provably.

``` python
twice = f'□(¬□⊥ → {both}) → □□X₁ ∧ □□Y₁'
chain.append(([x_persists, y_persists], twice))
```

So by the main lemma, they cooperate.

``` python
fairbot_step = f'□({fairbots_cooperate}) → ({fairbots_cooperate})'
chain.append(([below, twice, fairbot_lemma], fairbot_step))
```

What follows from its own provability is true.

``` python
chain.append(([fairbot_step], fairbots_cooperate))
```

### Lemmas about the real game

If $\mathrm{PA}+1$ is inconsistent, Y halts.

``` python
halts = '□□⊥ → Y₁ ∨ Y₃'
chain.append((game, halts))
```

If $\mathrm{PA}$ is consistent, X doesn’t play 3.

``` python
never_3 = '¬□⊥ → ¬X₃'
chain.append((game, never_3))
```

X plays at most one action.

``` python
chain.append((x, exclusive))
```

### Two cases

Assume two consistency statements, and that Y provably halts.
Either `d2` is provable or it isn’t.

If it is, it is found before `c2`, which isn’t provable.

``` python
gave_up = f'¬□□⊥ ∧ □{d2} → {d2_first}'
chain.append((['¬Y₂'], gave_up))
```

Then X is a FairBot, and they cooperate.

``` python
first_case = f'¬□□⊥ ∧ □{d2} → {both}'
chain.append(([gave_up, fairbots_cooperate], first_case))
```

`d2` says that “Y plays 1 or 3” is proved before “X plays 1 or 3”.
The first of those is proved, because Y provably halts.
If `d2` isn’t provable, the second is proved too, and no later.

``` python
y_halts = '□(Y₁ ∨ Y₃)'
x_1_or_3 = '□(X₁ ∨ X₃)'

not_gave_up = f'{y_halts} ∧ ¬□{d2} → {x_1_or_3}'
chain.append(([], not_gave_up))
```

X doesn’t play 3, so it provably provably plays 1.
That is, `cY` is provable.

``` python
then_cY = f'¬□□⊥ ∧ {x_1_or_3} → □{cY}'
chain.append(([never_3, x_persists], then_cY))
```

Then `dY` isn’t provable.
It says that “X plays 2 or 3” is proved, and that can’t be provable when X provably provably plays 1.

``` python
not_dY = f'¬□□⊥ ∧ □{cY} → ¬□{dY}'
chain.append(([exclusive], not_dY))
```

With `cY` provable and `dY` not, Y plays 1, and provably plays 1.

``` python
y_plays_1 = f'□{cY} ∧ ¬□{dY} → ⊡Y₁'
chain.append((tribe1, y_plays_1))
```

So `c1` is provable.

``` python
then_c1 = f'¬□□⊥ ∧ □{cY} → □{c1}'
chain.append(([not_dY, y_plays_1], then_c1))
```

With `cY` and `c1` both provable, both play 1.

``` python
main_lemma = f'□{cY} ∧ □{c1} ∧ ¬□□⊥ → {both}'
chain.append((game, main_lemma))
```

Putting the second case together, first from where X provably plays 1 or 3.

``` python
if_1_or_3 = f'¬□□⊥ ∧ {x_1_or_3} → {both}'
chain.append(([then_cY, then_c1, main_lemma], if_1_or_3))

second_case = f'¬□□⊥ ∧ {y_halts} ∧ ¬□{d2} → {both}'
chain.append(([not_gave_up, if_1_or_3], second_case))
```

Either way, if Y provably halts, the result holds.

``` python
if_y_halts = f'{y_halts} → ({vs_tribe1})'
chain.append(([first_case, second_case], if_y_halts))
```

### Löb’s theorem

Y provably halts if the result is provable.
Where $\mathrm{PA}+1$ is consistent both play 1, and where it isn’t Y halts.

``` python
induction = f'□({vs_tribe1}) → {y_halts}'
chain.append(([halts], induction))
```

So if the result is provable, it is true.

``` python
step = f'□({vs_tribe1}) → ({vs_tribe1})'
chain.append(([induction, if_y_halts], step))
```

What follows from its own provability is true.

``` python
chain.append(([step], vs_tribe1))

assert decider.proved(game, vs_tribe1, chain)
```

So $\mathrm{PA}+2$ proves X and Y both play 1.

## X vs a FairBot of tribe 2

The same argument as against tribe 1, written out again with 1 and 2 the other way round, and Z for Y.

``` python
c1, d1, c2, d2 = triggers('Z')
x = x_bot('Z')
game = x + tribe2

both = 'X₂ ∧ Z₂'
vs_tribe2 = f'¬□□⊥ → {both}'

chain = []
```

### When X is a FairBot

If `d1` is found before `c1`, the tribe 1 half of X is out of the way, and X is a FairBot of tribe 2.
To it, playing 1 or 3 is defection.

``` python
d1_first = f'□{d1} ≺ □{c1}'
x_is_fairbot = f'(X₂ ↔ □{c2} ≼ □{d2}) ∧ ((X₁ ∨ X₃) ↔ □{d2} ≺ □{c2})'
if_d1_first = f'{d1_first} → {x_is_fairbot}'
chain.append((x, if_d1_first))
```

Z is one, given that it never plays 1.

``` python
z_is_fairbot = f'(Z₂ ↔ □{cZ} ≼ □{dZ}) ∧ ((Z₁ ∨ Z₃) ↔ □{dZ} ≺ □{cZ})'
chain.append((tribe2, z_is_fairbot))
```

### Cooperation is provable if true

For X, that is easier for the decider without the conditional in X’s definition.
A comparison that holds is provable.

``` python
x_plays_2 = x_unconditional('Z')[1]
chain.append((x, x_plays_2))

x_persists = 'X₂ → □X₂'
chain.append(([x_plays_2], x_persists))
```

For Z it is immediate.

``` python
z_persists = 'Z₂ → □Z₂'
chain.append((tribe2, z_persists))
```

### FairBot vs FairBot

If `d1` is found before `c1`, it is FairBot vs FairBot, as before.
There is the main lemma.

``` python
fairbot_lemma = f'{d1_first} ∧ □□X₂ ∧ □□Z₂ ∧ ¬□⊥ → {both}'
chain.append(([if_d1_first, z_is_fairbot], fairbot_lemma))
```

From that, they cooperate in $\mathrm{PA}+1$.

``` python
fairbots_cooperate = f'{d1_first} ∧ ¬□⊥ → {both}'
```

The decider times out on this as one lemma, so it is spelled out, by Löb’s theorem.
Suppose it is provable that they cooperate.
`d1` found before `c1` is a comparison, so it is provable if it holds.
Then it is provable that if $\mathrm{PA}$ is consistent, both play 2.

``` python
stays = f'{d1_first} → □({d1_first})'
chain.append(([], stays))

below = f'□({fairbots_cooperate}) ∧ {d1_first} → □(¬□⊥ → {both})'
chain.append(([stays], below))
```

Then both provably provably play 2.
If $\mathrm{PA}$ is inconsistent, everything is provable.
If it is consistent, both play 2, and provably.

``` python
twice = f'□(¬□⊥ → {both}) → □□X₂ ∧ □□Z₂'
chain.append(([x_persists, z_persists], twice))
```

So by the main lemma, they cooperate.

``` python
fairbot_step = f'□({fairbots_cooperate}) → ({fairbots_cooperate})'
chain.append(([below, twice, fairbot_lemma], fairbot_step))
```

What follows from its own provability is true.

``` python
chain.append(([fairbot_step], fairbots_cooperate))
```

### Lemmas about the real game

If $\mathrm{PA}+1$ is inconsistent, Z halts.

``` python
halts = '□□⊥ → Z₂ ∨ Z₃'
chain.append((game, halts))
```

If $\mathrm{PA}$ is consistent, X doesn’t play 3.

``` python
never_3 = '¬□⊥ → ¬X₃'
chain.append((game, never_3))
```

X plays at most one action.

``` python
chain.append((x, exclusive))
```

### Two cases

Assume two consistency statements, and that Z provably halts.
Either `d1` is provable or it isn’t.

If it is, it is found before `c1`, which isn’t provable.

``` python
gave_up = f'¬□□⊥ ∧ □{d1} → {d1_first}'
chain.append((['¬Z₁'], gave_up))
```

Then X is a FairBot, and they cooperate.

``` python
first_case = f'¬□□⊥ ∧ □{d1} → {both}'
chain.append(([gave_up, fairbots_cooperate], first_case))
```

`d1` says that “Z plays 2 or 3” is proved before “X plays 2 or 3”.
The first of those is proved, because Z provably halts.
If `d1` isn’t provable, the second is proved too, and no later.

``` python
z_halts = '□(Z₂ ∨ Z₃)'
x_2_or_3 = '□(X₂ ∨ X₃)'

not_gave_up = f'{z_halts} ∧ ¬□{d1} → {x_2_or_3}'
chain.append(([], not_gave_up))
```

X doesn’t play 3, so it provably provably plays 2.
That is, `cZ` is provable.

``` python
then_cZ = f'¬□□⊥ ∧ {x_2_or_3} → □{cZ}'
chain.append(([never_3, x_persists], then_cZ))
```

Then `dZ` isn’t provable.
It says that “X plays 1 or 3” is proved, and that can’t be provable when X provably provably plays 2.

``` python
not_dZ = f'¬□□⊥ ∧ □{cZ} → ¬□{dZ}'
chain.append(([exclusive], not_dZ))
```

With `cZ` provable and `dZ` not, Z plays 2, and provably plays 2.

``` python
z_plays_2 = f'□{cZ} ∧ ¬□{dZ} → ⊡Z₂'
chain.append((tribe2, z_plays_2))
```

So `c2` is provable.

``` python
then_c2 = f'¬□□⊥ ∧ □{cZ} → □{c2}'
chain.append(([not_dZ, z_plays_2], then_c2))
```

With `cZ` and `c2` both provable, both play 2.

``` python
main_lemma = f'□{cZ} ∧ □{c2} ∧ ¬□□⊥ → {both}'
chain.append((game, main_lemma))
```

Putting the second case together, first from where X provably plays 2 or 3.

``` python
if_2_or_3 = f'¬□□⊥ ∧ {x_2_or_3} → {both}'
chain.append(([then_cZ, then_c2, main_lemma], if_2_or_3))

second_case = f'¬□□⊥ ∧ {z_halts} ∧ ¬□{d1} → {both}'
chain.append(([not_gave_up, if_2_or_3], second_case))
```

Either way, if Z provably halts, the result holds.

``` python
if_z_halts = f'{z_halts} → ({vs_tribe2})'
chain.append(([first_case, second_case], if_z_halts))
```

### Löb’s theorem

Z provably halts if the result is provable.
Where $\mathrm{PA}+1$ is consistent both play 2, and where it isn’t Z halts.

``` python
induction = f'□({vs_tribe2}) → {z_halts}'
chain.append(([halts], induction))
```

So if the result is provable, it is true.

``` python
step = f'□({vs_tribe2}) → ({vs_tribe2})'
chain.append(([induction, if_z_halts], step))
```

What follows from its own provability is true.

``` python
chain.append(([step], vs_tribe2))

assert decider.proved(game, vs_tribe2, chain)
```

So $\mathrm{PA}+2$ proves X and Z both play 2.
