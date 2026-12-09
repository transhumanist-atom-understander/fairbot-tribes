FairBot cooperates if there's a proof its opponent cooperates, and defects otherwise.
That "otherwise" clause requires checking for the nonexistence of a proof.
If $\mathrm{PA}$ is consistent, everything is provable, so FairBot cooperates.

I don't really think it should work like that.
But [the paper] defined a class of "modal agents" that work the same way.
There's some sentence that triggers cooperation, cooperate if there's a proof, defect otherwise.

The same principle was generalized to decision problems with more than two options, in the form of [modal UDT](https://www.lesswrong.com/posts/5bd75cc58225bf0670374ed6/an-implementation-of-m).
Modal UDT had a chain of "do something if this statement has a proof, otherwise..."
If $\mathrm{PA}$ is inconsistent, modal UDT recommends the first action in the chain.

Like I said, I didn't think it should work like that, but I couldn't point any specific problem.
But recently [orthonormal](https://www.lesswrong.com/users/orthonormal) told me about a cooperation problem that cannot be solved by any agent, if inconsistency implies some specific action](https://www.lesswrong.com/posts/6885Zg4cZZc6YLhjf/the-problem-with-modal-agents-is-the-first-action).

In this post I'll explain the cooperation problem again.
But I'll also explain how it can be solved, if instead of modal agents, we use provability bots that look simultaneously for both cooperation and defection triggers.
I think these simultaneous search bots make more sense anyway, and previously posted [a simultaneous search FairBot](https://www.lesswrong.com/posts/4Ehdscv6z9avpkmQy/cooperation-with-simultaneous-proof-search).
Now I can point to something they can do that model agents can't, even though it has little to do with my original motivation.

## Two tribes of FairBots

There are two tribes of FairBots, unable to achieve cooperation with each other due to a difference in dialect.
In this part of the world, bots can take three actions: 1, 2, or 3.
Tribe 1 cooperates by taking action 1, and defects by taking action 3.
Tribe 2 also recognizes action 3 as defection, but cooperates by taking action 2.

Our task: design a bot that will cooperate with both tribes.
Sounds simple: it should play 1 with tribe 1, 2 with tribe 2.
But in the modal agent formalism, it doesn't work.

If inconsistency implies action 1, our bot can't cooperate with tribe 2, because they can't prove consistency and thus can't rule out action 1.
Same problem if inconsistency implies action 2.
Neither action can be first in the action ordering inherent to modal agents and modal UDT.

## Simultaneous search bots

I think a proof bot should have both a cooperation trigger and a defection trigger.
It enumerates proofs, checking each one to see if it proves one of the triggers.
The action it takes depends on which trigger it finds first.
I call this "simultaneous search", because we're doing one enumeration, looking simultaneously for two different sentences.

If neither trigger is provable, the search runs forever, and the bot takes no action.
That won't come up in the matches we'll consider.

What if both are provable?
Then the choice depends on the search order.
I'll call that "indeterminate", and focus on what we can prove regardless of search order.
If $\mathrm{PA}$ is inconsistent, then the choice is indeterminate.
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

Its trigger sentences $c_Y$ and $d_Y$ are as given in the simultaneous search FairBot post.
That is: $c_Y$ is $\Box X_1$, and $d_Y$ is $\Box X_3 \prec \Box Y_3$.
You can ignore that for now or read the previous post for an explanation of the notation.

Simliar for $Z$, the FairBot from tribe 2, for which we have $Z_2$ or $Z_3$, depending on if it finds cooperation trigger $c_Z$ or defection trigger $d_Z$.

## The bot that cooperates with both tribes

$X$ iterates over all $\mathrm{PA}$ proofs, looking for proofs of any of _four_ different sentences.

One is a tribe 1-style cooperation condition: we'll call it $c_1$.
If $X$ finds it, it outputs 1.
(Explicitly, for an opponent $W$, it is $\Box W_1$.)

Another is a tribe 2-style cooperation condition, $c_2$.
If $X$ finds it, it outputs 2.
(Explicitly, for an opponent $W$, it is $\Box W_2$.)

Then there are two defection conditions, $d_1$ and $d_2$, and if $X$ finds either of those, it outputs 3.

$d_1$ is simply the defection condition a tribe 1 bot would have.
(That is, $\Box W_3 \prec \Box X_3$.)

And $d_2$ is the defection condition a tribe 2 bot would have.
(That is, $\Box W_3 \prec \Box X_3$.)


