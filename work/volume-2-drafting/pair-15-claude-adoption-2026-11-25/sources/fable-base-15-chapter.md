![](../assets/shared/chapter-arrow.png)

<!-- AI-assisted: revised from Sam's draft; Sam's own lines kept wherever they survived; awaiting Sam's pass -->

CHAPTER 15

# The Unstrung Bow

*The Shielded Compass of Collective Meaning*

*OBSERVABILITY*

> "Almost every problem that you come across is befuddled with all kinds of extraneous data... and if you can bring this problem down into the main issues, you can see more clearly what you're trying to do." --- **Claude Shannon**

The anthem had stopped. Silence filled the covered auditorium, an overwhelming, deafening hush. Hundreds of students stood in rows across the tiers of that grand assembly hall, the whole place still as stone. The principal, towering like a Godfather figure, was on his feet, his finger pointing straight at me.

I had been smiling. Caught up in the electricity of a new friendship, I hadn't yet learned the unspoken protocol: that during the anthem, you stand eyes forward, stone-faced and steady. No one had told me the rules of the charade. I kept smiling, fatally waiting for him to smile back, as if the environment and its inert, nonhuman demands could simply be attenuated into the background, filtered out as noise by some internal Butterworth filter I thought would protect me. The other kid knew better. He knew the decorum. He looked ahead and sang on, while I stood there oblivious, until the anthem screeched to a halt and the hush fell over us like a weight.

### The Sting That Froze Time

I was called up. I know that feeling now; perhaps that was the day I encoded the qualia for it, the precise, jagged pattern of public exposure. I don't remember my legs moving. I only remember navigating a sea of silence, my body a lone signal tracked by a thousand eyes in a cold, collective lock-on. It was my first walk of shame.

The principal's voice cut the air like static. He said I had disgraced the school and shamed the assembly. Then his hand swung, one slap, hard, loud and stinging, across one cheek, and in one continuous motion his other hand swung back across the other. His arms moved with a practiced, automated precision. I was stunned, numb, lost inside the shock of it.

I remember being sent back to my place. I remember the whole school being ordered to sing the anthem again, a collective punishment for what I had done. I remember feeling that something inside me had cracked. From that day on, school felt hollow. Unity, Faith and Discipline, the words printed on banners and repeated in assemblies, felt like pure noise, empty of any signal.

It wasn't only my blindness that led to that moment. The system was blind too: blind to my newness, my confusion, my innocence, my sensitivity. It couldn't resolve my signal. It acted on its rules, its rigid patterns, its expectations. I was caught in the gears of a machine that saw the breach, not the child.

### The Memory That Lingered

Afterward, life went on, but the event became a lingering frequency. Boys would come up to me, eyes wide, and ask, "Are you the one who got slapped in the assembly?" They weren't mocking; they sounded almost impressed, as if they were examining the wreckage of a crash. That strange, unwanted fame stuck to me, a second skin I couldn't fully molt. Over the years, its intensity faded, but the resonance never quite left. It wasn't the kind of legend I wanted, but it was the one the system assigned me. And from then on, a quiet, insistent voice in me kept asking why systems act before they truly see.

That moment taught me that there are times we're blind to the world, and times the world is blind to us, and when the two darknesses collide, the result isn't just confusion. It's a scar that redraws the map of who we are.

## Systems That Act Before They See

What happened in that auditorium was small enough to be forgotten by the institution and large enough to be remembered by the child. That asymmetry is the subject of this chapter.

A system can't attend to everything, so it learns patterns. Stand here. Face forward. Sing this. Patterns are efficient: they reduce ambiguity and let institutions move at scale without rediscovering reality every morning. But patterns aren't perception. They're guesses that worked often enough to be hardened into rules. When reality arrives in a form the rule wasn't built to read, the system has a choice: pause and sense, or act and punish. Systems under pressure, or too proud to admit uncertainty, tend to choose the second. A hospital sees the number before the mechanism. A bureaucracy sees the form before the life. A market sees the metric before the damage. A platform sees the click before the person.

The principal didn't ask what state the child in front of him was in, and he had no way to find out quickly if he'd wanted to. There was no channel in that hall for newness, awkwardness, temperament or joy misplaced by context. There was only decorum, breach and correction. The system registered a deviation and went straight to action. It had a rule. It didn't have enough sight. And when a system can't infer what's inside, it governs what's outside: it becomes ritualistic, compliance-driven and punitive, acting on posture rather than meaning and on appearance rather than cause. That's why observability is a moral question as well as a technical one.

Chapter 14 asked what happens when the cause that shapes an outcome was buried before the frame was drawn. This chapter asks the next question. Once a system is looking at what it can in fact observe, how well can it read the traces in front of it? Which signals leak out of its internal state, which arrive in time, which drown in noise, which are replaced by flattering stand-ins, and what happens when institutions, unable to see clearly, decide to act anyway?

## The Systems Lens: Observability, Signals and the Violence of Guessing

The word *observability* has a precise meaning in engineering, and it's worth starting there. In 1960, the engineer Rudolf Kálmán, working on the control systems that would guide rockets and aircraft, defined a system as **observable** if its complete internal state can be reconstructed from its outputs over time.[^v2-c15-kalman] A system's state is everything you'd need to know to predict its future: the positions and velocities of a spacecraft, the temperatures throughout a reactor. You can almost never measure the state directly. You measure outputs, a few sensors here and there, and infer the rest. Kálmán showed that some systems can't be fully inferred, however long you watch: they have "unobservable modes," internal behaviors that leave no trace in any output you're measuring. A tank can be quietly leaking from a compartment no sensor touches, while every gauge reads normal. The same year, he published the filter that bears his name, the method the Boulevard's car uses to track a pedestrian: a way of combining a model's predictions with noisy measurements to estimate a state that can't be seen directly.

That framing applies far beyond machines. A body's state includes its fluid balance, its kidney reserve and the pressure in its veins; a clinician observes a weight, a creatinine level and a chest X-ray. A society's state includes its trust, its grievances and its slack; its government observes polls, crime figures and GDP. A child's state includes newness, confusion and joy; the principal observed a smile. In every case, the question is the one Kálmán asked: can the state that matters be reconstructed from the outputs being measured? Often the answer is no, and the danger isn't that the system knows it's blind, but that it doesn't. <!-- AI draft, 2026-11-22. -->Chapter 12 asked which variables would show the arrow had moved; Chapter 13 described the holons a macrostate summarizes. Observability is the question that joins them: can the state of the holons, the ones that matter, be reconstructed from what the milieu has decided to watch?<!-- End AI draft 2026-11-22. -->

Three failures combine to make a system blind.

The first is **low observability proper**: the relevant state simply leaves no trace in what's being measured. My father's March 11 is the clearest case I know. The real state, a weight already past the point of kidney injury, was recorded correctly in his own diary and wrongly on the hospital's board. The hospital's machinery observed the board. The state that mattered was outside its outputs.

The second is **noise and the channel**. Claude Shannon showed in 1948 that every channel carrying information has a capacity, a maximum rate at which information can get through reliably, set by its bandwidth and by the ratio of signal to noise:

$$C = B \log_2\!\left(1 + \frac{S}{N}\right)$$

Lower the signal or raise the noise, and less gets through, however clever the receiver.[^v2-c15-shannon] Human systems manufacture noise: ritual, theater, volume, outrage, paperwork, the constant hum of institutions performing their own normality. A civilization can drown in data while starving for signal.

The third is **sampling**. A signal measured too rarely can't be reconstructed at all. The sampling theorem associated with Harry Nyquist and Shannon says that to capture a signal faithfully, you must sample it at least twice as fast as the fastest change in it; sample more slowly, and the fast changes don't just disappear, they masquerade as slower ones, an effect called aliasing.[^v2-c15-nyquist] A wagon wheel in an old film seems to spin backward for exactly this reason. Institutions alias constantly. An annual review samples a year; a checkup samples a decade of decline in a handful of visits; vital signs taken every four hours miss what happens in between. A patient drifting into trouble over two hours, sampled every four, can look perfectly stable on the chart.

And then there's the step that turns blindness into harm: **premature actuation**, acting on a guess as if it were knowledge. The cybernetics of Chapter 11 assumed that sensing and acting form a loop: measure, compare, act, measure again. Cut the loop short, and acting becomes guessing with consequences. That's the violence in this section's title. Not that uncertainty exists, but that systems treat it as an insult rather than a design constraint.

Donella Meadows, in her list of the places to intervene in a system, ranked missing information flows near the top: restoring a piece of feedback to the place where decisions are made is one of the most powerful changes you can make, and one of the cheapest. Her favorite example came from the Netherlands, where, in a development of otherwise identical houses, some had their electricity meters in the front hall and others in the basement. The houses with meters in plain sight used about a third less electricity.[^v2-c15-meadows] Nothing was forced. The information simply reached the people deciding.

### Practices that see

Systems thinkers and safety researchers have also learned how to build institutions that see better, and three ideas are worth carrying through this volume.

Stafford Beer, whose dictum "the purpose of a system is what it does" appeared in Chapter Δ, designed organizations on the model of a nervous system, and gave them what he called an **algedonic channel**, from the Greek for pain and pleasure: a direct line by which an alarm at the bottom of an organization can reach the top immediately, bypassing the ordinary layers of reporting that filter and delay it.[^v2-c15-beer] A hospital's rapid-response team, which any nurse can summon if a patient looks wrong, is an algedonic channel. So is a factory's andon cord, which Chapter 6 met. <!-- AI draft, 2026-11-22. -->Chapter 12's Alice asked whether a system keeps its routes to correction alive, people who can interrupt the tea; an algedonic channel is one of those routes, built on purpose.<!-- End AI draft 2026-11-22. -->

The organizational researchers Karl Weick and Kathleen Sutcliffe studied institutions that operate dangerous technology with remarkably few accidents, such as aircraft carriers, nuclear plants and air-traffic control, and found that these **high-reliability organizations** share habits of attention: a preoccupation with failure, treating every near-miss as information rather than as proof of safety; a reluctance to simplify interpretations; sensitivity to what's happening on the front line, now; and deference to expertise, so that whoever knows the most about a problem makes the call, regardless of rank.[^v2-c15-weick] Each habit is a way of keeping weak signals alive.

And Dietrich Dörner, whose players ran their simulated worlds into ruin, found that the failures sorted themselves by how players gathered information. Some gathered too little and acted at once, on a few salient numbers. Others gathered too much and drowned in it, postponing action indefinitely. The players who succeeded asked more questions at the start, checked the effects of what they'd done and kept revising their picture of the world.[^v2-c15-dorner] Observability, in his experiments, wasn't a property of the world alone. It was a skill.

## The Science of Blindness

Human beings come to observability with a particular set of strengths and weaknesses, and much of the chapter's subject lives in them.

Attention is selective by design. In 1999, the psychologists Daniel Simons and Christopher Chabris asked people to watch a video of students passing basketballs and to count the passes made by one team. About half of them failed to notice a person in a gorilla suit who walked through the middle of the scene, stopped, thumped their chest and walked off.[^v2-c15-gorilla] The brain doesn't record everything in front of it and then decide; it samples what its current task says matters, and much else never arrives. Daniel Kahneman named the resulting confidence "what you see is all there is": we build the most coherent story we can from the information at hand and rarely ask what's missing.[^v2-c15-kahneman]

Every act of detection is also a trade-off, which signal detection theory, developed for radar operators during the Second World War, makes precise.[^v2-c15-sdt] A detector, whether a radar operator, a radiologist or a principal, must set a threshold for deciding that something is there. Set it low, and you catch more true signals and raise more false alarms; set it high, and you raise fewer false alarms and miss more true signals. No threshold eliminates both kinds of error; the only way to reduce both at once is to improve the detector's sensitivity, its ability to tell signal from noise in the first place. The principal's threshold for disrespect was set very low, and he had no sensitivity at all to the difference between disrespect and newness. Every smile was an alarm.

Organizations add a further layer: they can train their own members not to send signals. The organizational scholar Amy Edmondson found that hospital teams with better leadership reported *more* medication errors, not because they made more, but because their members felt safe enough to report them; teams where reporting led to blame looked safer on paper and were less safe in fact.[^v2-c15-edmondson] <!-- AI draft, 2026-11-22. -->It's the twist Chapter Δ's Alice flagged: a healthier reporting culture first shows up as more reported errors, and on a dashboard, visibility can look like danger.<!-- End AI draft 2026-11-22. --> When reporting pain leads to dismissal, people hide pain. When reporting risk leads to blame, people hide risk. When a child's smile is treated as misconduct, the child learns not obedience, but signal suppression. A system can look calm precisely because it has trained the relevant state not to surface. That isn't stability. It's observability failure by intimidation, the third kind of remainder Chapter Δ named: not a detail left out, but a channel closed.

## Two Cases Under the Lens

The caseboard's first two specimens were told in Interlude Δ as mechanisms speaking for themselves. Here, the lens can do its work on them.

### Tempe, as a failure of observation

Read through this chapter, the Tempe crash is a sequence of observability failures, each with a name. The car's sensors **detected** Elaine Herzberg about five and a half seconds before impact, which was enough time to stop. Detection wasn't the problem. **Estimation** was. The software couldn't decide what she was. It classified her as a vehicle, then as an unknown object, then as a bicycle, switching back and forth, and each time the classification changed, it discarded what it had predicted about her path and started again, so it never concluded that she was crossing into its lane. In Kálmán's terms, the state that mattered, a person crossing the road, was present in the outputs but never reconstructed, because the estimator kept resetting itself. And its designers hadn't taught it to expect pedestrians outside crosswalks, so its model of the world had no place for what it was seeing.

Then came the **threshold**. Uber's engineers had suppressed the system's ability to brake hard on its own, because it produced too many false alarms, sudden stops for things that turned out to be harmless, which made the ride erratic. In signal detection terms, they moved the criterion: fewer false alarms, at the price of more misses. The factory-installed emergency braking from the car's manufacturer had been switched off as well. And the last line of defense was a human operator, asked to watch a machine that rarely needed her, who was looking at her phone. The psychologist Lisanne Bainbridge described the trap in 1983, in a paper called "Ironies of Automation": the more reliable an automated system becomes, the less practiced and less attentive its human supervisor, so the human is least ready at exactly the rare moment the automation fails.[^v2-c15-bainbridge] The National Transportation Safety Board's investigation found failures at every one of these layers, and in the company's safety culture and the state's oversight around them.[^v2-c15-ntsb] No single sensor failed. The system as a whole couldn't see.

### The Body, across its admissions

My father's admissions were, again and again, failures of the same kind. His real state lay mostly in variables no one measured directly. The pressure in his veins, which drove the congestion of his liver, gut, kidneys and airways, was never tracked as a variable in its own right, though bedside ultrasound can estimate it, and emergency physicians now combine such measurements into a score of venous congestion. Instead, the hospital observed downstream outputs (liver tests, a chest X-ray, a cough, a creatinine level), each of which a different specialty read as a different disease. The state was observable, in Kálmán's sense, but only if someone combined the outputs and reasoned back to the venous pressure behind them. The respirologist who read the same X-ray together with the blood counts and the missing fever did exactly that in thirty seconds. The hospitalist, reading the X-ray alone, couldn't.

Sampling failed too. Weights taken once a day can't capture fluid shifting over hours, and a single weight, recorded wrongly, became the whole of the hospital's knowledge on March 11, with no second sensor to contradict it except an old man's diary, which no protocol read. Some signals were never sampled at all: ammonia, which no one measured because my father lacked the two labels that would have triggered the test. And the threshold for alarm was set by a population of much younger patients, so that a frail ninety-three-year-old's "normal" creatinine, flattered by wasted muscle, raised none. Each of these was a reasonable practice for the typical patient. Together, they made the patient in front of them unobservable.

## When the Blind Lead the Blind

A badly sensing institution is dangerous. A badly sensing society is worse, because the blindness runs in both directions: the institution misreads the person, the person misreads the institution, and each treats the other's distorted behavior as confirmation. Police approach a neighborhood expecting threat, and the neighborhood receives police expecting contempt. A bureaucracy reads confusion as noncompliance, and the citizen reads procedure as hostility. A school reads silence as discipline or defiance, and a child reads adult order as arbitrary weather.

James C. Scott, whom Chapter 8 met, showed how states see their people through simplifications built for administration: surnames, maps, censuses, standardized plots of land.[^v2-c15-scott] Those simplifications make a population legible to the state, but legibility isn't understanding, and the people who don't fit the categories become, in the state's eyes, noise. The Ballot case met this at the border: an apparatus that read a record in place of a person, and had no drawer for the one standing at the booth. The Boulevard met it at night in Tempe: a perception system that couldn't decide what the shape crossing the road was, and discarded its history each time it changed its mind. In both, the machine wasn't malicious. It was observing what it had been built to observe, and the person in front of it wasn't in the frame.

## The Cost of Acting on Proxies

When a system can't observe the state it cares about, it reaches for stand-ins: attendance for learning, compliance for understanding, engagement for meaning, revenue for value, visible order for internal coherence, a charted number for a living mechanism. Some proxies are necessary; no institution can govern without summaries. But once a summary is forgotten as a summary, observability curdles into theater. Chapter Δ named the result through Goodhart and Campbell: the measure, once targeted, stops measuring. Here the point is about sight. A proxy lets an institution appear informed while remaining observationally poor, and the substitution flatters everyone involved.

The Body case shows how that happens in practice. A glucose reading of 41 in a man in metabolic distress is a real number. But the number was read as a disease, diabetes, rather than as an output of a state, a potassium-driven collapse of insulin release, and the treatment followed the proxy. A weight read as fluid status, a creatinine read as kidney function in a man losing muscle and a shadow read as pneumonia were all proxies standing in for states no one measured directly. The problem wasn't too little data. It was misplaced salience: the most legible variable treated as the most important one.

And proxies deform what they measure. Teachers teach to the test; employees work to the dashboard; patients learn which symptoms get attention. Over time, a system governed by bad indicators produces the very simplifications its indicators were built to read, and blindness becomes infrastructure.

## Weak Signals, Loud Events

Systems that can't observe well tend to ignore the weak signal and then overreact to the loud event. A weak signal is modest, ambiguous and often inconvenient. It asks for patience, context and another look, and the system, preferring certainty, neglects it. The child is awkward, not yet a problem; the patient is drifting, not yet crashing; the community is alienated, not yet in revolt. Then the weak signal compounds, crosses a threshold and becomes public, categorical and expensive.

<!-- AI draft, 2026-11-22. -->Chapter 3 lived through the loss of Challenger as an upheaval, and Chapter Δ has already told how its O-ring erosion, seen on earlier flights, was redefined again and again as acceptable risk, the normalization of deviance.[^v2-c15-vaughan] Read through this chapter's lens, the story is about a weak signal that was sensed perfectly well. The erosion was measured, photographed and discussed. What failed was its interpretation, worn down one safe return at a time, until the freezing January morning when the conditions changed and the deviance became a catastrophe. A signal can be observed and still be unobservable to the institution reading it, if every reading is filtered through the last time it didn't matter.<!-- End AI draft 2026-11-22. --> Distinguishing local fluctuation from drift, drift from trend, and trend from the early edge of a regime change is hard. It demands sensors, memory, context, sampling discipline and, above all, a culture that tolerates uncertainty long enough not to destroy the early messenger.

## Alice and the Queen of Hearts: Sentence First, Verdict Afterwards

*The conjecture, in one line: a system that can't see clearly will often decide first and gather evidence afterward, and the evidence it gathers will be shaped by the decision.*

<!-- Initial ideas for Sam to develop. -->

Wonderland's Queen of Hearts has one response to almost everything: "Off with their heads!" At the trial of the Knave of Hearts, accused of stealing the tarts, the King asks the jury for its verdict before any evidence has been heard, and when the evidence finally arrives, it's a letter in no one's handwriting, unsigned and full of verses that mean nothing, which the King declares the most important evidence yet. The Queen settles the matter: "Sentence first, verdict afterwards." "Stuff and nonsense!" says Alice, and the court collapses into a pack of cards.[^v2-c15-carroll] <!-- AI draft, 2026-11-22. -->It's the same trial at which, in Chapter Φ, the King invented Rule Forty-two on the spot and called it the oldest rule in the book. There, Alice wondered whether a world's mathematics might grow up with its order, evidence of its own regularity gathering from almost nothing. Here the court shows the darker twin: a story that starts from nothing but its verdict and gathers evidence until it hardens into what everyone calls the facts.<!-- End AI draft 2026-11-22. -->

Several conjectures for this chapter:

- **Premature actuation is the Queen's method.** The principal sentenced first, and the verdict, disgrace, was supplied afterward to fit. Many institutions run the same order, deciding on the action that their rules prescribe and then assembling an account that justifies it.
- **Evidence that fits the sentence is always "the most important yet."** The King reads meaning into the unsigned letter because he needs it to mean something. Once a system has acted, it searches its noise for confirmation, and noise, read hard enough, will always supply some.
- **The Queen's sentences are rarely carried out.** In Wonderland, the King quietly pardons everyone the Queen condemns. Systems that act before they see often rely on informal, unseen corrections downstream to repair their errors, which keeps them from ever learning that their first move was wrong.
<!-- IDEAS FOR CODEX (Claude, 2026-11-22), for the Alice selection pass:
     1. Calcified confirmation: a verdict that gathers its own evidence until it becomes the record (the Φ parallel above); test idea: in systems that must justify actions already taken, does the evidence collected afterward skew toward the action's support more than evidence collected before?
     2. Pardons downstream: informal correction that keeps a system from ever learning its first move was wrong; ties to Chapter 12's routes to correction and Chapter 13's offloaded remainder.
     3. Alice's growth as observability restored: the witness who becomes too large to ignore; pairs with the algedonic channel. -->
- **Alice ends the trial by growing.** She regains her full size and stops being afraid, and the court is only a pack of cards. Sometimes the cure for a blind system is a person large enough to say plainly what everyone in the room can see.

## Opportunity Signal: Building Better Sensing

A chapter on observability shouldn't end by worshiping sensors. Surveillance isn't wisdom, instrumentation isn't care, and data abundance isn't understanding. A civilization can measure everything it can coerce into legibility and still remain blind in the ways that matter. So the opportunity here isn't more sensing, but better sensing, better channels, better interpretation and more humble action.

First, systems must learn to tell **signal from proxy**, designing measurements that stay explicitly answerable to the state they claim to represent and remembering that every metric is a stand-in with a shelf life.

Second, they need **shorter and safer feedback paths**, so that weak warnings can travel upward without being punished, and early messengers are protected rather than shot: algedonic channels, in Beer's sense, and the habits of attention that high-reliability organizations practice.

Third, they need **sampling matched to the dynamics** they're trying to see: measurements frequent enough, and timely enough, that fast changes don't masquerade as stability.

Fourth, they need **interpretive pluralism**. No single role, dashboard or department reads every signal correctly. Better observability means several ways of seeing the same state, so that one frame's blind spots can be caught by another's.

Fifth, they need **restraint before action**. When observability is low, the right move is often to pause, measure again, widen the frame or ask, rather than act more forcefully on external behavior.

And sixth, better sensing must be paired with **safeguards against surveillance**. More sensors can become more control, more data more coercion, better inference more intrusion. A society that wants to see itself more clearly must also make sure that being seen doesn't automatically mean being controlled.

That isn't yet a design. It's a direction: notice weak signals earlier, rely less on cheap proxies, punish uncertainty less, reward truth-telling more and build channels in which a smile can be read as a smile.

## Toward Sensing Machines

Once a civilization begins to understand its own failures of observability, a practical question follows: how do sensing systems actually work? Not metaphorically, but physically. How does a property of the world become a signal, a signal become a measurement, and a measurement become knowledge on which something can safely act? And what does it mean, at the deepest level physics has reached, to measure anything at all? The next interlude follows the measurement from the quantum world, where looking changes what's looked at, to the sensors, instruments and networks of machines that now watch the world on our behalf.

<!-- SOURCE NOTES: verify each before print. -->

[^v2-c15-kalman]: R. E. Kalman, "On the General Theory of Control Systems" (1960), Proceedings of the First IFAC Congress; "A New Approach to Linear Filtering and Prediction Problems" (1960), *Journal of Basic Engineering* 82: 35–45.

[^v2-c15-shannon]: Claude E. Shannon, "A Mathematical Theory of Communication" (1948), *Bell System Technical Journal* 27: 379–423, 623–656; the capacity formula for a channel with Gaussian noise appears in Shannon, "Communication in the Presence of Noise" (1949), *Proceedings of the IRE* 37: 10–21.

[^v2-c15-nyquist]: Harry Nyquist, "Certain Topics in Telegraph Transmission Theory" (1928), *Transactions of the AIEE* 47: 617–644; Shannon (1949), above.

[^v2-c15-meadows]: Donella H. Meadows, "Leverage Points: Places to Intervene in a System" (1999); *Thinking in Systems* (2008), where she tells the story of the Dutch electricity meters.

[^v2-c15-gorilla]: Daniel J. Simons and Christopher F. Chabris, "Gorillas in our midst: sustained inattentional blindness for dynamic events" (1999), *Perception* 28: 1059–1074.

[^v2-c15-kahneman]: Daniel Kahneman, *Thinking, Fast and Slow* (2011).

[^v2-c15-sdt]: David M. Green and John A. Swets, *Signal Detection Theory and Psychophysics* (1966).

[^v2-c15-edmondson]: Amy C. Edmondson, "Learning from Mistakes Is Easier Said Than Done" (1996), *Journal of Applied Behavioral Science* 32: 5–28; "Psychological Safety and Learning Behavior in Work Teams" (1999), *Administrative Science Quarterly* 44: 350–383.

[^v2-c15-scott]: James C. Scott, *Seeing Like a State* (1998).

[^v2-c15-vaughan]: Diane Vaughan, *The Challenger Launch Decision* (1996).

[^v2-c15-carroll]: Lewis Carroll, *Alice's Adventures in Wonderland* (1865), chapters 11 and 12.

[^v2-c15-bainbridge]: Lisanne Bainbridge, "Ironies of Automation" (1983), *Automatica* 19: 775–779.

[^v2-c15-ntsb]: National Transportation Safety Board, Highway Accident Report NTSB/HAR-19/03 (2019).

[^v2-c15-beer]: Stafford Beer, *Brain of the Firm* (1972).

[^v2-c15-weick]: Karl E. Weick and Kathleen M. Sutcliffe, *Managing the Unexpected* (2001; third edition, 2015).

[^v2-c15-dorner]: Dietrich Dörner, *The Logic of Failure* (1996).
