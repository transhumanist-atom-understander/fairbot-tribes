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

An argument from premises to a conclusion is a material conditional.
The premises are boxdotted: true and provable.

``` python
def conjoin(sentences):
    return ' ∧ '.join(f'({s})' for s in sentences)

def argument(premises, conclusion):
    return f'⊡({conjoin(premises)}) → ({conclusion})'

def follows(premises, conclusion):
    return decider.closed(argument(premises, conclusion))
```

## The game

Actions are 1, 2 and 3.
A FairBot of tribe 1 cooperates by playing 1 and defects by playing 3.
A FairBot of tribe 2 cooperates by playing 2 and defects by playing 3.
DefectBot always plays 3.

`X₁` means X plays 1 against the opponent at hand, and so on.

`Y` is a FairBot of tribe 1.
It searches for proofs of two sentences at once: `cY`, its cooperation trigger, and `dY`, its defection trigger.
So `□cY ≼ □dY` says that a proof of `cY` is found, and no proof of `dY` before it.
To `Y`, anything but 1 is defection.

``` python
cY = '□X₁'
dY = '(□(X₂ ∨ X₃) ≺ □(Y₂ ∨ Y₃))'

tribe1 = [f'Y₁ ↔ □{cY} ≼ □{dY}',
          f'Y₃ ↔ □{dY} ≺ □{cY}',
          '¬Y₂']
```

`Z` is a FairBot of tribe 2, the same with 1 and 2 swapped.

``` python
cZ = '□X₂'
dZ = '(□(X₁ ∨ X₃) ≺ □(Z₁ ∨ Z₃))'

tribe2 = [f'Z₂ ↔ □{cZ} ≼ □{dZ}',
          f'Z₃ ↔ □{dZ} ≺ □{cZ}',
          '¬Z₁']
```

Swapping 1 and 2, and `Y` and `Z`, turns one tribe into the other.

``` python
swapped = str.maketrans('₁₂YZ', '₂₁ZY')

def swap(sentence):
    return sentence.translate(swapped)

def swap_all(sentences):
    return [swap(s) for s in sentences]

assert tribe2 == swap_all(tribe1)
```

`Δ` is DefectBot.

``` python
defectbot = ['Δ₃', '¬Δ₁', '¬Δ₂']
```

## The bot

Against an opponent `W`, X searches for proofs of four sentences at once.
`c1` and `d1` are the triggers a tribe 1 FairBot would use against `W`, and `c2` and `d2` those a tribe 2 FairBot would use.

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
assert follows(x_bot('W'), exclusive)
```

Results:

- X vs a tribe 1 FairBot: $\mathrm{PA}+2$ proves both play 1
- X vs a tribe 2 FairBot: $\mathrm{PA}+2$ proves both play 2
- X vs DefectBot: $\mathrm{PA}+2$ proves X plays 3

$\mathrm{PA}+n$ is Peano arithmetic with $n$ consistency assumptions.
That $\mathrm{PA}+2$ proves a sentence `A` is written `¬□□⊥ → A`.
Against DefectBot that is what FairBot needs, and against a FairBot it is one more than FairBot needs.
Against a tribe 1 FairBot, `□□Y₂` is provable if $\mathrm{PA}+1$ is inconsistent, so there X can’t tell the tribes apart.

The decider times out on each result stated outright, so each is split into lemmas.

## X vs DefectBot

``` python
c1, d1, c2, d2 = triggers('Δ')
game = x_bot('Δ') + defectbot

vs_defectbot = '¬□□⊥ → X₃'
```

With two consistency assumptions X doesn’t play 1 or 2, and plays 3 if both defection triggers are provable.

``` python
reduced = f'¬□□⊥ → ¬X₁ ∧ ¬X₂ ∧ (X₃ ↔ □{d1} ∧ □{d2})'
assert follows(game, reduced)
```

What is left is to show that both are provable.
Take `d1` first, and suppose it isn’t provable.
`d1` says that “`Δ` plays 2 or 3” is proved before “X plays 2 or 3”, and the first of those is proved.
So the second is proved too, and no later.

``` python
x_2_or_3 = '□(X₂ ∨ X₃)'
x_1_or_3 = '□(X₁ ∨ X₃)'

late = f'{x_2_or_3} ≼ □(Δ₂ ∨ Δ₃)'
not_d1 = f'¬□{d1} → {late}'
assert follows(['Δ₃'], not_d1)
```

If so, and $\mathrm{PA}$ is consistent, X doesn’t play 3.

``` python
not_3 = f'¬□⊥ ∧ {late} → ¬X₃'
assert follows(game, not_3)
```

But X provably plays 2 or 3.
So if $\mathrm{PA}+1$ is consistent, it is consistent that X plays 2.

``` python
maybe_2 = f'¬□□⊥ ∧ {late} → ¬□¬X₂'
assert follows([not_3], maybe_2)
```

Then X doesn’t provably play 1 or 3.

``` python
not_1_or_3 = f'¬□□⊥ ∧ {late} → ¬{x_1_or_3}'
assert follows([not_3, exclusive], not_1_or_3)
```

That makes `d2` provable, since “`Δ` plays 1 or 3” is proved.

``` python
then_d2 = f'¬{x_1_or_3} → □{d2}'
assert follows(['Δ₃'], then_d2)
```

With two consistency assumptions `c2` is not provable, so `d2` comes first, and X provably doesn’t play 2.

``` python
d2_no_2 = f'¬□□⊥ ∧ □{d2} → □¬X₂'
assert follows(game, d2_no_2)

never_2 = f'¬□□⊥ ∧ ¬{x_1_or_3} → □¬X₂'
assert follows([then_d2, d2_no_2], never_2)
```

That is a contradiction.

``` python
not_late = f'¬□□⊥ → ¬({late})'
assert follows([maybe_2, not_1_or_3, never_2], not_late)
```

So `d1` is provable.

``` python
d1_found = f'¬□□⊥ → □{d1}'
assert follows([not_d1, not_late], d1_found)
```

`d2` is provable by the same argument with 1 and 2 swapped.
X is not quite symmetric, because of the strict comparison, so each lemma is swapped and asserted again.

``` python
assert follows(['Δ₃'], swap(not_d1))
assert follows(game, swap(not_3))
assert follows([swap(not_3)], swap(maybe_2))
assert follows([swap(not_3), exclusive], swap(not_1_or_3))
assert follows(['Δ₃'], swap(then_d2))
assert follows(game, swap(d2_no_2))
assert follows(swap_all([then_d2, d2_no_2]), swap(never_2))

assert follows(swap_all([maybe_2, not_1_or_3, never_2]), swap(not_late))

d2_found = swap(d1_found)
assert follows(swap_all([not_d1, not_late]), d2_found)
```

So X plays 3.

``` python
assert follows([reduced, d1_found, d2_found], vs_defectbot)
```

## X vs a FairBot of tribe 1

``` python
c1, d1, c2, d2 = triggers('Y')
game = x_bot('Y') + tribe1

both = 'X₁ ∧ Y₁'
vs_tribe1 = f'¬□□⊥ → {both}'
```

### When X is a FairBot

If `d2` is found before `c2`, the tribe 2 half of X is out of the way, and X is a FairBot of tribe 1.
To it, playing 2 or 3 is defection.

``` python
d2_first = f'□{d2} ≺ □{c2}'
x_is_fairbot = f'(X₁ ↔ □{c1} ≼ □{d1}) ∧ ((X₂ ∨ X₃) ↔ □{d1} ≺ □{c1})'
assert follows(game, f'{d2_first} → {x_is_fairbot}')
```

`Y` is one, given that it never plays 2.

``` python
y_is_fairbot = f'(Y₁ ↔ □{cY} ≼ □{dY}) ∧ ((Y₂ ∨ Y₃) ↔ □{dY} ≺ □{cY})'
assert follows(game, y_is_fairbot)
```

From there it is FairBot vs FairBot, as in the simultaneous search post.
Cooperation is provable if true.

``` python
fairbots = [x_is_fairbot, y_is_fairbot]

x_persists = 'X₁ → □X₁'
y_persists = 'Y₁ → □Y₁'
assert follows(fairbots, x_persists)
assert follows(fairbots, y_persists)
```

The main lemma, and cooperation in $\mathrm{PA}+1$.

``` python
fairbot_lemma = f'□□X₁ ∧ □□Y₁ ∧ ¬□⊥ → {both}'
assert follows(fairbots, fairbot_lemma)

fairbots_cooperate = f'¬□⊥ → {both}'
assert follows([fairbot_lemma, x_persists, y_persists], fairbots_cooperate)
```

### Lemmas about the real game

If $\mathrm{PA}+1$ is inconsistent, `Y` halts.

``` python
halts = '□□⊥ → Y₁ ∨ Y₃'
assert follows(game, halts)
```

If $\mathrm{PA}$ is consistent, X doesn’t play 3.

``` python
never_3 = '¬□⊥ → ¬X₃'
assert follows(game, never_3)
```

X’s cooperation is provable if true.
That is easier for the decider without the conditional in X’s definition: X plays 1 if `c1` is found no later than `d1`, and either `d2` is found before `c2` or `c1` is found no later than `c2`.
A comparison that holds is provable.

``` python
x_plays_1 = f'X₁ ↔ (□{c1} ≼ □{d1}) ∧ ((□{d2} ≺ □{c2}) ∨ (□{c1} ≼ □{c2}))'
assert follows(game, x_plays_1)
assert follows([x_plays_1], x_persists)
```

### Two cases

Assume two consistency statements, and that `Y` provably halts.
Either `d2` is provable or it isn’t.

If it is, it is found before `c2`, which isn’t provable.
That is true and provable, which is what `⊡` says.

``` python
gave_up = f'¬□□⊥ ∧ □{d2} → ⊡({d2_first})'
assert follows(['¬Y₂'], gave_up)
```

Then X is a FairBot, and they cooperate.

`d2` says that “`Y` plays 1 or 3” is proved before “X plays 1 or 3”.
The first of those is proved, because `Y` provably halts.
If `d2` isn’t provable, the second is proved too, and no later.

``` python
y_halts = '□(Y₁ ∨ Y₃)'
x_1_or_3 = '□(X₁ ∨ X₃)'

not_gave_up = f'{y_halts} ∧ ¬□{d2} → {x_1_or_3}'
assert follows(['⊤'], not_gave_up)
```

X doesn’t play 3, so it provably provably plays 1.
That is, `cY` is provable.

``` python
then_cY = f'¬□□⊥ ∧ {x_1_or_3} → □{cY}'
assert follows([never_3, x_persists], then_cY)
```

Then `dY` isn’t provable.
It says that “X plays 2 or 3” is proved, and that can’t be provable when X provably provably plays 1.

``` python
assert follows(game, exclusive)

not_dY = f'¬□□⊥ ∧ □{cY} → ¬□{dY}'
assert follows([exclusive], not_dY)
```

With `cY` provable and `dY` not, `Y` plays 1, and provably plays 1.

``` python
y_plays_1 = f'□{cY} ∧ ¬□{dY} → ⊡Y₁'
assert follows(tribe1, y_plays_1)
```

So `c1` is provable.

``` python
then_c1 = f'¬□□⊥ ∧ □{cY} → □{c1}'
assert follows([not_dY, y_plays_1], then_c1)
```

With `cY` and `c1` both provable, both play 1.

``` python
main_lemma = f'□{cY} ∧ □{c1} ∧ ¬□□⊥ → {both}'
assert follows(game, main_lemma)
```

### Löb’s theorem

`Y` provably halts if the result is provable, which Löb’s theorem lets us assume.

``` python
induction = f'□({vs_tribe1}) → {y_halts}'
assert follows([halts], induction)
```

The step puts the lemmas together: if the result is provable, it is true.
The decider times out on the step with everything spelled out, so `D` stands for `□d2`, `R` for `d2_first`, and `F` and `G` for `x_is_fairbot` and `y_is_fairbot`.
A theorem stays one when sentences are substituted for its letters.
The lemmas are not boxdotted here, for the same reason.

``` python
lemmas = [induction,
          '⊡(R → F)',
          '⊡G',
          f'⊡(F ∧ G) → ({fairbots_cooperate})',
          '¬□□⊥ ∧ D → ⊡R',
          f'{y_halts} ∧ ¬D → {x_1_or_3}',
          then_cY,
          then_c1,
          main_lemma]

step1 = f'{conjoin(lemmas)} → (□({vs_tribe1}) → ({vs_tribe1}))'
assert decider.closed(step1)
```

Each lemma follows from the game, whose premises are provable if true.
Löb’s theorem takes it from there, with `π` for the boxdotted premises of the game and `g` for the result:

``` python
loeb = '⊡((π → □π) ∧ (π → (□g → g))) → (π → g)'
assert decider.closed(loeb)
```

So $\mathrm{PA}+2$ proves X and `Y` both play 1.

## X vs a FairBot of tribe 2

The same argument with 1 and 2 swapped, and `Z` for `Y`.
X is not quite symmetric, because of the strict comparison, so each lemma is swapped and asserted again, of the game with `Z`.

``` python
game = x_bot('Z') + tribe2

vs_tribe2 = swap(vs_tribe1)
print(vs_tribe2)
```

    ¬□□⊥ → X₂ ∧ Z₂

When X is a FairBot, now of tribe 2.

``` python
assert follows(game, swap(f'{d2_first} → {x_is_fairbot}'))
assert follows(game, swap(y_is_fairbot))

assert follows(swap_all(fairbots), swap(x_persists))
assert follows(swap_all(fairbots), swap(y_persists))
assert follows(swap_all(fairbots), swap(fairbot_lemma))
assert follows(swap_all([fairbot_lemma, x_persists, y_persists]),
               swap(fairbots_cooperate))
```

Lemmas about the real game.

``` python
assert follows(game, swap(halts))
assert follows(game, swap(never_3))
```

X’s cooperation is provable if true.
This is the one lemma that isn’t swapped, because the comparison between `c1` and `c2` is strict here.

``` python
c1, d1, c2, d2 = triggers('Z')

x_plays_2 = f'X₂ ↔ (□{c2} ≼ □{d2}) ∧ ((□{d1} ≺ □{c1}) ∨ (□{c2} ≺ □{c1}))'
assert follows(game, x_plays_2)
assert follows([x_plays_2], swap(x_persists))
```

Two cases.

``` python
assert follows(swap_all(['¬Y₂']), swap(gave_up))
assert follows(['⊤'], swap(not_gave_up))
assert follows(swap_all([never_3, x_persists]), swap(then_cY))
assert follows(game, exclusive)
assert follows([exclusive], swap(not_dY))
assert follows(tribe2, swap(y_plays_1))
assert follows(swap_all([not_dY, y_plays_1]), swap(then_c1))
assert follows(game, swap(main_lemma))
```

Löb’s theorem.

``` python
assert follows(swap_all([halts]), swap(induction))

step2 = swap(step1)
assert decider.closed(step2)
```

So $\mathrm{PA}+2$ proves X and `Z` both play 2.
