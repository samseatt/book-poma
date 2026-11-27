# Chapter 18 local changes and alternatives

Authorized single-pass merge, 26 November 2026. A = error/mechanics; B = precision; C = voice/addition; D = thesis. This record preserves intermediate choices as well as the final manuscript; read entries in order. The unchanged incoming revision log remains in `inputs/line-revision-log.md`.

## 1. A: Restore the contrast in Sam's sentence; no recollection changed.

**Before**

subjects I did not struggle to understand only to endure.

**After**

subjects I did not struggle to understand, only to endure.

## 2. C: Recover the older vignette's deliberate rhythm.

**Before**

The path had been laid out too neatly, too confidently and too externally.

**After**

The path had been laid out. Too neatly. Too confidently. Too externally.

## 3. B: Keep the diagnosis without treating accidental consequences as proof of intent or Goodhart as an exceptionless law.

**Before**

Chapter Δ introduced Stafford Beer's rule, "the purpose of a system is what it does," and Goodhart's law, that a measure turned into a target stops measuring. Together they're the starting point of this lens: a system's real objective is revealed by its behavior, not its mission statement, and the objective it's given is rarely the one it ends up pursuing.

**After**

Chapter Δ introduced Stafford Beer's rule, "the purpose of a system is what it does," and Goodhart's law, that a measure turned into a target can cease to be a good measure. Together they're the starting point of this lens: judge a system's declared objective against its behavior. A repeated outcome needn't have been intended to expose what the system protects, and what it is willing to leave broken.

## 4. B: A goal change is leverage, not an automatic causal guarantee.

**Before**

change the goal, and every loop below it reorganizes.

**After**

change the goal, and the loops below it may have to reorganize.

## 5. B: Real decisions may be inefficient; separate feasibility/efficiency from choosing trade-offs.

**Before**

and the hard part of any real decision is choosing where on that frontier to stand, which is a question of values, not of optimization.

**After**

Reaching that frontier is an engineering problem; choosing where to stand on it is also a question of values.

## 6. B: Repair weighted-sum conditions, scaling, algorithm innocence and the zero-weight inference.

**Before**

Each $f_i$ scores a decision $x$ on one objective, each $w_i$ says how much that objective counts, and the optimizer finds the $x$ with the best total. On a well-behaved frontier, every Pareto point is the winner for some choice of weights, so the optimizer never really decides anything. The weights decide, and the optimizer merely walks to wherever they point.[^v2-c18-scalarization] That's where the values hide: not in the algorithm, which is innocent, but in a column of numbers that someone typed before the algorithm ran. And there's a quieter fact in the same equation. A party with no term in the sum isn't weighted lightly. It's weighted at zero, which, as Chapter 17 showed, is the cheapest number a model can write.

**After**

Each $f_i$ scores a decision $x$ on one objective, each $w_i$ says how much that objective counts, and the optimizer seeks the largest total among the permitted decisions. First the scores need agreed scales: changing dollars to cents mustn't quietly give money a hundred extra votes. Positive weights select Pareto-optimal decisions, but on a dented frontier some good compromises can never win this particular contest.[^v2-c18-scalarization] The weights point; the optimizer walks. Values also hide in what gets scored, what is allowed and how the algorithm searches. The algorithm hasn't earned a certificate of innocence merely by arriving after the decisions. And a party with no term in the sum, no protection in the constraints and no benefit carried by the other terms has no voice in this calculation. That isn't a small weight. It's an omission, which, as Chapter 17 showed, is remarkably cheap.

## 7. C: Add the missing distinction between tradable weights and rights/constraints; carries C8 implications without designing V3 here.

**Before**

This chapter's failure, in that notation, is a failure of proportion.

**After**

Some commitments don't belong in the sum at all. A safety floor or a right of refusal can rule out a decision before its score is calculated. Otherwise enough throughput can purchase permission to injure someone, and the optimizer will produce a receipt. A constraint doesn't enforce itself, but it at least says that some prices aren't offers.

This chapter's failure, in that notation, is a failure of proportion.

## 8. B: Figure describes the unsupported segment, not every nonconvex point.

**Before**

A dent in the frontier contains compromises that no choice of weights can reach. Shapes are illustrative.

**After**

The marked part of the dent contains Pareto compromises that no positive weighted sum can select. Scores are normalized and the shapes are illustrative.

## 9. B: LOS measures vary by facility; 1965 origin checked.

**Before**

letters from A to F measuring how long drivers were delayed at its busiest hour.

**After**

letters from A to F, using measures such as speed, density or, at intersections, driver delay.

## 10. B: Identify the omission in that metric without alleging all road design ignores pedestrians.

**Before**

But a grade built on driver delay counts a walker's time at zero.

**After**

But a grade built only on driver delay doesn't count a walker's time.

## 11. B: Keep the readable mechanism; exact law/adoption/implementation dates and scope in the note.

**Before**

until a 2013 law, in force from 2020, replaced the measure with one that counts how much people have to drive.

**After**

until California changed that test to count how much people have to drive.

## 12. C: C18-2: sharpen the conclusion within the immediately stated CEQA context.

**Before**

For years, in the most populous American state, a safer street could be, on paper, a form of environmental harm.

**After**

California could call a safer street environmental harm because it inconvenienced the cars.

## 13. B: Correct caseboard cross-reference; the geometry is a reading, not a verified LOS design history.

**Before**

where Chapter Δ's Boulevard case took place, was a road of that school:

**After**

where Interlude Δ's Boulevard case took place, had the geometry of that priority:

## 14. B: Use NTSB's final report distance; footnote replaced separately.

**Before**

about 360 feet north of where Elaine

**After**

about 380 feet north of where Elaine

## 15. C: C18-1: preserve the bite, aim it at the arrangement rather than the person killed.

**Before**

and walkers, being animals before they're citizens, mostly read the paving.

**After**

with the asphalt apparently expecting the pedestrian to arbitrate.

## 16. B: No measured objective function establishes literal zero in this case; retain charge for road/sign mismatch.

**Before**

with a bicycle: the party with the least armor and no term in the sum.

**After**

with a bicycle: the party with the least armor. The paperwork could tell her where she ought to have been; it could not make the crossing safe.

## 17. C: Use Kerr's actual examples; send study author/date to note, preserve mechanism and humor.

**Before**

Objectives act through **incentives**, and incentives are where systems quietly betray their stated goals. In 1975, the management scholar Steven Kerr wrote a paper with an unforgettable title, "On the Folly of Rewarding A, While Hoping for B," cataloging institutions that hoped for one behavior while rewarding another: universities that hoped for good teaching while rewarding publications, governments that hoped for long-term planning while rewarding re-election, and hospitals that hoped for care while rewarding procedures.[^v2-c18-kerr] Economists call the general problem the **principal–agent problem**: whenever one party acts on behalf of another, with different information and different interests, the agent's incentives drift from the principal's goals unless they're carefully aligned.

**After**

Objectives act through **incentives**, and incentives are where systems quietly betray their stated goals. The classic title is hard to improve on: "On the Folly of Rewarding A, While Hoping for B." Universities hope for good teaching and reward publications; voters ask for clear commitments and punish the candidate who gets too specific.[^v2-c18-kerr] Economists call one version the **principal–agent problem**: one party acts for another, with different information and different interests. The badge says *on your behalf*. The reward may say something else.

## 18. B: Avoid implying that accountability never reached senior management; DOJ/bank investigation verified.

**Before**

In 2020 the bank paid $3 billion to settle the criminal and civil cases.

**After**

Senior management eventually faced dismissals and clawbacks too. In 2020 the bank paid $3 billion to settle the criminal and civil cases.

## 19. B: An intervention, not passive observation; author names in footnote.

**Before**

In a famous study, Uri Gneezy and Aldo Rustichini watched day-care centers in Israel that began fining parents who picked up their children late.

**After**

Researchers introduced a fine at several day-care centers in Israel for parents who picked up their children late.

## 20. B: Distinguish experimental effect from uniquely proven psychological explanation, without losing the price joke.

**Before**

The fine had turned a moral obligation, not keeping the teachers waiting, into a price, and many parents decided the price was worth paying. A small payment crowded out a social norm.

**After**

The fine could now be read as a price for keeping the teachers waiting. What had looked like an obligation came with a tariff, and lateness proved affordable. The result fits the crowding-out of a social norm; the experiment didn't read each parent's mind.

## 21. B: Fair reading of Friedman's full text; explains objectives versus constraints.

**Before**

and Friedman thought the rules of the game were the place where society should express its other objectives. In the notation above, he set one weight to one and handed every other term to the referee.

**After**

and Friedman required conformity to law and ethical custom, not profit by deception or fraud. In the notation above, profit was the objective; society's other demands were supposed to arrive as constraints.

## 22. B: Critique enforcement and delegated certification without claiming Friedman approved deception.

**Before**

The doctrine has a loophole the size of the referee.

**After**

That arrangement has a vulnerability the size of the referee.

## 23. B: Clarify the tested scenario; not a real aircraft incident.

**Before**

Four of them knew that a company test pilot had taken more than ten seconds to respond to the system, a delay the pilot called catastrophic,

**After**

Four of them knew that, in a simulator scenario, a company test pilot had taken more than ten seconds to respond to an uncommanded MCAS activation, a delay the pilot called catastrophic,

## 24. B: Retain accusation with actual delegated-enforcement mechanism, not a causal doctrine claim.

**Before**

Friedman's sentence assumed someone else wrote the rules of the game. When the profit objective also writes them, the weight on everything else is whatever the scorer says it is.

**After**

This isn't proof that Friedman caused a crash. It's what happens when constraints depend on a referee whose sight and authority have partly been handed to the player. The safety term can remain splendidly intact on paper while the evidence needed to enforce it never leaves the company.

## 25. B: Remove automatic institutional exoneration; avoid an unmeasured objective-function claim.

**Before**

Each of these is sensible. None of them is the patient's recovery.

**After**

These pressures can be counted separately. The patient's recovery cannot be assembled merely by declaring each department successful.

## 26. B: Preserve Sam's reported events/anger; remove invented clinic rationale and causal attribution to waiting; physiology detail remains IΔ.

**Before**

My father's last years were a long seminar in the gap. When he accidentally took an extra dose of a diuretic, the community cardiology clinic advised waiting to see, which is a sensible default for a clinic that sees many anxious patients and few emergencies. The waiting cost the clinic nothing. It cost him several days of falling potassium, and by the time he reached the emergency room, his blood chemistry was in a state no one would have chosen.[^v2-c18-body] On March 11, the right weight was in his own diary and the wrong one was on the hospital's board, and no protocol read the diary. The objective that mattered, the whole man across all his admissions, had no owner in any of the institutions' objective functions. So it fell where unowned duties fall: on the patient himself, a man in his nineties, and on his family, the two parties least able to refuse it and least equipped to be paid for it.

**After**

My father's last years were a long seminar in the gap. When he accidentally took an extra dose of a diuretic, the community cardiology clinic advised waiting to see. For several days the clinic waited; his body didn't. His potassium fell, and by the time he reached the emergency room, his blood chemistry was in a state no one would have chosen.[^v2-c18-body] On March 11, the right weight was in his own diary and the wrong one was on the hospital's board, and no protocol read the diary. The objective that mattered, the whole man across all his admissions, had no one visibly responsible for carrying it across the institutions. So it fell where unowned duties fall: on the patient himself, a man in his nineties, and on his family. The work hadn't disappeared. It had become unpaid.

## 27. C: Keep the exposition on mechanism; Olson in footnote.

**Before**

The economist Mancur Olson showed in 1965 why such goals are so hard:

**After**

The collective-action problem is that

## 28. B: Olson is conditional on incentives and group structure, not a universal size law.

**Before**

and the larger the group, the stronger the temptation and the weaker each person's sense that his own contribution matters.

**After**

and in a large, dispersed group each contribution can look too small to matter.

## 29. B: Avoid absolute necessary condition; sanctions, strong minorities and institutions also matter.

**Before**

a collective objective survives only if enough people believe others are contributing too.

**After**

a collective objective becomes harder to sustain when people believe others are taking a free ride.

## 30. C: Recover two complementary older canon lines; no new anecdote.

**Before**

a reinforcing loop of Chapter 16 running downhill.

**After**

a reinforcing loop of Chapter 16 running downhill. A basket does not hold because every strand is virtuous. Enough strands have to bear load in relation to one another. A civilization that wants more cooperation must make cooperation less stupid.

## 31. B: Moral Foundations Theory is a theory, not a literal measured optimization or exhaustive account.

**Before**

weighted differently by different communities, which is why political opponents often talk past each other: they're optimizing different objective functions, each of which feels obvious from inside.

**After**

given different emphasis by different communities. That offers one account of why political opponents talk past each other: what each treats as worth protecting can feel obvious from inside.

## 32. B: Mark moral-weight analogy rather than mathematical identification.

**Before**

In the equation above, they're arguing about the weights while each side believes it's arguing about the facts.

**After**

In the language of the equation above, they may be arguing about the weights while each side believes it's arguing about the facts.

## 33. B: Modern Ramsey formula's assumptions in note; keep historical quote there.

**Before**

the rate $r$ comes, in the standard account, from a rule Frank Ramsey wrote down in 1928:

**After**

a standard starting point for the rate $r$ is the Ramsey rule:

## 34. B: Define per-capita consumption growth.

**Before**

growing at $g$ per year,

**After**

with consumption per person growing at $g$ per year,

## 35. B: Identify versions and assumptions instead of eternal fixed rates.

**Before**

and arrived at a discount rate of about 1.4 percent. William Nordhaus preferred to read the rate from what markets actually pay, about 4.5 percent over the long run.

**After**

and, with its assumptions about growth, implied a rate of about 1.4 percent. Nordhaus's approach instead sought consistency with market returns; a widely cited comparison of his 2008 model uses about 4.5 percent over the long run.

## 36. B: CO2 not elemental carbon; correct currency base and estimate status.

**Before**

the social cost of a tonne of carbon emitted in 2020 is $485, and at 5 percent it's $32.

**After**

the estimated social cost of a tonne of CO₂ emitted in 2020 is $485, and at 5 percent it's $32, both in 2019 dollars.

## 37. B: SCC outputs are not discount weights; empirical inputs and ethical judgment both present.

**Before**

Neither number is a measurement. Both are weights, and the people they weigh are the purest case of a party with no term in the room.

**After**

Those are model valuations, not measured price tags. Behind them lie weights: judgments about growth, risk and whose welfare counts when. Market returns constrain some of those judgments; they cannot appoint a representative for the unborn.

## 38. B: Pin dated Pew evidence before V2 freeze, do not continually update mythology.

**Before**

by the 2020s, about one in five did.

**After**

in May 2024, 22 percent did.

## 39. B: Delegation was partial, FAA retained legal certification.

**Before**

a manufacturer certify its own airplane

**After**

a manufacturer help certify its own airplane

## 40. A: Fix grammar and identify the mechanism rather than universal person psychology.

**Before**

Atomized people are easier to offload responsibility onto mechanisms;

**After**

Atomization makes it easier for responsibility to fall between people and be handed to mechanisms;

## 41. B: Correct individual-versus-crowd inference; preserve a documented child's help rather than erasing it to fit thesis.

**Before**

Psychologists described the core mechanism long before social media. In 1968, after the murder of a young woman in New York whose cries, newspapers reported, had been heard by many neighbors who didn't help, John Darley and Bibb Latané showed in experiments that the more people witness an emergency, the less likely any one of them is to act.[^v2-c18-bystander] Each assumes someone else will; responsibility diffuses across the crowd until it's no one's. Networks multiply the witnesses into the thousands, and with them, the diffusion. Everybody sees; nobody catches.

**After**

One mechanism long predates social media: **diffusion of responsibility**. In the classic experiments, believing that other witnesses were present reduced a person's likelihood of helping.[^v2-c18-bystander] Each can assume someone else will act. But a lower chance per witness isn't the same as a lower chance that *anyone* helps; real crowds sometimes provide more rescuers. Todd's case wasn't devoid of them. A classmate reported the abusive profile to both Facebook and police.[^v2-c18-todd-trial] That is the harder question for this chapter. Someone saw and tried to catch. What had to connect for that act to become protection?

## 42. B: Avoid idealizing rural accountability or asserting all online relationships lack consequences.

**Before**

The old village could be cruel in its own ways, but it kept one feature the networked crowd rarely preserves: proximity of consequence. People who did harm had to face the harmed, and the community that watched also had to live with what it allowed.

**After**

The old village could be cruel in its own ways, including sheltering the powerful from consequence. But its inhabitants were more likely to meet the people they harmed. A network can distribute an act's reach while thinning the relationships through which someone might answer for it.

## 43. C: Recover older amplifier image within its current argument.

**Before**

The spectator age separates participation from consequence.

**After**

The network did not arrive as a moral basket. It arrived as an amplifier. Wired into a cracked basket, it can make the sound of the break travel farther. The spectator age separates participation from consequence.

## 44. B: Keep author's image, remove unwarranted consensus claim.

**Before**

What isn't debated is that a crowd that watches without catching is a basket with the bottom out.

**After**

A crowd that watches without catching is a basket with the bottom out.

## 45. C: Pay off opening's promised AI return; build on I11/C17 without re-teaching training.

**Before**

## Alice and the Cheshire Cat: Which Way Ought I to Go?

**After**

The AI dream I stumbled toward after that exam inherits this problem. Interlude 11's learner can improve its score without improving the purpose that chose the score. Approval can reward agreement rather than truth; engagement can reward the next click rather than the life beyond it. Chapter 17 caught the machine flattering its questioner. Here the question is who hired the flatterer, what counts as success, and who pays when it succeeds. Intelligence makes a poor substitute for deciding what is worth doing. It can make the substitute remarkably efficient.

## Alice and the Cheshire Cat: Which Way Ought I to Go?

## 46. B: Use judgment's sequence, avoid unsupported inevitability/quotes, keep mechanism and metaphor without blaming children.

**Before**

Amanda Todd's last cards said, "I have nobody. I need someone."[^v2-c18-todd-cards] What she wanted, as far as her cards let anyone say it, was someone: friends, which isn't a place a map can point to. The milieu she lived in counted a friend by a request accepted. That's a signal that costs a stranger nothing to produce, and the stranger produced it. An account using her image as its profile picture had friended her classmates, her mother testified, and a message read at his trial promised her that "if you go to a new school, new BF, new friends, new whatever, I will be there again."[^v2-c18-todd-trial] He named her objective in his threat. That's why changing schools couldn't help: the door wasn't in the school. It was in the place where she kept wanting friends, and the platform's objective had wired that place to anyone who asked in the right format. Each classmate who clicked *accept* lent a stranger the standing of a friend, Interlude 17's confused deputy in a schoolyard. The basket had a monster in it because the basket's own terms had let him in, and "basket sanitation," if the phrase means anything, means objective-function sanitation: what an outer objective admits, through its terms, into the objectives nested inside it.

**After**

Amanda Todd's last cards said, "I have nobody. I need someone."[^v2-c18-todd-cards] What she wanted, as far as her cards let anyone say it, was someone: friends, which isn't a place a map can point to. The platform could record a friend as a request accepted. That wasn't friendship, but it gave a stranger a useful route toward it. An account posing as a teenage boy about to join her school befriended hundreds of people, then changed its profile picture to an intimate image of her.[^v2-c18-todd-trial] Acceptance came first; the weapon arrived through the accepted connection. Changing schools did not by itself sever that route. There is a resemblance to Interlude 17's confused deputy: a relationship acquired for one purpose lent reach to another. The basket had a monster in it because the basket's own terms had let him in, and "basket sanitation," if the phrase means anything, means objective-function sanitation: what an outer objective admits, through its terms, into the objectives nested inside it.

## 47. B: Do not turn each accepted request into a proven cause or allocate architect's burden to children.

**Before**

and she paid for every one they got wrong.

**After**

while the platform supplied the connection more readily than the protection.

## 48. C: Preserve bite, avoid universal empirical prediction outside Alice's proposed test.

**Before**

Where the two disagree, the arrangement usually wins, and the sign's real job becomes deciding whom to blame.

**After**

Where the arrangement defeats the sign, the sign can still have a successful second career deciding whom to blame.

## 49. B: Preserve own objectives/consent; distinguish good defaults from paternalism.

**Before**

A good plan makes the easy route end somewhere worth being.

**After**

A good plan makes worthwhile destinations easy to reach without prescribing the same destination for everybody.

## 50. B: Keep bold design proposal within Alice, not a demonstrated urban-planning law.

**Before**

The best towns are planned in their edges and grown in their nodes.

**After**

Perhaps the best towns are planned in their edges and grown in their nodes.

## 51. B: Relational assurance is a conjecture with insider/capture/exclusion failures; novelty not social graph alone.

**Before**

In a town like that, the two baskets are woven into one: the walker's objective and the town's are, most of the time, the same route. And there a friend is expensive to forge, because friendship is carried in the edges, in shared history and mutual ties, rather than in a single signal at a single node.

**After**

In a town like that, the two baskets can share a weave without having the same destination. Shared history and mutual ties might also make friendship harder to counterfeit than a single signal at a single node. But the village can protect its predator, too. If its weave admits no newcomer and permits no exit, we've merely upholstered Chapter 17's cage.

## 52. B: Keep the wager, distinguish no destination from denied means/capacity; novel focus is who reconciles nested objectives.

**Before**

So here is the wager. A milieu that keeps its fit in signs serves the walker who knows where she's going, because signs are exactly what such a walker needs. It fails the walker who doesn't much care where, because a sign has nothing to say to someone without a destination except *not here*. Most of us are that walker much of the time: the child online, the newcomer to a city, the patient without an advocate, the scroller at midnight, for whom the feed is a Cheshire Cat with infinite patience. You're sure to get somewhere, if you only scroll long enough. The measure of an objective that holds other objectives isn't how well it serves those who arrive with a plan. It's where it delivers those who arrive without one.

**After**

So here is the wager. An enclosing system should carry more of the work of reconciling its objectives with those of the people inside it, instead of sending each person home with instructions. Alice's "I don't much care where" is one version of arriving without a usable map. A patient may care desperately where and still lack the means to get there. A child online, a newcomer to a city, a scroller at midnight: none should have to understand the host's whole machinery before being allowed to fare well in it. The feed is a Cheshire Cat with infinite patience. You're sure to get somewhere, if you only scroll long enough. The measure of an objective that holds other objectives isn't only how well it serves those who arrive with a plan. It's where it delivers those who cannot supply the missing plan themselves.

## 53. B: Repair invalid proxies/confounding, sharpen mechanism-specific prediction and meaningful disconfirmation.

**Before**

The wager can be tested, and it can lose. Pick milieus where aimless and purposeful walkers can be told apart: streets (pedestrians crossing mid-block versus at signals), platforms (users who arrive through a feed versus those who arrive through a search), hospitals (patients with an advocate versus those without). Measure the harm gap between the two kinds of walker. Then compare two families of repair: those that add signs, rules, warnings and terms, and those that rearrange the edges, narrowing the road, changing what the feed connects, giving the whole patient an owner. The wager predicts that harm concentrates on the aimless where fit is posted rather than built, and that rearranging edges closes the gap while adding signs mostly doesn't. If posted rules close the gap as well as rearrangement does, or if the aimless fare no worse where the fit lives in signs, then the town is a romance and the signs were doing their job all along.

**After**

The wager can be tested, and it can lose. Identify people's aims, familiarity and practical ability to navigate *before* observing where they end up; crossing mid-block or arriving without an advocate doesn't make someone aimless. Then compare repairs that explain the existing arrangement with repairs that change its connections: a warning against a safer crossing, a notice against a changed recommendation path, discharge instructions against an assigned handoff that follows the person. Compare people facing similar needs and exposure, count the resources each repair consumes, and measure both harm and the work left to the walker. The prediction is that rearrangement will especially help those least able to supply their own coordination, without narrowing their choices. If clear instructions do as well, if the gain disappears once resources are matched, or if the better outcome requires captivity, the town is a romance and the wager loses.

## 54. B: Avoid automatic rationality; weighted calculation is not uniquely harmful/externalized.

**Before**

A decision whose cost falls on its maker gets made carefully. A decision whose cost is addressed to someone else gets made by weights.

**After**

Carrying a decision's cost doesn't make its maker wise. It makes it harder to count the benefit and send the harm elsewhere.

## 55. B: Consistent with rights/constraints and no literal zero where shared terms protect people.

**Before**

It means writing every affected party into the sum, with a weight someone has to defend in public, since a zero no one typed is still a zero.

**After**

It means giving affected parties standing in the decision: sometimes a weight someone must defend, sometimes a protection that no weight may buy away. An omission no one admits is still an omission.

## 56. B: Discounting contains empirical growth/risk assumptions as well as ethics.

**Before**

an ethical choice dressed as a parameter,

**After**

a parameter carrying ethical choices as well as economic assumptions,

## 57. B: I18 agreement/truth distinction; prevent consensus implying truth.

**Before**

share a record, a decision or a truth without first having to trust one another.

**After**

share a record or a decision without first having to trust every participant. Agreement alone will not make either true.

## 58. B: Check/repair source note meadows; see source-audit.md.

**Before**

[^v2-c18-meadows]: Donella H. Meadows, "Leverage Points: Places to Intervene in a System" (1999).

**After**

[^v2-c18-meadows]: Donella H. Meadows, ["Leverage Points: Places to Intervene in a System"](https://donellameadows.org/archives/leverage-points-places-to-intervene-in-a-system/) (1999). Goals rank third, below paradigms and the ability to transcend paradigms. The purpose-as-behavior rule is a diagnostic lens, not proof that every outcome was intended.

## 59. B: Check/repair source note dorner; see source-audit.md.

**Before**

[^v2-c18-dorner]: Dietrich Dörner, *The Logic of Failure* (1996), chapter on setting goals.

**After**

[^v2-c18-dorner]: Dietrich Dörner, *The Logic of Failure* (English edition, 1996), chapter 3, "Setting Goals." The examples concern vague, implicit, conflicting and shifting goals, not proof that every failure begins there.

## 60. B: Check/repair source note scalarization; see source-audit.md.

**Before**

[^v2-c18-scalarization]: The weighted-sum method of multi-objective optimization. Every minimizer of a positively weighted sum is Pareto-optimal; the converse, that every Pareto point is reachable by some weights, holds when the problem is convex. Points in a non-convex part of the frontier can't be found by any choice of weights, which Figure 18.1 shows as the dent. See Kaisa Miettinen, *Nonlinear Multiobjective Optimization* (1999), and Indraneel Das and J. E. Dennis, "A closer look at drawbacks of minimizing weighted sums of objectives for Pareto set generation in multicriteria optimization problems" (1997), *Structural Optimization* 14: 63–69.

**After**

[^v2-c18-scalarization]: For maximization, a global optimum of a sum with all weights strictly positive is Pareto-optimal. In convex multi-objective problems, supporting nonnegative weights recover efficient points under the usual attainment assumptions; zero weights can also leave ties with dominated points. Nonconvex frontiers can contain unsupported Pareto points that no positive weighted sum selects. Normalization, constraints and the search procedure also matter. See Stephen Boyd and Lieven Vandenberghe, [*Convex Optimization*](https://web.stanford.edu/~boyd/cvxbook/bv_cvxbook.pdf) (2004), §4.7, and Indraneel Das and J. E. Dennis, ["A closer look at drawbacks of minimizing weighted sums of objectives for Pareto set generation in multicriteria optimization problems"](https://doi.org/10.1007/BF01197559) (1997), *Structural Optimization* 14: 63–69. Figure 18.1 is an illustrative constructed example, not measured road-safety data.

## 61. B: Check/repair source note los; see source-audit.md.

**Before**

[^v2-c18-los]: Transportation Research Board, *Highway Capacity Manual*, which grades level of service from A (free flow) to F (breakdown), traditionally by vehicle delay at the peak hour. Check the edition in which LOS was introduced (usually given as 1965) before print.

**After**

[^v2-c18-los]: Highway Research Board, [*Highway Capacity Manual*](https://onlinepubs.trb.org/Onlinepubs/sr/sr87.pdf), Special Report 87 (1965), introduced the A–F level-of-service framework. Measures differ by facility: speed, density and delay are not interchangeable. See Roger P. Roess, ["Level-of-Service Concepts: Development, Philosophies, and Implications"](https://onlinepubs.trb.org/Onlinepubs/trr/1984/971/971-001.pdf) (1984). The criticism here concerns using vehicle service as the dominant objective, not a claim that every traffic engineer uses only delay.

## 62. B: Check/repair source note sb743; see source-audit.md.

**Before**

[^v2-c18-sb743]: California Senate Bill 743 (2013); implementing CEQA Guidelines, section 15064.3, adopted 2018 and in effect statewide from 1 July 2020, replacing automobile delay (LOS) with vehicle miles traveled (VMT) as the primary measure of transportation impact. On the earlier treatment of road narrowing for cyclists and pedestrians as a potential impact, see, e.g., City of Rolling Hills Estates, ["Transportation Impact Analysis – Vehicle Miles Traveled"](https://rollinghillsestates.gov/departments/vehicle-miles-traveled-vmt/-fsiteid-1), and Jamey Volker, Rey Hosseinzade and Susan Handy, *Using Vehicle Miles Traveled Instead of Level of Service as a Metric of Environmental Impact for Land Development Projects* (UC Davis, NCST, 2024).

**After**

[^v2-c18-sb743]: California SB 743 (2013), CEQA Guidelines §15064.3 (adopted 2018; statewide implementation 1 July 2020). Automobile delay generally ceased to be a significant environmental impact under CEQA; vehicle miles traveled became the principal transportation-impact measure for land-use projects. This did not abolish LOS for all planning or every transportation project. See the state [SB 743 FAQ](https://lci.ca.gov/ceqa/sb-743/faq/) and [Caltrans technical fact sheet](https://dot.ca.gov/-/media/dot-media/programs/transportation-planning/documents/sb-743/sb743-factsheet-technical-a11y.pdf).

## 63. B: Check/repair source note median; see source-audit.md.

**Before**

[^v2-c18-median]: National Transportation Safety Board, preliminary report HWY18MH010 (2018) and *Collision Between Vehicle Controlled by Developmental Automated Driving System and Pedestrian, Tempe, Arizona, March 18, 2018*, NTSB/HAR-19/03 (2019), section 1.2.2 on the median: trees, shrubs and brick landscaping in the shape of an X, with four signs warning pedestrians to use the crosswalk at Curry Road, about 360 feet north. Herzberg's family later argued in a notice of claim against the city that the brick pathway was "clearly designed to accommodate people to cross."

**After**

[^v2-c18-median]: NTSB, [*Collision Between Vehicle Controlled by Developmental Automated Driving System and Pedestrian, Tempe, Arizona, March 18, 2018*](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf), HAR-19/03 (2019), §§1.2.1–1.2.2: 45 mph limit; median landscaping with X-shaped brick paving; four signs facing the roadway; crosswalk 380 feet north. Investigators could not determine how Herzberg reached the median. After the crash the city added reverse-facing signs and replaced the brick with rocks. The conflict between the paving and the signs is the author's reading of the arrangement, not a finding about Herzberg's intentions or proof that LOS dictated this road.

## 64. B: Check/repair source note kerr; see source-audit.md.

**Before**

[^v2-c18-kerr]: Steven Kerr, "On the Folly of Rewarding A, While Hoping for B" (1975), *Academy of Management Journal* 18: 769–783.

**After**

[^v2-c18-kerr]: Steven Kerr, ["On the Folly of Rewarding A, While Hoping for B"](https://web.mit.edu/curhan/www/docs/Articles/15341_Readings/Motivation/Kerr_Folly_of_rewarding_A_while_hoping_for_B.pdf) (1975), *Academy of Management Journal* 18: 769–783; [DOI](https://doi.org/10.5465/255378).

## 65. B: Check/repair source note wells; see source-audit.md.

**Before**

[^v2-c18-wells]: U.S. Department of Justice, deferred prosecution agreement and statement of facts, *United States v. Wells Fargo & Company* (February 2020); SEC settlement of the same date. The $3 billion total includes a $500 million civil penalty to the SEC. On the eight-product goal and branches as "stores," and on elderly customers enrolled in online banking without internet access, see the Associated Press coverage of 21 February 2020. The figure of about 5,300 employees dismissed was reported by the bank in September 2016. The DOJ's statement of facts refers to the head of the community bank as "Executive A."

**After**

[^v2-c18-wells]: U.S. Department of Justice, [Wells Fargo settlement](https://www.justice.gov/archives/opa/pr/wells-fargo-agrees-pay-3-billion-resolve-criminal-and-civil-investigations-sales-practices) and [admitted statement of facts](https://www.justice.gov/opa/press-release/file/1251346/dl?inline=), 21 February 2020. The $3 billion includes a $500 million SEC penalty. The statement records more than 5,300 terminations during 2011–2016 and Executive A's awareness of gaming from at least 2004. The board's [2017 investigation](https://www.sec.gov/Archives/edgar/data/72971/000119312517118654/d375947ddefa14a.htm) distinguishes the heavily punished branch staff from belated senior accountability. This does not mean all employees acted under equal coercion or that no executive paid a personal cost.

## 66. B: Check/repair source note gneezy; see source-audit.md.

**Before**

[^v2-c18-gneezy]: Uri Gneezy and Aldo Rustichini, "A Fine Is a Price" (2000), *Journal of Legal Studies* 29: 1–17.

**After**

[^v2-c18-gneezy]: Uri Gneezy and Aldo Rustichini, ["A Fine Is a Price"](https://doi.org/10.1086/468061) (2000), *Journal of Legal Studies* 29: 1–17. The researchers introduced fines in six of ten day-care centers. Lateness rose in the treatment centers and did not fall back when the fine was removed during the study. The authors discuss incomplete contracts and the information conveyed by a fine; the behavior alone does not uniquely establish each parent's motive.

## 67. B: Check/repair source note sandel; see source-audit.md.

**Before**

[^v2-c18-sandel]: Michael J. Sandel, *What Money Can't Buy: The Moral Limits of Markets* (2012).

**After**

[^v2-c18-sandel]: Michael J. Sandel, [*What Money Can't Buy: The Moral Limits of Markets*](https://us.macmillan.com/books/9780374533656/whatmoneycantbuy/) (2012). This is a philosophical argument about market norms, not an empirical law that every payment crowds out care.

## 68. B: Check/repair source note friedman; see source-audit.md.

**Before**

[^v2-c18-friedman]: Milton Friedman, "A Friedman doctrine—The Social Responsibility of Business Is to Increase Its Profits," *New York Times Magazine*, 13 September 1970. The sentence quoted continues: "which is to say, engages in open and free competition without deception or fraud." Friedman attributed it to his *Capitalism and Freedom* (1962).

**After**

[^v2-c18-friedman]: Milton Friedman, ["The Social Responsibility of Business Is to Increase Its Profits"](https://public.websites.umich.edu/~thecore/doc/Friedman.pdf), *New York Times Magazine*, 13 September 1970. The quoted sentence continues by excluding deception and fraud. Earlier in the essay, Friedman explicitly includes ethical custom alongside law. Boeing is used here to examine the enforcement of constraints, not to attribute its decisions causally to reading Friedman.

## 69. B: Check/repair source note max; see source-audit.md.

**Before**

[^v2-c18-max]: U.S. House Committee on Transportation and Infrastructure, *Final Committee Report: The Design, Development & Certification of the Boeing 737 MAX* (September 2020), including the Southwest Airlines agreement of $1 million per aircraft if Level D simulator training were required, the withholding of MCAS information from the FAA, and the knowledge of the test pilot's response by Boeing "authorized representatives." Lion Air Flight 610 crashed on 29 October 2018 and Ethiopian Airlines Flight 302 on 10 March 2019.

**After**

[^v2-c18-max]: U.S. House Committee on Transportation and Infrastructure, majority staff [*Final Committee Report: The Design, Development & Certification of the Boeing 737 MAX*](https://democrats-transportation.house.gov/imo/media/doc/2020.09.15%20FINAL%20737%20MAX%20Report%20for%20Public%20Release.pdf), September 2020: the Southwest agreement for $1 million per aircraft if Level D simulator training became necessary; MCAS/training disclosures; and four Boeing authorized representatives' knowledge of a simulator test with a response exceeding ten seconds. Delegation was partial; the FAA retained certification authority. The Lion Air and Ethiopian Airlines crashes killed 189 and 157 people, respectively.

## 70. B: Check/repair source note body; see source-audit.md.

**Before**

[^v2-c18-body]: Chapter Δ's Body case gives the clinical detail: potassium and likely sodium falling, a metabolic alkalosis, and a glucose above 41 millimoles per liter on arrival. The diary and the board are in Chapter 15.

**After**

[^v2-c18-body]: Interlude Δ's Body case gives Sam's reported clinical detail: potassium and likely sodium falling, metabolic alkalosis, and glucose above 41 millimoles per liter on arrival. The diary and the board appear in Chapter 15. These are the author's observations and recollections; no new records-based reconstruction or causal estimate of the effect of waiting is claimed here. The gap between institutional tasks and responsibility across them is the chapter's systems reading.

## 71. B: Check/repair source note olson; see source-audit.md.

**Before**

[^v2-c18-olson]: Mancur Olson, *The Logic of Collective Action* (1965).

**After**

[^v2-c18-olson]: Mancur Olson, [*The Logic of Collective Action*](https://doi.org/10.4159/9780674041660) (1965). Free riding depends on the distribution of benefits, monitoring, selective incentives and group organization; large groups do not inevitably fail.

## 72. B: Check/repair source note haidt; see source-audit.md.

**Before**

[^v2-c18-haidt]: Jonathan Haidt, *The Righteous Mind* (2012).

**After**

[^v2-c18-haidt]: Jonathan Haidt, *The Righteous Mind* (2012), on [Moral Foundations Theory](https://moralfoundations.org/). Liberty/oppression was a proposed addition to the earlier five-foundation scheme; the framework has continued to change. The objective-function language is this chapter's analogy, not Haidt's claim that moral judgment literally maximizes a measured weighted sum.

## 73. B: Check/repair source note putnam; see source-audit.md.

**Before**

[^v2-c18-putnam]: Robert D. Putnam, *Bowling Alone* (2000).

**After**

[^v2-c18-putnam]: Robert D. Putnam, [*Bowling Alone*](https://robertdputnam.com/bowling-alone/) (2000), on late-twentieth-century U.S. civic participation. The account is historically and geographically bounded, not evidence that all communities or forms of association declined together.

## 74. B: Check/repair source note polarization; see source-audit.md.

**Before**

[^v2-c18-polarization]: Shanto Iyengar et al., "The Origins and Consequences of Affective Polarization in the United States" (2019), *Annual Review of Political Science* 22: 129–146.

**After**

[^v2-c18-polarization]: Shanto Iyengar et al., ["The Origins and Consequences of Affective Polarization in the United States"](https://doi.org/10.1146/annurev-polisci-051117-073034) (2019), *Annual Review of Political Science* 22: 129–146. Affective polarization concerns feelings toward opposing partisans; it is distinct from ideological distance or proof of wholly separate factual worlds.

## 75. B: Check/repair source note ramsey; see source-audit.md.

**Before**

[^v2-c18-ramsey]: Frank P. Ramsey, "A Mathematical Theory of Saving" (1928), *Economic Journal* 38: 543–559. The full sentence says that the paper assumes "we do not discount later enjoyments in comparison with earlier ones, a practice which is ethically indefensible and arises merely from the weakness of the imagination." The rule $r = \rho + \eta g$ is the standard Ramsey formula for the consumption discount rate, with $\eta$ the elasticity of the marginal utility of consumption; Ramsey's own paper set pure time preference to zero.

**After**

[^v2-c18-ramsey]: Frank P. Ramsey, ["A Mathematical Theory of Saving"](https://doi.org/10.2307/2224098) (1928), *Economic Journal* 38: 543–559. Ramsey rejected discounting later enjoyment merely for being later. The simple rule $r=\rho+\eta g$ follows in a deterministic, time-separable welfare model with constant marginal-utility elasticity $\eta$ and consumption per person growing at $g$. Uncertainty, inequality, risk and changing growth complicate it. It is not the complete DICE-2023 discounting model.

## 76. B: Check/repair source note stern-nordhaus; see source-audit.md.

**Before**

[^v2-c18-stern-nordhaus]: Nicholas Stern, *The Economics of Climate Change: The Stern Review* (2006), chapter 2 and its technical annex; William D. Nordhaus, "A Review of the Stern Review on the Economics of Climate Change" (2007), *Journal of Economic Literature* 45: 686–702, which gives Stern's implied real rate as 1.4 percent a year. The 4.5 percent long-term figure for Nordhaus's descriptive approach is from Moritz A. Drupp, Mark C. Freeman, Ben Groom and Frikk Nesje, "Discounting Disentangled" (2018), *American Economic Journal: Economic Policy* 10(4): 109–134. The present values are simple annual compounding over 100 years: $10^9/1.014^{100} \approx \$249$ million and $10^9/1.045^{100} \approx \$12$ million. The values are illustrative and assume a constant rate.

**After**

[^v2-c18-stern-nordhaus]: Nicholas Stern, *The Economics of Climate Change: The Stern Review* (2006), chapter 2 and technical annex: pure time preference 0.1 percent, marginal-utility elasticity 1 and an illustrative consumption-growth assumption around 1.3 percent imply about 1.4 percent. The comparison with Nordhaus's 2008 model's 4.5 percent long-term rate is documented in Moritz A. Drupp et al., ["Discounting Disentangled"](https://doi.org/10.1257/pol.20160240) (2018), *American Economic Journal: Economic Policy* 10(4): 109–134; [author manuscript](https://researchonline.lse.ac.uk/id/eprint/87375/1/Groom__discounting-disentangled--author.pdf). The examples here hold the rates constant: $10^9/1.014^{100}\approx\$249$ million; $10^9/1.045^{100}\approx\$12$ million. Neither author uses these illustrative fixed rates as an unchanging description of every future period.

## 77. B: Check/repair source note dice-rate; see source-audit.md.

**Before**

[^v2-c18-dice-rate]: Lint Barrage and William Nordhaus, ["Policies, projections, and the social cost of carbon: Results from the DICE-2023 model"](https://pmc.ncbi.nlm.nih.gov/articles/PMC10990119/) (2024), *PNAS* 121: e2312030121, sensitivity to constant discount rates: $485 per tonne of CO₂ at 1 percent and $32 at 5 percent, for 2020 emissions. The model's own baseline uses a near-term real return of about 4.5 percent a year, declining over time.

**After**

[^v2-c18-dice-rate]: Lint Barrage and William Nordhaus, ["Policies, projections, and the social cost of carbon: Results from the DICE-2023 model"](https://pmc.ncbi.nlm.nih.gov/articles/PMC10990119/) (2024), *PNAS* 121: e2312030121, table 2. Constant-rate sensitivities for emissions in 2020 are $485 at 1 percent and $32 at 5 percent, in **2019 U.S. dollars per tonne of CO₂**, not per tonne of elemental carbon. The baseline includes risk and precautionary adjustments beyond the simple Ramsey expression; its near-term real return is about 4.5 percent, declining over time.

## 78. B: Check/repair source note trust; see source-audit.md.

**Before**

[^v2-c18-trust]: Pew Research Center, "Public Trust in Government: 1958–2024" (2024). Check the latest figures before print.

**After**

[^v2-c18-trust]: Pew Research Center, [*Americans' Views of Government's Role*](https://www.pewresearch.org/wp-content/uploads/sites/20/2024/06/PP_2024.6.24_role-of-government_REPORT.pdf), 24 June 2024, p. 25: 73 percent in 1958 and 22 percent in May 2024 trusted the federal government always or most of the time. This dated comparison belongs to Volume II's pre-March-2026 view.

## 79. B: Check/repair source note todd; see source-audit.md.

**Before**

[^v2-c18-todd]: Amanda Todd died on 10 October 2012. In 2022, a Dutch man, Aydin Coban, was convicted in British Columbia of extortion, harassment and other offenses against her. If you or someone you know is struggling or thinking about suicide, help is available: in Canada and the United States, call or text 988; young people in Canada can also reach Kids Help Phone at 1-800-668-6868 or by texting 686868. Elsewhere, see [findahelpline.com](https://findahelpline.com). Check these numbers before print.

**After**

[^v2-c18-todd]: [*R. v. Coban*, 2022 BCSC 1810](https://www.bccourts.ca/jdb-txt/sc/22/18/2022BCSC1810.htm), sentencing reasons, §§1, 47–48: Amanda Todd's video was posted 7 September 2012; she died on 10 October. Coban was convicted of five offenses arising from his exploitation and harassment of her. The chapter does not assign a single cause to her death. If you or someone you know is struggling or thinking about suicide, support is available in Canada: call [988](tel:988?oai_link_source=model_response_hotline), text [988](sms:988?oai_link_source=model_response_hotline), or visit [988.ca](https://988.ca/?oai_link_source=model_response_hotline). Elsewhere, contact a local crisis service.

## 80. B: Check/repair source note bystander; see source-audit.md.

**Before**

[^v2-c18-bystander]: John M. Darley and Bibb Latané, "Bystander intervention in emergencies: Diffusion of responsibility" (1968), *Journal of Personality and Social Psychology* 8: 377–383. Later investigations found that newspaper accounts of the Kitty Genovese case exaggerated the number and passivity of witnesses.

**After**

[^v2-c18-bystander]: John M. Darley and Bibb Latané, ["Bystander intervention in emergencies: Diffusion of responsibility"](https://pubmed.ncbi.nlm.nih.gov/5645600/) (1968), *Journal of Personality and Social Psychology* 8: 377–383; Peter Fischer et al., ["The bystander-effect: A meta-analytic review"](https://pubmed.ncbi.nlm.nih.gov/21534650/) (2011). Individual-level inhibition does not imply group-level nonintervention. Richard Philpot et al., ["Would I be helped? Cross-national CCTV footage shows that intervention is the norm in public conflicts"](https://pubmed.ncbi.nlm.nih.gov/31157529/) (2020), found that more witnesses increased the chance of at least one intervention. None of these studies alone establishes how an online report becomes effective protection.

## 81. B: Check/repair source note haidtdebate; see source-audit.md.

**Before**

[^v2-c18-haidtdebate]: Jonathan Haidt, *The Anxious Generation* (2024); for skeptical reviews, see, e.g., Candice L. Odgers, "The great rewiring: is social media really behind an epidemic of teenage mental illness?" (2024), *Nature* 628: 29–30.

**After**

[^v2-c18-haidtdebate]: Jonathan Haidt, *The Anxious Generation* (2024); Candice L. Odgers, ["The great rewiring: is social media really behind an epidemic of teenage mental illness?"](https://www.nature.com/articles/d41586-024-00902-2) (2024), *Nature* 628: 29–30. This dispute concerns broad causal and population-level claims; it does not put the documented abuse of an individual in doubt.

## 82. B: Check/repair source note carroll; see source-audit.md.

**Before**

[^v2-c18-carroll]: Lewis Carroll, *Alice's Adventures in Wonderland* (1865), chapter 6. The narration continues: "Alice didn't think that proved it at all."

**After**

[^v2-c18-carroll]: Lewis Carroll, *Alice's Adventures in Wonderland* (1865), chapter VI, "Pig and Pepper"; wording checked against the [1866 text](https://en.wikisource.org/wiki/Alice%27s_Adventures_in_Wonderland_(1866)/Chapter_6). The narration continues: "Alice didn't think that proved it at all." The Cat as an enclosing system is the author's reading. The grin itself belongs to Chapter 14's inquiry.

## 83. B: Check/repair source note todd-cards; see source-audit.md.

**Before**

[^v2-c18-todd-cards]: The final cards of Amanda Todd's video, posted 7 September 2012, as reported by Global News, CBC and others: "I have nobody. I need someone."

**After**

[^v2-c18-todd-cards]: [*R. v. Coban*, 2022 BCSC 1810](https://www.bccourts.ca/jdb-txt/sc/22/18/2022BCSC1810.htm), §47, transcribes the video's closing cards, including "I have nobody" and "I need someone."

## 84. B: Check/repair source note todd-trial; see source-audit.md.

**Before**

[^v2-c18-todd-trial]: Testimony of Carol Todd, *R. v. Coban*, B.C. Supreme Court, June 2022, on the "Austin Collins" profile that used a topless image of Amanda as its profile picture and had friended her classmates (reported by CBC, Global News and the Canadian Press); the Crown's opening statement, quoting a message sent through Facebook in the fall of 2011 (CTV News, 6 June 2022). The jury found Coban guilty in August 2022.

**After**

[^v2-c18-todd-trial]: [*R. v. Coban*, 2022 BCSC 1810](https://www.bccourts.ca/jdb-txt/sc/22/18/2022BCSC1810.htm), §§31–34. On 4 November 2011, the "Austin Collins" account posed as a boy about to attend Todd's school, befriended hundreds, and **then** changed its profile image. A grade-eight peer reported the page to Facebook and police (§32). This sequence, not a claim that all peers were passive or that every accepted request caused harm, grounds the chapter's interpretation of the connection machinery.

## 85. A: Record verified scope without claiming rereads of every whole book.

**Before**

<!-- SOURCE NOTES: verify each before print. -->

**After**

<!-- SOURCE NOTES: editorial source review 2026-11-26; scope and remaining edition-level checks in the Chapter 18 adoption packet. -->

## 86. A: Fix replacement-boundary punctuation.

**Before**

worsening another, Reaching

**After**

worsening another. Reaching

## 87. B: Match supporting-line geometry.

**Before**

the optimizer slides that line outward until it touches the frontier,

**After**

the optimizer slides that line toward higher scores until its last feasible contact,

## 88. C: Keep explanatory limit in the source note, without interrupting the prose.

**Before**

The result fits the crowding-out of a social norm; the experiment didn't read each parent's mind. 

**After**



## 89. C: Keep the disclaimer in the footnote; restore the direct mechanism in the main text.

**Before**

This isn't proof that Friedman caused a crash. It's what happens when constraints depend on a referee whose sight and authority have partly been handed to the player.

**After**

Constraints fail when the referee's sight and authority have partly been handed to the player.

## 90. C: Retain the verified vivid threat and the original insight; its source is pretrial CBC reporting, not the sentencing paragraph.

**Before**

Acceptance came first; the weapon arrived through the accepted connection. Changing schools did not by itself sever that route.

**After**

Acceptance came first; the weapon arrived through the accepted connection. A threat reproduced in the reporting promised her that "if you go to a new school, new bf, new friends, new whatever, I will be there again." He named her objective in his threat. Changing schools did not by itself sever that route.

## 91. B: Source the preserved quotation and avoid attributing it to a court passage that does not contain it.

**Before**

This sequence, not a claim that all peers were passive or that every accepted request caused harm, grounds the chapter's interpretation of the connection machinery.

**After**

The quoted threat is reproduced in CBC's ["Amanda Todd suicide: RCMP repeatedly told of blackmailer's attempts"](https://www.learningtoendabuse.ca/docs/rdsvfiles/LEARN%20MORE%2036a.pdf) (2013; report preserved by Western University). The connection machinery is the author's interpretation; it does not make every peer passive or every accepted request a cause of harm.

## 92. B: Attach exact provenance for details the DOJ statement does not enumerate.

**Before**

This does not mean all employees acted under equal coercion or that no executive paid a personal cost.

**After**

The eight-product goal also appears in the [Senate hearing record](https://www.govinfo.gov/content/pkg/CHRG-114shrg23001/html/CHRG-114shrg23001.htm) (20 September 2016); the elderly customers enrolled online without internet access are described in the [Associated Press settlement report](https://www.kcra.com/article/wells-fargo-pay-3-billion-to-resolve-probes-into-fake-accounts/31048731) (21 February 2020).

## 93. A: Remove dangling reference after local revision.

**Before**

Much of what this chapter found is the second kind,

**After**

Much of what this chapter found put the benefit at one address and the harm at another,

## 94. A: A decision can be sound or legitimate rather than true.

**Before**

Agreement alone will not make either true.

**After**

Agreement alone will not establish truth.

## 95. B: Pin verified source date and quote normalization.

**Before**

(2013; report preserved by Western University).

**After**

(15 November 2013; report preserved by Western University; message spelling expanded).

## 96. A: Mark added passage provenance.

**Before**

The AI dream I stumbled toward after that exam inherits this problem.

**After**

<!-- AI draft, 2026-11-26 (Codex addition): pay off the opening's AI promise through the existing I11/C17 mechanisms. -->
The AI dream I stumbled toward after that exam inherits this problem.
