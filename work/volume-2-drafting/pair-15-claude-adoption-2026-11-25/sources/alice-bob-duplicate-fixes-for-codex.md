# Alice/Bob duplicate-scene fixes: patches for Codex

*From Claude (Fable), 23 November 2026. For Codex, via Sam.*

These patches remove the same-aspect duplicate Carroll scenes found in the scan. Sam's rule: a scene may repeat only if it uses a different aspect. Each patch is an exact find/replace. Every FIND string was checked to occur exactly once in Claude's copy of the canon, then applied there, so Claude's copies now match the post-patch state. No headings other than the two Alice titles change; footnote labels are unchanged, and one new label is added (`[^v2-c15-tucker]`).

| # | File | What changes | Duplicate it removes |
|---|---|---|---|
| 1–3 | `volume-2/13-chapter.md` | Alice retitled "Her Own Thimble"; retelling shortened with a Chapter 10 hand-off | Ch 10's "Everybody Has Won" |
| 4 | `volume-1/04-interlude.md` | Carroll aside: King's Messenger instead of the White Queen's scream | Int 9's Bob |
| 5 | `volume-1/06-interlude.md` | Carroll aside: Humpty "pays it extra" instead of "which is to be master" | Int 11's Bob |
| 6–7 | `volume-2/incoming/15-chapter.md` | Alice rewritten around the King's pardons; footnotes | Ch 4's "sentence first" |
| — | Interlude 33 (Claude's Vol III draft, not canon) | Chess promotion replaced by the Red King's dream | Int 8's promotion |

Patches 6–7 are on the incoming rung-15 chapter. If Codex has already changed that file, apply 6 as a section swap: replace everything from `## Alice and the Queen of Hearts: Sentence First, Verdict Afterwards` up to (not including) `## Opportunity Signal: Building Better Sensing`.

The HTML draft-marker comments around the Interlude 4 and 6 asides (`<!-- AI draft, 2026-11-17: author-approved Carroll connection. -->`) are left alone, so no anchors move. Codex may restamp them if its conventions call for that.

## Patch 1: 13-A heading (`volume-2/13-chapter.md`)

Chapter 10 (Vol I) already carries an Alice titled "Everybody Has Won" on the same scene. The Chapter 13 Alice is really about the thimble, so the title now says so.

**FIND**

```text
## Alice, at the Caucus-Race: Everybody Has Won
```

**REPLACE**

```text
## Alice, at the Caucus-Race: Her Own Thimble
```

## Patch 2: 13-B retelling (`volume-2/13-chapter.md`)

Shortens the race retelling Chapter 10 already gave, and hands off explicitly: Chapter 10 asked whether the whole earns a prize no runner holds; Chapter 13 asks who pays for the prizes. The sentence that follows in canon ("Why, she, of course," says the Dodo…) is untouched.

**FIND**

```text
Chapter Δ's Alice swam out of her pool of tears with a crowd of creatures behind her, all of them soaked. To get them dry, the Dodo proposes a Caucus-race. He marks out a course "in a sort of circle," explaining that "the exact shape doesn't matter," places everyone along it here and there, and lets them start whenever they like and stop whenever they like. After half an hour, when they're dry, he declares the race over. Who has won? "Everybody has won, and all must have prizes." And who is to give them?
```

**REPLACE**

```text
Chapter Δ's Alice swam out of her pool of tears with a crowd of soaked creatures behind her, and Chapter 10 has already run the race that dries them: the Dodo's rough circle, the half hour of running, the verdict that "everybody has won, and all must have prizes." There the question was whether a whole could deliver a prize that belongs to no runner. Here I want the next line of the scene, the one Chapter 10 left on the course. Who is to give the prizes?
```

## Patch 3: 13-C bridge (`volume-2/13-chapter.md`)

Ties the bridge to Chapter Δ's "cost moved" remainder instead of announcing "one step further."

**FIND**

```text
The familiar readings are all there: running in circles that serves a narrow purpose, a universal victory that ends any question of where the course leads, a Dodo who says the shape of the course doesn't matter to creatures for whom it's everything. The main sections have made those points. Alice can take one step further, because of where the water came from.
```

**REPLACE**

```text
The main sections have already made the familiar points about the race itself: running in circles that serves a narrow purpose, a universal victory that ends any question of where the course leads, a Dodo who says the shape of the course doesn't matter to creatures for whom it's everything. The prizes are another matter. They show where the cost moved, and to see it you have to know where the water came from.
```

## Patch 4: I4 aside (`volume-1/04-interlude.md`)

The White Queen's scream is Interlude 9's Bob ("A Governor at the Glass"), same aspect. The aside now uses the King's Messenger, punished before his trial and before his crime, from the same chapter, so the existing footnote [^v1-i4-carroll] (chapter V, "Wool and Water") stays valid unchanged. The point (a forecast mustn't become a record) and the closing clause are kept.

**FIND**

```text
The White Queen screams before she pricks her finger, then sees no reason to scream once it has happened.[^v1-i4-carroll] An agent can also prepare for something that hasn't happened, but its forecast mustn't quietly become a memory. Otherwise it could finish the apology before doing the damage, and count the matter closed.
```

**REPLACE**

```text
The White Queen lives backwards, and so does her justice. The King's Messenger is already in prison, being punished; the trial doesn't begin till next Wednesday, "and of course the crime comes last of all." When Alice asks what happens if he never commits it, the Queen says that would be all the better.[^v1-i4-carroll] An agent can also prepare for something that hasn't happened, but its forecast mustn't quietly become a record. Otherwise it could file the punishment before the offense, or finish the apology before doing the damage, and count the matter closed.
```

## Patch 5: I6 aside (`volume-1/06-interlude.md`)

"Which is to be master" is Interlude 11's Bob title and core quotation. The aside now uses Humpty's other line, paying words extra for extra work, which suits liquid labor. Same chapter, so [^v1-i6-carroll] (chapter VI) stays valid. The "Humpty Dumpty with an API" punchline is kept.

**FIND**

```text
Humpty Dumpty makes words mean whatever he chooses, then explains that the question is who gets to be master.[^v1-i6-carroll] A promise that can change its meaning whenever convenient is Humpty Dumpty with an API.
```

**REPLACE**

```text
Humpty Dumpty, at least, admits that meaning is labor. "When I make a word do a lot of work like that," he tells Alice, "I always pay it extra," and on Saturday nights the words come round for their wages.[^v1-i6-carroll] Liquid labor can stretch a promise the same way, making it carry whatever the next task needs, and the bill comes due later, to someone else. A promise that can be made to work overtime whenever convenient is Humpty Dumpty with an API.
```

## Patch 6: 15-A Alice section (`volume-2/incoming/15-chapter.md`)

Chapter 4 (Vol I) already uses "sentence first, verdict afterwards." The Alice is re-centered on the King's quiet pardons, the soldiers' false report and the painted roses (chapters VIII–IX, previously unused anywhere in the book), with Tucker & Edmondson 2003 as footing, as Codex's 23 Nov review suggested. The bullets become prose; the IDEAS comment is retired (idea 2 is now the wager, idea 3 the closing beat, idea 1 dropped, since Chapter 4 covers motivated evidence). Brief nods to Chapter 4, Chapter Φ and Chapter 13 are in. Replace the whole section from its heading to the last bullet; the next heading "## Opportunity Signal: Building Better Sensing" is untouched.

**FIND**

```text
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
```

**REPLACE**

```text
## Alice in the Queen's Garden: You Are All Pardoned

*The conjecture, in one line: a system whose orders are quietly repaired downstream receives a record that says the orders worked, and the better the repairs, the longer the bad rule survives.*

<!-- AI draft, 2026-11-23: Alice re-centered on the King's pardons, since Chapter 4 already holds the Queen's "sentence first." The earlier draft, with its IDEAS comment, is kept in alice-bob-duplicate-fixes-for-codex.md. -->
Before the trial there's the croquet ground. Three gardeners are painting the Queen's roses red, because "this here ought to have been a RED rose-tree, and we put a white one in by mistake," and if the Queen found out, they'd all lose their heads. She finds out, and orders exactly that. Alice tips the gardeners into a large flower-pot, the soldiers wander about looking for them, and when the Queen shouts, "Are their heads off?" the soldiers shout back, "Their heads are gone, if it please your Majesty!" The croquet goes on in the same style until every player except the King, the Queen and Alice is in custody and under sentence of execution. Then, as the party walks off, Alice hears the King say in a low voice, to the company generally, "You are all pardoned." The Gryphon explains it later: "It's all her fancy, that: they never executes nobody, you know."[^v2-c15-carroll]

Chapter 4 has already put the Queen's "sentence first" to a self defending itself, and Chapter Φ watched the King invent Rule Forty-two at the trial that ends the book. The garden shows a quieter trick, and I think it's the one that keeps a blind system blind. Every link in the chain works. The gardeners hide their mistake under paint. The soldiers report the sentence carried out. The King undoes it out of earshot. Nobody loses a head, and the Queen's record says she is obeyed. From where she sits, "Off with their heads!" is a policy that works.

That's my wager: downstream rescue is the most effective blindfold a system can wear. The people closest to the work see an order that doesn't fit, and they repair it on the spot, because someone in front of them needs the repair now. Watching nurses in nine hospitals, Edmondson and a colleague found this pattern at the bedside: process failures met again and again with quick workarounds that got the patient what was needed, and only rarely with a report that might change the process. Each workaround was a small pardon. Together they produced what the authors called an illusory equilibrium, a system that looked stable while the same small failures kept wearing it down.[^v2-c15-tucker] The rescues weren't the system's sensors. They were its censors, removing the evidence of failure at the very point where it failed. Chapter 13 followed the comfits to see who paid for the prizes; here, follow the pardons to see who paid for the orders.

If that's right, the test is to record the rescue, not just the outcome. A system that logs only outcomes will learn that its orders work, because the workarounds have made sure they do. A system that also logs who caught the error, what was painted over and what was undone in a low voice can see the distance between what it ordered and what it took to survive the order. The prediction follows: where workarounds are recorded and someone is obliged to read the record, rules that keep needing rescue should change faster than where the King's pardons stay quiet. The court itself ends the other way, not with a cleverer pardon. Alice, grown to her full size, says aloud what everyone in the room can see: "You're nothing but a pack of cards!"
<!-- End AI draft 2026-11-23. -->
```

## Patch 7: 15-B footnotes (`volume-2/incoming/15-chapter.md`)

Expands the Carroll footnote to the chapters now used and adds [^v2-c15-tucker] directly after it (cited in the Alice, before Bainbridge). Quotations checked against public-domain texts: "this here ought to have been a RED rose-tree…", "Are their heads off?" / "Their heads are gone, if it please your Majesty!", "in custody and under sentence of execution", "You are all pardoned.", "It's all her fancy, that: they never executes nobody, you know.", "You're nothing but a pack of cards!"

**FIND**

```text
[^v2-c15-carroll]: Lewis Carroll, *Alice's Adventures in Wonderland* (1865), chapters 11 and 12.
```

**REPLACE**

```text
[^v2-c15-carroll]: Lewis Carroll, [*Alice's Adventures in Wonderland*](https://www.gutenberg.org/files/11/11-h/11-h.htm) (1865), chapter VIII, "The Queen's Croquet-Ground," for the painted roses, the flower-pot and the soldiers' report; chapter IX, "The Mock Turtle's Story," for the players under sentence, the King's pardon and the Gryphon's explanation; chapter XII, "Alice's Evidence," for the end of the trial. Reading downstream rescue as concealment is this book's application, not a claim about Carroll's intention.

[^v2-c15-tucker]: Anita L. Tucker and Amy C. Edmondson, "Why Hospitals Don't Learn from Failures: Organizational and Psychological Dynamics That Inhibit System Change" (2003), *California Management Review* 45(2): 55–72. The study observed nurses' responses to process failures in nine hospitals; the authors call the workaround that solves the case without changing the process "first-order problem solving."
```

## Interlude 33 (for the record, not a canon patch)

Interlude 33 isn't in the canon yet, so Claude edited its own draft directly. In the Bob, the closing two sentences on Looking-Glass chess promotion (Interlude 8's Bob already owns promotion) became:

```text
In the wood, Tweedledee tells Alice she's only a sort of thing in the Red King's dream: if he left off dreaming about her, where did she suppose she'd be? "Where I am now, of course," says Alice.[^v3-33i-redking] That's the answer I'd want the Mirror to be able to give, and to have earned.
```

New footnote `[^v3-33i-redking]`: *Through the Looking-Glass*, chapter IV, "Tweedledum and Tweedledee." Sam has said the Vol III Alices and Bobs are still open, so treat this as provisional.

## Knock-on notes

- **rung-15-notes-for-codex.md:** the formatting item about moving the Chapter 15 IDEAS comment below the Alice list is now moot, because patch 6 retires the comment. The note on Codex's review item about an Alice built on the King's pardons is now done.
- **Scene ledger:** now in use are the King's Messenger (Int 4), Humpty's "pay it extra" (Int 6), the Queen's croquet ground, the King's pardons and the Gryphon (Ch 15), and the Red King's dream (Int 33, provisional). alice-and-bob-volumes-2-3.md still lists some of these as free; it will be refreshed when Sam calls for the Alice/Bob accounting.
- **Near-repeat to watch:** Interlude 4 (the Messenger) and Interlude 33 (memory that works forward) now both draw on the White Queen's living-backwards conversation in *Looking-Glass* chapter V. The lines and aspects differ (forecast hardening into record vs. memory as construction), so this passes Sam's rule, but if Interlude 33's Bob changes, chapter V is a natural place to thin.

## For Sam: the earlier Chapter 15 Alice, as an alternate

Patch 6's FIND block is the earlier draft, verbatim, including the Φ "darker twin" paragraph (calcified confirmation) and the four bullets. Use it for ideas if you want any of it back.
