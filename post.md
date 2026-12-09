FairBot cooperates if there's a proof its opponent cooperates, and defects otherwise.
That "otherwise" clause requires checking for the nonexistence of a proof.
If $\mathrm{PA}$ is inconsistent, everything is provable, so FairBot cooperates.

[The paper](https://arxiv.org/abs/1401.5577) defined a class of "modal agents" that work the same way.
There's some sentence that triggers cooperation, cooperate if there's a proof, defect otherwise.

The same principle was generalized to decision problems with more than two options, in the form of [modal UDT](https://www.lesswrong.com/posts/5bd75cc58225bf0670374ed6/an-implementation-of-m).
Modal UDT had a chain of "do something if this statement has a proof, otherwise..."
If $\mathrm{PA}$ is inconsistent, modal UDT recommends the first action in the chain.

I don't think it should work like that, but I couldn't point to any specific problem.
But recently [orthonormal](https://www.lesswrong.com/users/orthonormal) told me about [a cooperation problem that cannot be solved by any agent, if inconsistency implies some specific action](https://www.lesswrong.com/posts/6885Zg4cZZc6YLhjf/the-problem-with-modal-agents-is-the-first-action).

In this post I'll explain the cooperation problem again.
But I'll also explain how it can be solved, if instead of modal agents, we use provability bots that look simultaneously for cooperation and defection triggers.
I think these simultaneous search bots make more sense anyway, and previously posted [a simultaneous search FairBot](https://www.lesswrong.com/posts/4Ehdscv6z9avpkmQy/cooperation-with-simultaneous-proof-search).
Now I can point to something they can do that modal agents can't, even though it has little to do with my original motivation.

## Two tribes of FairBots

There are two tribes of FairBots, unable to achieve cooperation with each other due to a difference in dialect.
In this part of the world, bots can take three actions: 1, 2, or 3.
Tribe 1 cooperates by taking action 1, and recognizes any other action as defection, though they always defect by taking action 3.
Tribe 2 also defects by taking action 3, but cooperates by taking action 2, and thinks action 1 is defection.

Our task: design a bot that will cooperate with both tribes.
Sounds simple: it should play 1 with tribe 1, 2 with tribe 2.
But in the modal agent formalism, it doesn't work.

If inconsistency implies action 1, our bot can't cooperate with tribe 2, because the tribe 2 FairBot can't prove consistency and thus can't rule out action 1.
If inconsistency implies action 2, same problem with tribe 1.

The problem is the action ordering inherent to modal agents and modal UDT.
One of the actions has to be first, but neither choice works for both tribes.

## Simultaneous search bots

I think a proof bot should have both a cooperation trigger and a defection trigger.
It enumerates proofs, checking each one to see if it proves one of the triggers.
The action it takes depends on which trigger it finds first.

I call this "simultaneous search", because we're doing one enumeration, looking simultaneously for two different sentences.
Actually [Vivek Hebbar](https://www.lesswrong.com/users/vivek-1) called it that, and it seemed to make sense to him, so I'm hoping it gets the idea across.

If neither trigger is provable, the search runs forever, and the bot takes no action.
That won't come up in the matches we'll consider.

What if both are provable?
Then the choice depends on the search order.
If $\mathrm{PA}$ is inconsistent, then the choice is indeterminate, in the sense that it depends on proof order.
That's different than with modal agents, for which inconsistency determines a choice.

## Two tribes problem with simultaneous search

We're not going to try to achieve cooperation with the original two tribes of modal agent FairBots.
We're going to consider another two tribes, consisting of [simultaneous search FairBots](https://www.lesswrong.com/posts/4Ehdscv6z9avpkmQy/cooperation-with-simultaneous-proof-search).

Some notation.
I'll call cooperation trigger sentences $c$, and defection trigger sentences $d$, with different subscripts.

Our bot that cooperates with both tribes is $X$.
$X_1$ means it takes action 1, $X_2$ that it takes action 2.

Let bot $Y$ be from tribe 1.
It takes action 1 or 3: $Y_1$ or $Y_3$.

Its trigger sentences $c_Y$ and $d_Y$ are as given in the simultaneous search FairBot post, but with 1 treated as cooperation, and 2 or 3 treated as defection.
That is: $c_Y$ is $\Box X_1$, and $d_Y$ is $\Box (X_2 \lor X_3) \prec \Box (Y_2 \lor Y_3)$.
($\Box A \prec \Box B$ means a proof of $A$ comes before a proof of $B$.)

Similar for $Z$, the FairBot from tribe 2, for which we have $Z_2$ or $Z_3$, depending on if it finds cooperation trigger $c_Z$ or defection trigger $d_Z$.
The triggers treat 2 as cooperation, and 1 or 3 as defection.

## The bot that cooperates with both tribes

$X$ iterates over all $\mathrm{PA}$ proofs, looking for proofs of any of _four_ different sentences.

One is a tribe 1-style cooperation trigger: we'll call it $c_1$.
If $X$ finds it, it outputs 1.
(Explicitly, for an opponent $W$, it is $\Box W_1$.)

Another is a tribe 2-style cooperation trigger, $c_2$.
If $X$ finds it, it outputs 2.
(Explicitly, $c_2$ is $\Box W_2$.)

Then there are two sentences $d_1$ and $d_2$.
They aren't really defection triggers.
When $X$ finds $d_1$, it stops looking for $c_1$, but doesn't immediately defect.
Likewise, finding $d_2$ makes it stop looking for $c_2$.
$X$ outputs 3 only once it has found both.

$d_1$ is simply the defection trigger a tribe 1 bot would have.
(That is, $\Box (W_2 \lor W_3) \prec \Box (X_2 \lor X_3)$.)

And $d_2$ is the defection trigger a tribe 2 bot would have.
(That is, $\Box (W_1 \lor W_3) \prec \Box (X_1 \lor X_3)$.)

This isn't a simultaneous search bot as I defined it before, defined solely in terms of triggers.
You can "canonicalize" it, but that doesn't make it any easier to understand.

In fact, it might be better to think of it in terms of multiple searches.
Like a tribe 1 FairBot, it checks if $c_1$ is before $d_1$.
And like a tribe 2 FairBot, it checks if $c_2$ is before $d_2$.
It defects (action 3) if both a tribe 1 and tribe 2 FairBot would have defected.
If either would have cooperated, it goes with their action, giving priority to whichever cooperation came earlier.

## Proof of cooperation too large to fit in this post

This bot achieves mutual cooperation with FairBots from both tribes.
Furthermore, it defects against DefectBot (which always outputs 3).

We can prove the outcomes of these matches in $\mathrm{PA}+2$.
($\mathrm{PA}+1$ is $\mathrm{PA}$ plus consistency of $\mathrm{PA}$; $\mathrm{PA}+2$ assumes consistency of $\mathrm{PA}+1$).
I want to emphasize that the bot itself is not searching for proofs in $\mathrm{PA}+2$.
This is similar to the modal agent setting, where FairBot searches $\mathrm{PA}$, but we need $\mathrm{PA}+1$ to prove it defects against DefectBot.

I can't really explain the proofs, to be honest.
They're machine checked in my vibecoded decision procedure for $\mathrm{R}^-$, [which is provability logic extended with the comparison predicate](https://doi.org/10.1016/0003-4843(79)90017-2).
Claude broke the argument down into steps which run quickly in the decider, and I suppose I should be able to understand the whole argument by following each of these steps.
But I'm not at the point where I can make an English argument.

But you can see everything that went into the decider on [the GitHub repository for this post](https://github.com/transhumanist-atom-understander/fairbot-tribes).
