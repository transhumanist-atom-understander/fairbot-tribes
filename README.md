# A bot that cooperates with two tribes of FairBot


Two tribes of simultaneous search FairBots, each with its own signal for cooperation, and a bot that cooperates with both and defects on DefectBot.
This is the situation from [the Against Modal Agents post](https://github.com/transhumanist-atom-understander/against-modal-agents), where no modal agent can cooperate with both tribes, redone with the FairBots of [the simultaneous search post](https://github.com/transhumanist-atom-understander/fairbot-simultaneous-search).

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

Against an opponent W, `c1` and `d1` are the triggers a tribe 1 FairBot would use against W, and `c2` and `d2` those a tribe 2 FairBot would use.
X doesn’t search for them.
Its triggers are about the searches for them.

`t1` says that a tribe 1 FairBot’s search comes out as cooperation: a proof of `c1` is found, and no proof of `d1` before it.
`t2` says the same of a tribe 2 FairBot.
`t3` is both defection triggers together.

``` python
def triggers(W):
    c1 = f'□{W}₁'
    d1 = f'(□({W}₂ ∨ {W}₃) ≺ □(X₂ ∨ X₃))'
    c2 = f'□{W}₂'
    d2 = f'(□({W}₁ ∨ {W}₃) ≺ □(X₁ ∨ X₃))'
    t1 = f'(□{c1} ≼ □{d1})'
    t2 = f'(□{c2} ≼ □{d2})'
    t3 = f'({d1} ∧ {d2})'
    return c1, d1, c2, d2, t1, t2, t3
```

X plays 1 if it finds a proof of `t1` first, 2 if `t2`, and 3 if `t3`.

``` python
def x_bot(W):
    c1, d1, c2, d2, t1, t2, t3 = triggers(W)
    return [f'X₁ ↔ (□{t1} ≼ □{t2}) ∧ (□{t1} ≼ □{t3})',
            f'X₂ ↔ (□{t2} ≺ □{t1}) ∧ (□{t2} ≼ □{t3})',
            f'X₃ ↔ (□{t3} ≺ □{t1}) ∧ (□{t3} ≺ □{t2})']
```

The logic doesn’t know that two proofs are never found together, so ties go to 1, then 2.
That way X plays at most one action.

``` python
exclusive = '¬(X₁ ∧ X₂) ∧ ¬(X₁ ∧ X₃) ∧ ¬(X₂ ∧ X₃)'
assert decider.follows(x_bot('W'), exclusive)
```

Why the triggers are comparisons: with `c1`, `c2` and `t3` as the three triggers, none of the results against the tribes is a theorem.
If $\mathrm{PA}+1$ is inconsistent `c1` and `c2` are both provable, in either order, so a FairBot of tribe 2 can’t prove that X plays 2.
With `t1` as the trigger, a proof of `d1` found before one of `c1` makes `t1` false, provably.
So `t1` isn’t proved after that, unless $\mathrm{PA}$ is inconsistent.

Results:

- X vs a tribe 1 FairBot: $\mathrm{PA}+2$ proves both play 1
- X vs a tribe 2 FairBot: $\mathrm{PA}+2$ proves both play 2
- X vs DefectBot: $\mathrm{PA}+2$ proves X plays 3

$\mathrm{PA}+n$ is Peano arithmetic with $n$ consistency assumptions.
That $\mathrm{PA}+2$ proves a sentence `A` is written `¬□□⊥ → A`.
Against DefectBot that is what FairBot needs, and against a FairBot it is one more than FairBot needs.

## X vs DefectBot

``` python
c1, d1, c2, d2, t1, t2, t3 = triggers('Δ')
x = x_bot('Δ')
game = x + defectbot

vs_defectbot = '¬□□⊥ → X₃'

chain = []
```

X plays at most one action.

``` python
chain.append((x, exclusive))
```

If `t3` is provable and X plays neither 1 nor 2, it plays 3.

``` python
plays_3 = f'□{t3} ∧ ¬X₁ ∧ ¬X₂ → X₃'
chain.append((x, plays_3))
```

With two consistency assumptions X plays neither.

``` python
neither = '¬□□⊥ → ¬X₁ ∧ ¬X₂'
chain.append((game, neither))
```

What is left is to show that `d1` and `d2` are provable.

Suppose `d1` isn’t provable.
`d1` says that “Δ plays 2 or 3” is proved before “X plays 2 or 3”, and the first of those is proved.
So the second is proved too, and no later.
The same for `d2`.

``` python
late_1 = '□(X₂ ∨ X₃) ≼ □(Δ₂ ∨ Δ₃)'
late_2 = '□(X₁ ∨ X₃) ≼ □(Δ₁ ∨ Δ₃)'

not_d1 = f'¬□{d1} → {late_1}'
not_d2 = f'¬□{d2} → {late_2}'
chain.append((['Δ₃'], not_d1))
chain.append((['Δ₃'], not_d2))
```

If so, `d1` is false, provably, so `t3` is not provable unless $\mathrm{PA}$ is inconsistent, and X provably doesn’t play 3 unless it is.

``` python
no_3_if_1 = f'{late_1} → □(¬□⊥ → ¬X₃)'
no_3_if_2 = f'{late_2} → □(¬□⊥ → ¬X₃)'
chain.append((x, no_3_if_1))
chain.append((x, no_3_if_2))
```

If `d2` is provable, with two consistency assumptions it is found before `c2`.
Then `t2` is false, provably.
The same for `d1` and `t1`.

``` python
t2_false = f'¬□□⊥ ∧ □{d2} → □¬{t2}'
t1_false = f'¬□□⊥ ∧ □{d1} → □¬{t1}'
chain.append((['¬Δ₂'], t2_false))
chain.append((['¬Δ₁'], t1_false))
```

Then X provably doesn’t play 2, unless $\mathrm{PA}$ is inconsistent.

``` python
no_2 = f'□¬{t2} → □(¬□⊥ → ¬X₂)'
no_1 = f'□¬{t1} → □(¬□⊥ → ¬X₁)'
chain.append((x, no_2))
chain.append((x, no_1))
```

So if `d1` isn’t provable, `d2` isn’t either.
Otherwise X provably plays 2 or 3, and provably neither unless $\mathrm{PA}$ is inconsistent, so $\mathrm{PA}+1$ is inconsistent.

``` python
d2_not_alone = f'¬□□⊥ ∧ {late_1} → ¬□{d2}'
d1_not_alone = f'¬□□⊥ ∧ {late_2} → ¬□{d1}'
chain.append(([no_3_if_1, t2_false, no_2], d2_not_alone))
chain.append(([no_3_if_2, t1_false, no_1], d1_not_alone))
```

And they aren’t both unprovable.
Then X provably plays 2 or 3, and provably 1 or 3, so provably 3.

``` python
not_both_late = f'¬□□⊥ → ¬({late_1} ∧ {late_2})'
chain.append(([no_3_if_1, exclusive], not_both_late))
```

Putting those together.

``` python
d1_then_d2 = f'¬□□⊥ ∧ ¬□{d1} → ¬□{d2}'
d2_then_d1 = f'¬□□⊥ ∧ ¬□{d2} → ¬□{d1}'
one_found = f'¬□□⊥ → □{d1} ∨ □{d2}'
chain.append(([not_d1, d2_not_alone], d1_then_d2))
chain.append(([not_d2, d1_not_alone], d2_then_d1))
chain.append(([not_d1, not_d2, not_both_late], one_found))

both_found = f'¬□□⊥ → □{d1} ∧ □{d2}'
chain.append(([d1_then_d2, d2_then_d1, one_found], both_found))

t3_found = f'¬□□⊥ → □{t3}'
chain.append(([both_found], t3_found))
```

So X plays 3.

``` python
chain.append(([t3_found, neither, plays_3], vs_defectbot))

assert decider.proved(game, vs_defectbot, chain)
```

## X vs a FairBot of tribe 1

``` python
c1, d1, c2, d2, t1, t2, t3 = triggers('Y')
x = x_bot('Y')
game = x + tribe1

both = 'X₁ ∧ Y₁'
vs_tribe1 = f'¬□□⊥ → {both}'

chain = []
```

### What is true is provable

X plays at most one action.

``` python
chain.append((x, exclusive))
```

Comparisons that hold are provable.
So if X plays 1 it provably does, and the same for 3, where `t3` is provable too.

``` python
x_persists = 'X₁ → □X₁'
chain.append((x, x_persists))

x_defects = f'X₃ → □X₃ ∧ □{d1} ∧ □{d2}'
chain.append((x, x_defects))
```

The same for Y, which doesn’t both cooperate and defect.

``` python
y_persists = 'Y₁ → □Y₁'
chain.append((tribe1, y_persists))

y_exclusive = '¬(Y₁ ∧ Y₃)'
chain.append((tribe1, y_exclusive))
```

### X doesn’t defect

Suppose X provably doesn’t play 1, `d1` is provable, and X provably provably plays 1.
`d1` says “Y doesn’t play 1” is proved before “X doesn’t play 1”, so the first is proved, and Y provably plays 3.
Then `dY` is provably found before `cY`.
But `cY` is provable, so `dY` is.
`dY` and `d1` can’t both be true, so $\mathrm{PA}$ is inconsistent.

``` python
no_3_below = f'□□X₁ ∧ □(X₂ ∨ X₃) ∧ □{d1} → □⊥'
chain.append((tribe1, no_3_below))
```

If $\mathrm{PA}$ is consistent, X doesn’t play 3.
By Löb’s theorem: suppose that is provable, and X plays 3.
Then it provably plays 3, so $\mathrm{PA}+1$ is inconsistent, and anything is provably provable.

``` python
never_3 = '¬□⊥ → ¬X₃'
never_3_step = f'□({never_3}) → ({never_3})'
chain.append(([x_defects, no_3_below], never_3_step))
chain.append(([never_3_step], never_3))
```

### When X has two triggers

If `d2` is found before `c2`, `t2` is false.
A proof of it isn’t found, if $\mathrm{PA}$ is consistent.

``` python
d2_first = f'□{d2} ≺ □{c2}'
t2_out = f'{d2_first} ∧ ¬□⊥ → ¬□{t2}'
chain.append((['¬Y₂'], t2_out))
```

Without `t2`, X is a bot of two triggers.

``` python
two_triggers = f'¬□{t2} → (X₁ ↔ □{t1} ≼ □{t3}) ∧ (X₃ ↔ □{t3} ≺ □{t1}) ∧ ¬X₂'
chain.append((x, two_triggers))
```

### The main lemma, for X

Suppose `d2` is found before `c2`, $\mathrm{PA}$ is consistent, and Y provably plays 1, and provably provably.
Then X plays 1.

If `c1` is provable and `t1` isn’t, `d1` is provable: somewhere it is found before `c1`.

``` python
t1_or_d1 = f'□{c1} ∧ ¬□{t1} → □{d1}'
chain.append(([], t1_or_d1))
```

`d1` says “Y doesn’t play 1” is proved before “X doesn’t play 1”.
If X plays 3, the second is proved, so the first is.
That can’t be, where Y provably plays 1.

``` python
no_3_here = f'□Y₁ ∧ □{d1} ∧ X₃ → □⊥'
chain.append(([x_defects, y_exclusive, '¬Y₂'], no_3_here))
```

If X doesn’t play 1, it plays 3, or finds neither trigger.

``` python
if_not_1 = f'¬□{t2} ∧ ¬X₁ → X₃ ∨ (¬□{t1} ∧ ¬□{t3})'
chain.append(([two_triggers], if_not_1))
```

It doesn’t find neither: if `t1` isn’t provable `d1` is, and `d2` is, so `t3` is.

``` python
finds_one = f'□{c1} ∧ ¬□{t1} ∧ {d2_first} → □{t3}'
chain.append(([t1_or_d1], finds_one))

plays_3 = f'{d2_first} ∧ □Y₁ ∧ □{c1} ∧ ¬□⊥ ∧ ¬X₁ → X₃'
chain.append(([t2_out, if_not_1, finds_one], plays_3))
```

So it plays 1.

``` python
lemma_x = f'{d2_first} ∧ □Y₁ ∧ □{c1} ∧ ¬□⊥ → X₁'
chain.append(([plays_3, x_defects, no_3_here], lemma_x))
```

### The main lemma, for Y

Suppose `d2` is found before `c2`, $\mathrm{PA}$ is consistent, and X and Y each provably provably play 1.
Then Y plays 1.

If not, `dY` is found before `cY`, and Y provably plays 3.
`dY` says “X doesn’t play 1” is proved before “Y doesn’t play 1”, so both are proved.

``` python
if_y_not_1 = f'□{cY} ∧ ¬Y₁ → □{dY} ∧ □(X₂ ∨ X₃)'
chain.append((tribe1, if_y_not_1))
```

`dY` and `d1` aren’t both true, so `d1` isn’t provable.

``` python
not_d1 = f'□{dY} ∧ ¬□⊥ → ¬□{d1}'
chain.append(([], not_d1))
```

Then `t1` is provable, and `t3` isn’t.

``` python
t1_only = f'□{c1} ∧ ¬□{d1} → □{t1} ∧ ¬□{t3}'
chain.append(([], t1_only))
```

So X plays 1.

``` python
only_t1 = f'¬□{t2} ∧ □{t1} ∧ ¬□{t3} → X₁'
chain.append((x[:1], only_t1))

x_plays_1 = f'{d2_first} ∧ ¬□⊥ ∧ □{c1} ∧ ¬□{d1} → X₁'
chain.append(([t2_out, t1_only, only_t1], x_plays_1))
```

But X provably doesn’t play 1.

``` python
clash = 'X₁ ∧ □(X₂ ∨ X₃) → □⊥'
chain.append(([x_persists, exclusive], clash))
```

Putting those together.

``` python
x_not_1 = f'□{cY} ∧ ¬Y₁ ∧ ¬□⊥ → ¬□{d1} ∧ □(X₂ ∨ X₃)'
chain.append(([if_y_not_1, not_d1], x_not_1))

and_x_1 = f'{d2_first} ∧ □{cY} ∧ □{c1} ∧ ¬□⊥ ∧ ¬Y₁ → X₁ ∧ □(X₂ ∨ X₃)'
chain.append(([x_not_1, x_plays_1], and_x_1))

lemma_y = f'{d2_first} ∧ □{cY} ∧ □{c1} ∧ ¬□⊥ → Y₁'
chain.append(([and_x_1, clash], lemma_y))
```

### The main lemma

``` python
main_lemma = f'{d2_first} ∧ □{cY} ∧ □{c1} ∧ ¬□⊥ → {both}'
chain.append(([lemma_x, lemma_y, y_persists], main_lemma))
```

From that, if `d2` is found before `c2`, they cooperate in $\mathrm{PA}+1$.

``` python
cooperate = f'{d2_first} ∧ ¬□⊥ → {both}'
```

By Löb’s theorem.
Suppose it is provable that they cooperate.
`d2` found before `c2` is a comparison, so it is provable if it holds.
Then it is provable that if $\mathrm{PA}$ is consistent, both play 1.

``` python
stays = f'{d2_first} → □({d2_first})'
chain.append(([], stays))

below = f'□({cooperate}) ∧ {d2_first} → □(¬□⊥ → {both})'
chain.append(([stays], below))
```

Then both provably provably play 1.
If $\mathrm{PA}$ is inconsistent, everything is provable.
If it is consistent, both play 1, and provably.

``` python
twice = f'□(¬□⊥ → {both}) → □{cY} ∧ □{c1}'
chain.append(([x_persists, y_persists], twice))
```

So by the main lemma, they cooperate.

``` python
cooperate_step = f'□({cooperate}) → ({cooperate})'
chain.append(([below, twice, main_lemma], cooperate_step))
```

What follows from its own provability is true.

``` python
chain.append(([cooperate_step], cooperate))
```

### Two cases

If $\mathrm{PA}+1$ is inconsistent, Y halts.

``` python
halts = '□□⊥ → Y₁ ∨ Y₃'
chain.append((tribe1, halts))
```

Assume two consistency statements, and that Y provably halts.
Either `d2` is provable or it isn’t.

If it is, it is found before `c2`, which isn’t provable.
Then they cooperate.

``` python
gave_up = f'¬□□⊥ ∧ □{d2} → {d2_first}'
chain.append((['¬Y₂'], gave_up))

first_case = f'¬□□⊥ ∧ □{d2} → {both}'
chain.append(([gave_up, cooperate], first_case))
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

Then `dY` isn’t provable, and Y plays 1, and provably plays 1.
So `c1` is provable.

``` python
not_dY = f'¬□□⊥ ∧ □{cY} → ¬□{dY}'
chain.append(([exclusive], not_dY))

y_plays_1 = f'□{cY} ∧ ¬□{dY} → ⊡Y₁'
chain.append((tribe1, y_plays_1))

then_c1 = f'¬□□⊥ ∧ □{cY} → □{c1} ∧ ⊡Y₁'
chain.append(([not_dY, y_plays_1], then_c1))
```

`d1` isn’t provable: it says “Y doesn’t play 1” is proved.
So `c1` is found, and no `d1` before it.
That is `t1`, and it is provable.

``` python
then_t1 = f'¬□□⊥ ∧ □Y₁ ∧ □{c1} → □{t1}'
chain.append(([y_exclusive, '¬Y₂'], then_t1))
```

It is consistent that X plays 1.

``` python
maybe_1 = f'¬□□⊥ ∧ {x_1_or_3} → ◇X₁'
chain.append(([never_3], maybe_1))
```

If `t1` is provable and it is consistent that X plays 1, it does.
Otherwise something is found before `t1`, and provably so.

``` python
found_first = f'□{t1} ∧ ◇X₁ → X₁'
chain.append((x, found_first))
```

Putting the second case together, first from where X provably plays 1 or 3.

``` python
y_1 = f'¬□□⊥ ∧ {x_1_or_3} → □{c1} ∧ ⊡Y₁'
chain.append(([then_cY, then_c1], y_1))

t1_found = f'¬□□⊥ ∧ {x_1_or_3} → □{t1}'
chain.append(([y_1, then_t1], t1_found))

x_1 = f'¬□□⊥ ∧ {x_1_or_3} → X₁'
chain.append(([t1_found, maybe_1, found_first], x_1))

if_1_or_3 = f'¬□□⊥ ∧ {x_1_or_3} → {both}'
chain.append(([y_1, x_1], if_1_or_3))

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
c1, d1, c2, d2, t1, t2, t3 = triggers('Z')
x = x_bot('Z')
game = x + tribe2

both = 'X₂ ∧ Z₂'
vs_tribe2 = f'¬□□⊥ → {both}'

chain = []
```

### What is true is provable

X plays at most one action.

``` python
chain.append((x, exclusive))
```

Comparisons that hold are provable.
So if X plays 2 it provably does, and the same for 3, where `t3` is provable too.

``` python
x_persists = 'X₂ → □X₂'
chain.append((x, x_persists))

x_defects = f'X₃ → □X₃ ∧ □{d2} ∧ □{d1}'
chain.append((x, x_defects))
```

The same for Z, which doesn’t both cooperate and defect.

``` python
z_persists = 'Z₂ → □Z₂'
chain.append((tribe2, z_persists))

z_exclusive = '¬(Z₂ ∧ Z₃)'
chain.append((tribe2, z_exclusive))
```

### X doesn’t defect

Suppose X provably doesn’t play 2, `d2` is provable, and X provably provably plays 2.
`d2` says “Z doesn’t play 2” is proved before “X doesn’t play 2”, so the first is proved, and Z provably plays 3.
Then `dZ` is provably found before `cZ`.
But `cZ` is provable, so `dZ` is.
`dZ` and `d2` can’t both be true, so $\mathrm{PA}$ is inconsistent.

``` python
no_3_below = f'□□X₂ ∧ □(X₁ ∨ X₃) ∧ □{d2} → □⊥'
chain.append((tribe2, no_3_below))
```

If $\mathrm{PA}$ is consistent, X doesn’t play 3.
By Löb’s theorem: suppose that is provable, and X plays 3.
Then it provably plays 3, so $\mathrm{PA}+1$ is inconsistent, and anything is provably provable.

``` python
never_3 = '¬□⊥ → ¬X₃'
never_3_step = f'□({never_3}) → ({never_3})'
chain.append(([x_defects, no_3_below], never_3_step))
chain.append(([never_3_step], never_3))
```

### When X has two triggers

If `d1` is found before `c1`, `t1` is false.
A proof of it isn’t found, if $\mathrm{PA}$ is consistent.

``` python
d1_first = f'□{d1} ≺ □{c1}'
t1_out = f'{d1_first} ∧ ¬□⊥ → ¬□{t1}'
chain.append((['¬Z₁'], t1_out))
```

Without `t1`, X is a bot of two triggers.

``` python
two_triggers = f'¬□{t1} → (X₂ ↔ □{t2} ≼ □{t3}) ∧ (X₃ ↔ □{t3} ≺ □{t2}) ∧ ¬X₁'
chain.append((x, two_triggers))
```

### The main lemma, for X

Suppose `d1` is found before `c1`, $\mathrm{PA}$ is consistent, and Z provably plays 2, and provably provably.
Then X plays 2.

If `c2` is provable and `t2` isn’t, `d2` is provable: somewhere it is found before `c2`.

``` python
t2_or_d2 = f'□{c2} ∧ ¬□{t2} → □{d2}'
chain.append(([], t2_or_d2))
```

`d2` says “Z doesn’t play 2” is proved before “X doesn’t play 2”.
If X plays 3, the second is proved, so the first is.
That can’t be, where Z provably plays 2.

``` python
no_3_here = f'□Z₂ ∧ □{d2} ∧ X₃ → □⊥'
chain.append(([x_defects, z_exclusive, '¬Z₁'], no_3_here))
```

If X doesn’t play 2, it plays 3, or finds neither trigger.

``` python
if_not_2 = f'¬□{t1} ∧ ¬X₂ → X₃ ∨ (¬□{t2} ∧ ¬□{t3})'
chain.append(([two_triggers], if_not_2))
```

It doesn’t find neither: if `t2` isn’t provable `d2` is, and `d1` is, so `t3` is.

``` python
finds_one = f'□{c2} ∧ ¬□{t2} ∧ {d1_first} → □{t3}'
chain.append(([t2_or_d2], finds_one))

plays_3 = f'{d1_first} ∧ □Z₂ ∧ □{c2} ∧ ¬□⊥ ∧ ¬X₂ → X₃'
chain.append(([t1_out, if_not_2, finds_one], plays_3))
```

So it plays 2.

``` python
lemma_x = f'{d1_first} ∧ □Z₂ ∧ □{c2} ∧ ¬□⊥ → X₂'
chain.append(([plays_3, x_defects, no_3_here], lemma_x))
```

### The main lemma, for Z

Suppose `d1` is found before `c1`, $\mathrm{PA}$ is consistent, and X and Z each provably provably play 2.
Then Z plays 2.

If not, `dZ` is found before `cZ`, and Z provably plays 3.
`dZ` says “X doesn’t play 2” is proved before “Z doesn’t play 2”, so both are proved.

``` python
if_z_not_2 = f'□{cZ} ∧ ¬Z₂ → □{dZ} ∧ □(X₁ ∨ X₃)'
chain.append((tribe2, if_z_not_2))
```

`dZ` and `d2` aren’t both true, so `d2` isn’t provable.

``` python
not_d2 = f'□{dZ} ∧ ¬□⊥ → ¬□{d2}'
chain.append(([], not_d2))
```

Then `t2` is provable, and `t3` isn’t.

``` python
t2_only = f'□{c2} ∧ ¬□{d2} → □{t2} ∧ ¬□{t3}'
chain.append(([], t2_only))
```

So X plays 2.

``` python
only_t2 = f'¬□{t1} ∧ □{t2} ∧ ¬□{t3} → X₂'
chain.append((x[1:2], only_t2))

x_plays_2 = f'{d1_first} ∧ ¬□⊥ ∧ □{c2} ∧ ¬□{d2} → X₂'
chain.append(([t1_out, t2_only, only_t2], x_plays_2))
```

But X provably doesn’t play 2.

``` python
clash = 'X₂ ∧ □(X₁ ∨ X₃) → □⊥'
chain.append(([x_persists, exclusive], clash))
```

Putting those together.

``` python
x_not_2 = f'□{cZ} ∧ ¬Z₂ ∧ ¬□⊥ → ¬□{d2} ∧ □(X₁ ∨ X₃)'
chain.append(([if_z_not_2, not_d2], x_not_2))

and_x_2 = f'{d1_first} ∧ □{cZ} ∧ □{c2} ∧ ¬□⊥ ∧ ¬Z₂ → X₂ ∧ □(X₁ ∨ X₃)'
chain.append(([x_not_2, x_plays_2], and_x_2))

lemma_z = f'{d1_first} ∧ □{cZ} ∧ □{c2} ∧ ¬□⊥ → Z₂'
chain.append(([and_x_2, clash], lemma_z))
```

### The main lemma

``` python
main_lemma = f'{d1_first} ∧ □{cZ} ∧ □{c2} ∧ ¬□⊥ → {both}'
chain.append(([lemma_x, lemma_z, z_persists], main_lemma))
```

From that, if `d1` is found before `c1`, they cooperate in $\mathrm{PA}+1$.

``` python
cooperate = f'{d1_first} ∧ ¬□⊥ → {both}'
```

By Löb’s theorem.
Suppose it is provable that they cooperate.
`d1` found before `c1` is a comparison, so it is provable if it holds.
Then it is provable that if $\mathrm{PA}$ is consistent, both play 2.

``` python
stays = f'{d1_first} → □({d1_first})'
chain.append(([], stays))

below = f'□({cooperate}) ∧ {d1_first} → □(¬□⊥ → {both})'
chain.append(([stays], below))
```

Then both provably provably play 2.
If $\mathrm{PA}$ is inconsistent, everything is provable.
If it is consistent, both play 2, and provably.

``` python
twice = f'□(¬□⊥ → {both}) → □{cZ} ∧ □{c2}'
chain.append(([x_persists, z_persists], twice))
```

So by the main lemma, they cooperate.

``` python
cooperate_step = f'□({cooperate}) → ({cooperate})'
chain.append(([below, twice, main_lemma], cooperate_step))
```

What follows from its own provability is true.

``` python
chain.append(([cooperate_step], cooperate))
```

### Two cases

If $\mathrm{PA}+1$ is inconsistent, Z halts.

``` python
halts = '□□⊥ → Z₂ ∨ Z₃'
chain.append((tribe2, halts))
```

Assume two consistency statements, and that Z provably halts.
Either `d1` is provable or it isn’t.

If it is, it is found before `c1`, which isn’t provable.
Then they cooperate.

``` python
gave_up = f'¬□□⊥ ∧ □{d1} → {d1_first}'
chain.append((['¬Z₁'], gave_up))

first_case = f'¬□□⊥ ∧ □{d1} → {both}'
chain.append(([gave_up, cooperate], first_case))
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

Then `dZ` isn’t provable, and Z plays 2, and provably plays 2.
So `c2` is provable.

``` python
not_dZ = f'¬□□⊥ ∧ □{cZ} → ¬□{dZ}'
chain.append(([exclusive], not_dZ))

z_plays_2 = f'□{cZ} ∧ ¬□{dZ} → ⊡Z₂'
chain.append((tribe2, z_plays_2))

then_c2 = f'¬□□⊥ ∧ □{cZ} → □{c2} ∧ ⊡Z₂'
chain.append(([not_dZ, z_plays_2], then_c2))
```

`d2` isn’t provable: it says “Z doesn’t play 2” is proved.
So `c2` is found, and no `d2` before it.
That is `t2`, and it is provable.

``` python
then_t2 = f'¬□□⊥ ∧ □Z₂ ∧ □{c2} → □{t2}'
chain.append(([z_exclusive, '¬Z₁'], then_t2))
```

It is consistent that X plays 2.

``` python
maybe_2 = f'¬□□⊥ ∧ {x_2_or_3} → ◇X₂'
chain.append(([never_3], maybe_2))
```

If `t2` is provable and it is consistent that X plays 2, it does.
Otherwise something is found before `t2`, and provably so.

``` python
found_first = f'□{t2} ∧ ◇X₂ → X₂'
chain.append((x, found_first))
```

Putting the second case together, first from where X provably plays 2 or 3.

``` python
z_2 = f'¬□□⊥ ∧ {x_2_or_3} → □{c2} ∧ ⊡Z₂'
chain.append(([then_cZ, then_c2], z_2))

t2_found = f'¬□□⊥ ∧ {x_2_or_3} → □{t2}'
chain.append(([z_2, then_t2], t2_found))

x_2 = f'¬□□⊥ ∧ {x_2_or_3} → X₂'
chain.append(([t2_found, maybe_2, found_first], x_2))

if_2_or_3 = f'¬□□⊥ ∧ {x_2_or_3} → {both}'
chain.append(([z_2, x_2], if_2_or_3))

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
