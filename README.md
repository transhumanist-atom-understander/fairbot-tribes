
Two tribes of simultaneous search FairBots, each with its own signal for cooperation, and a bot that cooperates with both and defects on DefectBot.
This is the situation from [the Against Modal Agents post](https://github.com/transhumanist-atom-understander/against-modal-agents), where no modal agent can cooperate with both tribes, redone with the FairBots of [the simultaneous search post](https://github.com/transhumanist-atom-understander/fairbot-simultaneous-search).

Theorems checked in [the decider](https://github.com/transhumanist-atom-understander/decide-provability) for $\mathrm{R}^-$.
To run it yourself, clone the decider, set its directory as the environment variable `DECIDE_PROVABILITY`, then `uv sync` this repo and `sh run.sh`.
`uv run statements.py` prints each theorem as the decider takes it, in full.

## Notation

Actions are 1, 2 and 3.
A FairBot of tribe 1 cooperates by playing 1 and defects by playing 3; one of tribe 2 cooperates by playing 2 and defects by playing 3.
DefectBot always plays 3.

$X_1$ means X plays 1 against the opponent at hand, and so on.

$\Gamma \vdash A$ means that $\boxdot(\bigwedge \Gamma) \rightarrow A$ is a theorem of $\mathrm{R}^-$, checked in the decider.
Premises above a line and a conclusion below mean the same, with the premises written out.

## The bot

Against an opponent $W$, X runs two subagents at once.
$\Omega$ is a FairBot of tribe 1, which returns 1 or 3.
$\mathrm{T}$ is a FairBot of tribe 2, which returns 2 or 3.
Their triggers are about X's actions, not their own: it is X that the opponent plays.

The cooperation triggers are $\Box\Box W_1$ and $\Box\Box W_2$, and the defection triggers are

```math
\begin{aligned} d_\Omega &= \Box (\Box (W_2 \lor W_3) \prec \Box (X_2 \lor X_3)) \\ d_\mathrm{T} &= \Box (\Box (W_1 \lor W_3) \prec \Box (X_1 \lor X_3)) \end{aligned}
```

X plays 1 if $\Omega$ returns 1, and $\mathrm{T}$ has returned 3 or hasn't yet found its cooperation trigger.
It plays 2 if $\mathrm{T}$ returns 2, and $\Omega$ has returned 3 or hasn't yet found its cooperation trigger.
It plays 3 if both return 3.

```math
\begin{aligned} \Omega_1 &\leftrightarrow \Box \Box W_1 \preceq d_\Omega \\ \Omega_3 &\leftrightarrow d_\Omega \prec \Box \Box W_1 \\ \mathrm{T}_2 &\leftrightarrow \Box \Box W_2 \preceq d_\mathrm{T} \\ \mathrm{T}_3 &\leftrightarrow d_\mathrm{T} \prec \Box \Box W_2 \\ X_1 &\leftrightarrow \Omega_1 \land (\mathrm{T}_3 \lor \Box \Box W_1 \preceq \Box \Box W_2) \\ X_2 &\leftrightarrow \mathrm{T}_2 \land (\Omega_3 \lor \Box \Box W_2 \prec \Box \Box W_1) \\ X_3 &\leftrightarrow \Omega_3 \land \mathrm{T}_3 \end{aligned}
```

With the subagents unfolded:

```math
\begin{aligned} X_1 &\leftrightarrow (\Box \Box W_1 \preceq d_\Omega) \land ((d_\mathrm{T} \prec \Box \Box W_2) \lor (\Box \Box W_1 \preceq \Box \Box W_2)) \\ X_2 &\leftrightarrow (\Box \Box W_2 \preceq d_\mathrm{T}) \land ((d_\Omega \prec \Box \Box W_1) \lor (\Box \Box W_2 \prec \Box \Box W_1)) \\ X_3 &\leftrightarrow (d_\Omega \prec \Box \Box W_1) \land (d_\mathrm{T} \prec \Box \Box W_2) \end{aligned}
```

Results:

* X vs tribe 1 FairBot: $\mathrm{PA}+2$ proves both play 1
* X vs tribe 2 FairBot: $\mathrm{PA}+2$ proves both play 2
* X vs DefectBot: $\mathrm{PA}+3$ proves X plays 3

One more consistency assumption than FairBot needs in each case.
Against a tribe 1 FairBot, $\Box\Box Y_2$ is provable if $\mathrm{PA}+1$ is inconsistent, so there X can't tell the tribes apart.
What makes it work is that $\mathrm{T}$ returns 3: the FairBot's "play 1 or 3" is proved before X's, unless X provably plays 1 or 3 anyway.

The decider times out on each result stated outright, so each is split into lemmas.
It is much slower with the subagents defined than with them unfolded: lemmas that take a tenth of a second and two seconds unfolded take five and over thirty with $\Omega$ and $\mathrm{T}$.
So the first lemmas of each game unfold them, and the slow lemmas start from the unfolded definition.

## X vs DefectBot

$\mathrm{Game}_{DB}$ is the definition of X, and $W_3 \land \lnot W_1 \land \lnot W_2$.
$\mathrm{Unfolded}_{DB}$ is the same with the unfolded definition, which follows:

```math
\mathrm{Game}_{DB} \vdash X_1 \leftrightarrow (\Box \Box W_1 \preceq d_\Omega) \land ((d_\mathrm{T} \prec \Box \Box W_2) \lor (\Box \Box W_1 \preceq \Box \Box W_2))
```

```math
\mathrm{Game}_{DB} \vdash X_2 \leftrightarrow (\Box \Box W_2 \preceq d_\mathrm{T}) \land ((d_\Omega \prec \Box \Box W_1) \lor (\Box \Box W_2 \prec \Box \Box W_1))
```

```math
\mathrm{Game}_{DB} \vdash X_3 \leftrightarrow (d_\Omega \prec \Box \Box W_1) \land (d_\mathrm{T} \prec \Box \Box W_2)
```

With two consistency assumptions X doesn't play 1 or 2, and plays 3 if both defection triggers are provable.

```math
\mathrm{Unfolded}_{DB} \vdash \lnot \Box \Box \bot \rightarrow \lnot X_1 \land \lnot X_2 \land (X_3 \leftrightarrow d_\Omega \land d_\mathrm{T})
```

With three, they are, so X plays 3.

```math
\frac{\begin{gathered} \lnot \Box \Box \bot \rightarrow \lnot X_1 \land \lnot X_2 \land (X_3 \leftrightarrow d_\Omega \land d_\mathrm{T}) \\ W_3 \end{gathered}}{\lnot \Box \Box \Box \bot \rightarrow d_\Omega}
```

```math
\frac{\begin{gathered} \lnot \Box \Box \bot \rightarrow \lnot X_1 \land \lnot X_2 \land (X_3 \leftrightarrow d_\Omega \land d_\mathrm{T}) \\ W_3 \end{gathered}}{\lnot \Box \Box \Box \bot \rightarrow d_\mathrm{T}}
```

```math
\frac{\begin{gathered} \lnot \Box \Box \bot \rightarrow \lnot X_1 \land \lnot X_2 \land (X_3 \leftrightarrow d_\Omega \land d_\mathrm{T}) \\ \lnot \Box \Box \Box \bot \rightarrow d_\Omega \\ \lnot \Box \Box \Box \bot \rightarrow d_\mathrm{T} \end{gathered}}{\lnot \Box \Box \Box \bot \rightarrow X_3}
```

I don't know whether two assumptions are enough here.

## X vs a FairBot of tribe 1

The FairBot is $Y$, and its defection trigger is

```math
d_Y = \Box (\Box (X_2 \lor X_3) \prec \Box (Y_2 \lor Y_3))
```

$\mathrm{Game}_Y$ is the definition of X above, with $Y$ for $W$, and these:

```math
\begin{aligned} Y_1 &\leftrightarrow \Box \Box X_1 \preceq d_Y \\ Y_3 &\leftrightarrow d_Y \prec \Box \Box X_1 \\ \lnot Y_2 \end{aligned}
```

$\mathrm{Unfolded}_Y$ is the same with the unfolded definition of X.
It follows from $\mathrm{Game}_Y$:

```math
\mathrm{Game}_Y \vdash X_1 \leftrightarrow (\Box \Box Y_1 \preceq d_\Omega) \land ((d_\mathrm{T} \prec \Box \Box Y_2) \lor (\Box \Box Y_1 \preceq \Box \Box Y_2))
```

```math
\mathrm{Game}_Y \vdash X_2 \leftrightarrow (\Box \Box Y_2 \preceq d_\mathrm{T}) \land ((d_\Omega \prec \Box \Box Y_1) \lor (\Box \Box Y_2 \prec \Box \Box Y_1))
```

```math
\mathrm{Game}_Y \vdash X_3 \leftrightarrow (d_\Omega \prec \Box \Box Y_1) \land (d_\mathrm{T} \prec \Box \Box Y_2)
```

Once $\mathrm{T}$ has returned 3, X is a FairBot of tribe 1, with "defect" meaning "play 2 or 3".
$Y$ is one too, given that it never plays 2.
Call the two definitions of a FairBot here $F$, the one for X after the arrow, and $G$, the one for $Y$.

```math
\mathrm{Game}_Y \vdash \mathrm{T}_3 \rightarrow (X_1 \leftrightarrow \Box \Box Y_1 \preceq d_\Omega) \land ((X_2 \lor X_3) \leftrightarrow d_\Omega \prec \Box \Box Y_1)
```

```math
\mathrm{Unfolded}_Y \vdash (Y_1 \leftrightarrow \Box \Box X_1 \preceq d_Y) \land ((Y_2 \lor Y_3) \leftrightarrow d_Y \prec \Box \Box X_1)
```

FairBot vs FairBot from $F$ and $G$ alone, as in the FairBot post: persistence, the main lemma, and cooperation in $\mathrm{PA}+1$.

```math
F, G \vdash X_1 \rightarrow \Box X_1
```

```math
F, G \vdash Y_1 \rightarrow \Box Y_1
```

```math
F, G \vdash (\Box \Box X_1 \land \Box \Box Y_1 \land \lnot \Box \bot) \rightarrow (X_1 \land Y_1)
```

```math
\frac{\begin{gathered} (\Box \Box X_1 \land \Box \Box Y_1 \land \lnot \Box \bot) \rightarrow (X_1 \land Y_1) \\ X_1 \rightarrow \Box X_1 \\ Y_1 \rightarrow \Box Y_1 \end{gathered}}{\lnot \Box \bot \rightarrow (X_1 \land Y_1)}
```

Lemmas about the real game.
If $\mathrm{PA}+1$ is inconsistent $Y$ halts, if $\mathrm{PA}$ is consistent X doesn't play 3, and X's cooperation is provable if true.

```math
\mathrm{Unfolded}_Y \vdash \Box \Box \bot \rightarrow (Y_1 \lor Y_3)
```

```math
\mathrm{Unfolded}_Y \vdash \lnot \Box \bot \rightarrow \lnot X_3
```

```math
\mathrm{Unfolded}_Y \vdash X_1 \rightarrow \Box X_1
```

Now two cases, assuming two consistency statements.
If $Y$ provably halts and X is not provably playing 1 or 3, then $\mathrm{T}$ finds its defection trigger first, so it returns 3, now and provably.

```math
\frac{\begin{gathered} \lnot Y_2 \end{gathered}}{\lnot \Box \Box \bot \land \Box (Y_1 \lor Y_3) \land \lnot \Box (X_1 \lor X_3) \rightarrow \boxdot (d_\mathrm{T} \prec \Box \Box Y_2)}
```

```math
\frac{\begin{gathered} \lnot \Box \Box \bot \land \Box (Y_1 \lor Y_3) \land \lnot \Box (X_1 \lor X_3) \rightarrow \boxdot (d_\mathrm{T} \prec \Box \Box Y_2) \\ \mathrm{T}_3 \leftrightarrow d_\mathrm{T} \prec \Box \Box Y_2 \end{gathered}}{\lnot \Box \Box \bot \land \Box (Y_1 \lor Y_3) \land \lnot \Box (X_1 \lor X_3) \rightarrow \boxdot \mathrm{T}_3}
```

Otherwise X provably plays 1 or 3.
Then X provably provably plays 1, so $Y$ provably provably plays 1, so both play 1.

```math
\frac{\begin{gathered} \lnot \Box \bot \rightarrow \lnot X_3 \\ X_1 \rightarrow \Box X_1 \end{gathered}}{\lnot \Box \Box \bot \land \Box (X_1 \lor X_3) \rightarrow \Box \Box X_1}
```

```math
\mathrm{Unfolded}_Y \vdash \lnot \Box \Box \bot \land \Box \Box X_1 \rightarrow \Box \Box Y_1
```

```math
\mathrm{Unfolded}_Y \vdash (\Box \Box X_1 \land \Box \Box Y_1 \land \lnot \Box \Box \bot) \rightarrow (X_1 \land Y_1)
```

That $Y$ provably halts follows from the goal being provable, which we may assume by Löb's theorem.

```math
\frac{\begin{gathered} \Box \Box \bot \rightarrow (Y_1 \lor Y_3) \end{gathered}}{\Box (\lnot \Box \Box \bot \rightarrow (X_1 \land Y_1)) \rightarrow \Box (Y_1 \lor Y_3)}
```

The step puts the lemmas together: if the goal is provable, it is true.
The lemmas are above the line as they are, not boxdotted, and $F$ and $G$ are left as letters.
With either spelled out the decider times out.

```math
\frac{\begin{gathered} \Box (\lnot \Box \Box \bot \rightarrow (X_1 \land Y_1)) \rightarrow \Box (Y_1 \lor Y_3) \\ \boxdot (\mathrm{T}_3 \rightarrow F) \\ \boxdot G \\ \boxdot (F \land G) \rightarrow (\lnot \Box \bot \rightarrow (X_1 \land Y_1)) \\ \lnot \Box \Box \bot \land \Box (Y_1 \lor Y_3) \land \lnot \Box (X_1 \lor X_3) \rightarrow \boxdot \mathrm{T}_3 \\ \lnot \Box \Box \bot \land \Box (X_1 \lor X_3) \rightarrow \Box \Box X_1 \\ \lnot \Box \Box \bot \land \Box \Box X_1 \rightarrow \Box \Box Y_1 \\ (\Box \Box X_1 \land \Box \Box Y_1 \land \lnot \Box \Box \bot) \rightarrow (X_1 \land Y_1) \end{gathered}}{\Box (\lnot \Box \Box \bot \rightarrow (X_1 \land Y_1)) \rightarrow (\lnot \Box \Box \bot \rightarrow (X_1 \land Y_1))}
```

## X vs a FairBot of tribe 2

The FairBot is $Z$, and its defection trigger is

```math
d_Z = \Box (\Box (X_1 \lor X_3) \prec \Box (Z_1 \lor Z_3))
```

$\mathrm{Game}_Z$ is the definition of X above, with $Z$ for $W$, and these:

```math
\begin{aligned} Z_2 &\leftrightarrow \Box \Box X_2 \preceq d_Z \\ Z_3 &\leftrightarrow d_Z \prec \Box \Box X_2 \\ \lnot Z_1 \end{aligned}
```

$\mathrm{Unfolded}_Z$ is the same with the unfolded definition of X.
It follows from $\mathrm{Game}_Z$:

```math
\mathrm{Game}_Z \vdash X_1 \leftrightarrow (\Box \Box Z_1 \preceq d_\Omega) \land ((d_\mathrm{T} \prec \Box \Box Z_2) \lor (\Box \Box Z_1 \preceq \Box \Box Z_2))
```

```math
\mathrm{Game}_Z \vdash X_2 \leftrightarrow (\Box \Box Z_2 \preceq d_\mathrm{T}) \land ((d_\Omega \prec \Box \Box Z_1) \lor (\Box \Box Z_2 \prec \Box \Box Z_1))
```

```math
\mathrm{Game}_Z \vdash X_3 \leftrightarrow (d_\Omega \prec \Box \Box Z_1) \land (d_\mathrm{T} \prec \Box \Box Z_2)
```

Once $\Omega$ has returned 3, X is a FairBot of tribe 2, with "defect" meaning "play 1 or 3".
$Z$ is one too, given that it never plays 1.
Call the two definitions of a FairBot here $F$, the one for X after the arrow, and $G$, the one for $Z$.

```math
\mathrm{Game}_Z \vdash \Omega_3 \rightarrow (X_2 \leftrightarrow \Box \Box Z_2 \preceq d_\mathrm{T}) \land ((X_1 \lor X_3) \leftrightarrow d_\mathrm{T} \prec \Box \Box Z_2)
```

```math
\mathrm{Unfolded}_Z \vdash (Z_2 \leftrightarrow \Box \Box X_2 \preceq d_Z) \land ((Z_1 \lor Z_3) \leftrightarrow d_Z \prec \Box \Box X_2)
```

FairBot vs FairBot from $F$ and $G$ alone, as in the FairBot post: persistence, the main lemma, and cooperation in $\mathrm{PA}+1$.

```math
F, G \vdash X_2 \rightarrow \Box X_2
```

```math
F, G \vdash Z_2 \rightarrow \Box Z_2
```

```math
F, G \vdash (\Box \Box X_2 \land \Box \Box Z_2 \land \lnot \Box \bot) \rightarrow (X_2 \land Z_2)
```

```math
\frac{\begin{gathered} (\Box \Box X_2 \land \Box \Box Z_2 \land \lnot \Box \bot) \rightarrow (X_2 \land Z_2) \\ X_2 \rightarrow \Box X_2 \\ Z_2 \rightarrow \Box Z_2 \end{gathered}}{\lnot \Box \bot \rightarrow (X_2 \land Z_2)}
```

Lemmas about the real game.
If $\mathrm{PA}+1$ is inconsistent $Z$ halts, if $\mathrm{PA}$ is consistent X doesn't play 3, and X's cooperation is provable if true.

```math
\mathrm{Unfolded}_Z \vdash \Box \Box \bot \rightarrow (Z_2 \lor Z_3)
```

```math
\mathrm{Unfolded}_Z \vdash \lnot \Box \bot \rightarrow \lnot X_3
```

```math
\mathrm{Unfolded}_Z \vdash X_2 \rightarrow \Box X_2
```

Now two cases, assuming two consistency statements.
If $Z$ provably halts and X is not provably playing 2 or 3, then $\Omega$ finds its defection trigger first, so it returns 3, now and provably.

```math
\frac{\begin{gathered} \lnot Z_1 \end{gathered}}{\lnot \Box \Box \bot \land \Box (Z_2 \lor Z_3) \land \lnot \Box (X_2 \lor X_3) \rightarrow \boxdot (d_\Omega \prec \Box \Box Z_1)}
```

```math
\frac{\begin{gathered} \lnot \Box \Box \bot \land \Box (Z_2 \lor Z_3) \land \lnot \Box (X_2 \lor X_3) \rightarrow \boxdot (d_\Omega \prec \Box \Box Z_1) \\ \Omega_3 \leftrightarrow d_\Omega \prec \Box \Box Z_1 \end{gathered}}{\lnot \Box \Box \bot \land \Box (Z_2 \lor Z_3) \land \lnot \Box (X_2 \lor X_3) \rightarrow \boxdot \Omega_3}
```

Otherwise X provably plays 2 or 3.
Then X provably provably plays 2, so $Z$ provably provably plays 2, so both play 2.

```math
\frac{\begin{gathered} \lnot \Box \bot \rightarrow \lnot X_3 \\ X_2 \rightarrow \Box X_2 \end{gathered}}{\lnot \Box \Box \bot \land \Box (X_2 \lor X_3) \rightarrow \Box \Box X_2}
```

```math
\mathrm{Unfolded}_Z \vdash \lnot \Box \Box \bot \land \Box \Box X_2 \rightarrow \Box \Box Z_2
```

```math
\mathrm{Unfolded}_Z \vdash (\Box \Box X_2 \land \Box \Box Z_2 \land \lnot \Box \Box \bot) \rightarrow (X_2 \land Z_2)
```

That $Z$ provably halts follows from the goal being provable, which we may assume by Löb's theorem.

```math
\frac{\begin{gathered} \Box \Box \bot \rightarrow (Z_2 \lor Z_3) \end{gathered}}{\Box (\lnot \Box \Box \bot \rightarrow (X_2 \land Z_2)) \rightarrow \Box (Z_2 \lor Z_3)}
```

The step puts the lemmas together: if the goal is provable, it is true.
The lemmas are above the line as they are, not boxdotted, and $F$ and $G$ are left as letters.
With either spelled out the decider times out.

```math
\frac{\begin{gathered} \Box (\lnot \Box \Box \bot \rightarrow (X_2 \land Z_2)) \rightarrow \Box (Z_2 \lor Z_3) \\ \boxdot (\Omega_3 \rightarrow F) \\ \boxdot G \\ \boxdot (F \land G) \rightarrow (\lnot \Box \bot \rightarrow (X_2 \land Z_2)) \\ \lnot \Box \Box \bot \land \Box (Z_2 \lor Z_3) \land \lnot \Box (X_2 \lor X_3) \rightarrow \boxdot \Omega_3 \\ \lnot \Box \Box \bot \land \Box (X_2 \lor X_3) \rightarrow \Box \Box X_2 \\ \lnot \Box \Box \bot \land \Box \Box X_2 \rightarrow \Box \Box Z_2 \\ (\Box \Box X_2 \land \Box \Box Z_2 \land \lnot \Box \Box \bot) \rightarrow (X_2 \land Z_2) \end{gathered}}{\Box (\lnot \Box \Box \bot \rightarrow (X_2 \land Z_2)) \rightarrow (\lnot \Box \Box \bot \rightarrow (X_2 \land Z_2))}
```

## Löb's theorem

Each step is "the lemmas, and the goal is provable, so the goal".
With $\pi$ for the boxdotted premises of a game, which are provable if true and give the lemmas, and $g$ for its goal, the goal follows:

```math
\boxdot ((\pi \rightarrow \Box \pi) \land (\pi \rightarrow (\Box g \rightarrow g))) \rightarrow (\pi \rightarrow g)
```

So $\mathrm{PA}+2$ proves X and a FairBot of either tribe cooperate, in that tribe's signal.

