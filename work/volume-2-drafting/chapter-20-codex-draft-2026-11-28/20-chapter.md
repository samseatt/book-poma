![](assets/shared/chapter-arrow.png)

<!-- AI-assisted: revised from Sam's draft; the vignette is Sam's own, extended from his notes; awaiting Sam's pass. -->

<!-- AI draft, 2026-11-28: Codex first full draft from the reviewed Claude baseline and Chapter 20 handoff. Original personal material retained with local precision repairs; manuscript adoption pending Sam's reading. -->

CHAPTER 20

# The Still Machine

*The Stasis of Our Tools*

*ARCHITECTURE*

> "But lo! men have become the tools of their tools." --- **Henry David Thoreau**, *Walden* (1854)[^v2-c20-thoreau]

I have an unusual photo collection. Not because the pictures are unusual, but because the absence is. My life exists in frames, early frames and late frames, and then a long, silent gap in the middle where a whole era should be. It's not that nothing happened. It's that the machine I trusted to remember for me decided, without consulting me, that it was time to forget.

The earliest images are physical: printed photos, and slides my father took. They fade the way honest things fade. They yellow at the edges, collect dust and smell faintly of old rooms and old paper. But these have survived. The technology is simple, and because it's simple, it's legible. You can hold a slide up to the light, and it will still speak, softly, imperfectly, but faithfully. No software license required. No terms of service. Just light.

Then came digital, and with it the first great lie of modern tools: that because something is stored as bits, it's therefore safe. My photos lived on hard drives, and the hard drives lived under a superstition I practiced with the devotion of a man who believes in insurance only after the fire: *One of these years, I'll back it up.*

Here I should confess something. Early in my career, I helped build disk drives. I spent months beside Sage, my mentor in the Bay Area, writing the servo patterns that let a drive's heads find their tracks on a spinning platter, a few millionths of an inch above oblivion. I knew, better than almost anyone, exactly how a drive dies. And I still didn't back up. The cobbler's children go barefoot; the disk-drive engineer's photos go to the great platter in the sky.

The laptop that carried most of the decade crashed. Not misplaced, not soaked, not stolen: it simply died, the way machines die, quietly, internally and with all the sympathy of a brick. The repair people shrugged, in the professional tone that means *you may grieve now*. The photos became ghosts trapped in tracks on a platter, present in some physical sense, but practically unreachable. Other years didn't crash so much as languish: on a couple of external drives and a few retired laptops, each holding its share of the past, set aside with the intention of getting the data off them later. Later came. I still don't know how much can be recovered, and the hardware that could read those drives has passed from equipment into archaeology. I'd always assumed the Y2K problem had been solved. It turns out it arrived for me after all, in a different form: a lost decade, from roughly 2000 to 2010, spanning the years between my first digital camera and the phone that finally put my photos everywhere at once.

And even if I recovered them, who would look? Rilke asked who, if he cried out, would hear him among the angelic orders.[^v2-c20-rilke] Among the orders of the digital, a few thousand rescued photos would be a whisper in a hurricane. Because the tools improved. The cloud arrived, replicated, synchronized and apparently endlessly redundant. Now I have tens of thousands of photos, a million copies of each moment, each with a trillion pixels (I exaggerate, but not in spirit), searchable, sortable and tagged by faces and places. My phone surfaces "memories" I didn't request, on days I hadn't planned to remember. It mourns on my behalf and celebrates for me. Occasionally, it picks a photo in which everyone looks slightly haunted and calls it *Highlights*. The system smiles at me, corporate, benevolent and immaculate, as if to say: *See? Nothing is ever lost again.* Except your time. And sometimes your dignity.

So a strange question follows, one the brochures don't volunteer: when everything is saved, what counts as memory? When retrieval becomes an endless scroll, abundance starts to feel like a prank, the cure arriving with a new disease, signal collapsing into noise. The machine made disappearance less likely, and offered me a new problem: meaning.

## The Tool Before the Trap

A tool begins as a mercy. A photograph rescues a face from forgetting; a hard drive rescues a cupboard from photographs; the cloud rescues the cupboard's owner from having to remember which drive he put them on. There are genuine improvements along that route. I would prefer to have my lost pictures back, even if the machine then insisted on showing them to me on the wrong anniversary.

But every extension has a geometry. My father's slide needs light and someone to look through it. A digital photograph needs a chain of things to remain available: a readable medium, a way to connect it, software that understands the format and, sometimes, an account whose owner must periodically prove he is still himself. The image can outlast the machinery that knows how to show it. A perfectly preserved file may sit at the end of a very broken invitation.

These dependencies are easy to overlook while each part works. We buy the capacity, use the convenience and gradually arrange our lives around it. Other people do the same. Workplaces adopt it, companies build services on top of it, and eventually the tool becomes something one must have to take part. Try explaining to a modern institution that you would like to remain a customer without remaining compatible.

The still machine usually keeps running. It can be productive, indispensable and impressively maintained while its arrangement makes some necessary change almost impossible. A better camera doesn't restore my access to an old disk. A faster appointment system doesn't help if the question I need answered belongs to none of its appointment types. The parts improve; the difficulty lies in how they have been put together.

## The Systems Lens: Architecture, Constraints and the Shape of What a System Can Be

A system's **architecture** is the arrangement of its parts and the dependencies among them: what can communicate with what, where work waits, who can decide, and what else has to move when one thing changes. It organizes possibility. Some actions are easy because the arrangement provides for them. Others require a campaign, a friendship or a person willing to commit a small administrative heresy.

The previous chapter asked what sustains shared life. This one asks what happens when the structures we build on that support become difficult to revise. A model can be corrected, a purpose reconsidered and a resource replenished, yet the work may still travel through an arrangement that cannot accommodate the correction. Knowing what is wrong does not, by itself, create a route for putting it right.

### Frozen history, still taking bookings

Every architecture is a sediment of earlier decisions. A city's roads remember where people once needed to go. A software stack remembers the machines, budgets and deadlines under which it was assembled. An institution remembers its founding emergency, sometimes more faithfully than it remembers the person standing at its counter.

Those decisions needn't have been foolish. They may have been excellent answers to conditions that no longer exist. The difficulty is that a successful answer attracts dependents. People train for it; suppliers accommodate it; neighboring systems expect it. What began as a choice becomes the cheapest next step, and enough cheapest next steps can make a remarkably expensive way out.

Interlude 6 met this in enterprise software: a company's procedures frozen into applications, then the applications keeping the company in their shape. Conway's law described the other direction, the tendency of a designed system to reproduce the communication structure of the organization that designs it.[^v2-c20-conway] Together they make a patient little trap. The departments produce their software; the software preserves their departments; a reorganization discovers that the database has seniority.

Changing the arrangement is a different kind of knowledge from improving its parts. An engineer can understand each component superbly and still miss what a new relationship between them makes possible. Established organizations have stumbled over precisely that distinction: expertise accumulated around the old connections can make a changed architecture look like a minor component upgrade, until it isn't.[^v2-c20-henderson] There need be no new miracle inside any of the boxes. The novelty can be in the arrows.

### Two maps of the same body

My father's body supplied an unwilling demonstration. Interlude Δ followed a failing right heart, congestion in the veins draining the liver and gut, fluid balance and the difficulties of getting a drug to work in a body with little reserve. Those relationships crossed the neat boundaries of the specialties assigned to them. The pressure didn't stop at the hepatology desk to ask whether it needed a referral.

There were two maps. One followed the physiology; the other divided the work of looking after it. Specialization gave us people who knew things a generalist could not. But a body doesn't agree to acquire its illnesses in the same arrangement as the people available to treat them. A liver finding could become a liver story, while the heart capable of producing it lived in another conversation.

The question wasn't whether all his problems could be renamed as one disease. That would have been another drawer, merely larger. It was whether someone could keep the relationships open: follow pressure into congestion, congestion into absorption, treatment into fluid loss, and the changing body back into the treatment. A finding about one organ should have been capable of revising an account of another. That required more than having both reports somewhere in the same electronic record.

During his heart attack, the route we found ran through a cardiologist friend in the United States, who spoke to the ER doctor and then to the cardiologist. The clinical frame changed, and the catheterization lab became a possibility again. Friendship had supplied a connection the official arrangement had not supplied for us. I was grateful for the friend. I remain less grateful for the necessity of having one.

This is an architectural charge. The machine can possess expertise, records and conscientious workers while leaving a consequential relationship to be assembled by a frightened relative. That is not an argument against specialists. It is an argument against making the family the integration layer and then treating its questions as interruptions. A system should not require a son to become its unofficial bus route between departments.

The remedy cannot be reduced to putting everything on one screen, either. Connection makes information available; coordination gives it a way to change what happens. Someone must have the time, standing and responsibility to reopen the account. Otherwise a shared record is simply a place where several separate certainties can be stored together.[^v2-c20-body]

### Things that ought to move separately

A building offers a less distressing specimen. Its furniture moves often, its partitions less often, its pipes less often still. The frame may outlive all of them. Trouble begins when replacing the wiring requires opening the wall that holds up the floor that supports the tenant who would prefer to keep sleeping indoors.

Stewart Brand called these **shearing layers**, developing an earlier account by architect Frank Duffy. The site, structure, skin, services, space plan and stuff have different lives. An adaptable building lets some change without dragging all the others into the operation. Brand later extended the idea to the different paces of fashion, commerce, infrastructure, governance, culture and nature.[^v2-c20-brand] The slower layers do useful work. A civilization whose constitution changed at the speed of its advertising would need very sturdy helmets.

But separating the layers is more demanding than drawing boxes around them. The seams have to fall where something can actually change independently. Put the seam in the wrong place and every local improvement sends a bill next door.

Consider a small invented records system. Three applications read an old file layout directly. When that layout changes, all three must learn its new peculiarities. Give them a stable interpretation through an adapter, and one part can absorb that particular change. The applications continue asking for the same information. This is the useful side of encapsulation: you can replace some of the machinery without renegotiating everything that relies on it.

<!-- DIAGRAM (greyscale), 2026-11-28: Figure 20.1. Same source-layout change and same three consumers. A: all consumers interpret the layout directly and all need revision. B: an adapter translates layout into an unchanged contract; source and adapter change, consumers do not. Distinguish data-flow arrows from change propagation. State that changed meaning or contract can still cross the boundary; the adapter has maintenance cost. Codex draft figure supplied in assets/20-chapter/change-boundary.svg. -->

![Two arrangements for the same source-layout change: direct readers all need revision; a translating adapter contains the revision while its contract remains unchanged.](assets/20-chapter/change-boundary.svg)

*Figure 20.1 — What must change together? A suitable boundary can contain one kind of change. A change to the meaning promised across that boundary can still require changes on both sides. This is an illustrative arrangement, not a measurement of maintenance costs.*

Now suppose the source has learned something the old contract cannot express. Perhaps an identity once treated as permanent can change; perhaps a single owner has become several people with different rights. The adapter can keep the old applications comfortable by squeezing the new fact into the old shape. It has preserved compatibility and lost part of the truth. The very seam that made one change easy can make another hard to notice.

Interlude 17 protected components from unwanted intrusion; Interlude 18 made promises between them checkable. Neither promised that the boundary or the promise was suitable forever. Good insulation can preserve a bad division. We still have to ask what is being kept apart, what must be considered together, and who gets to question the partition.

### Essential to the job, or essential to the world?

Engineers distinguish **essential complexity**, belonging to the problem being solved, from **accidental complexity**, introduced by the means used to solve it. The distinction helps. It can also become a very comfortable chair from which to announce that nothing much can be done.

Fred Brooks's “No Silver Bullet” warned against expecting a single development to produce an order-of-magnitude improvement in software engineering within the coming decade. Much of the hard work lay in conceiving and specifying the system, not merely writing its instructions.[^v2-c20-brooks] An assistant that produces code rapidly does not thereby settle what the code should mean. That remains a useful objection to the idea that programming has ended because the typing got easier.

Yet the boundary of the problem matters. A programmer faithfully implementing tax law must deal with its distinctions and exceptions. She cannot simplify them by quietly deciding Parliament meant something more elegant. Within her assignment, that complexity is unavoidable. From Parliament's side, some of it may be the accumulated result of bargains, expediencies and amendments whose original sponsors are now available only through probate.

The constraint is real, but it belongs to a particular arrangement of authority. Calling it essential without saying *to what* gives yesterday's committee the dignity of a physical law.

Brooks recognized the burden of conforming to arbitrary external interfaces. The further question for this book is whether we have put the boundary around the wrong job. If every new service must reconcile five incompatible systems, perhaps reconciliation should not remain the permanent profession of the sixth. Their differences may protect important needs. They may also survive because nobody commissioning the new system has the remit to change the old ones.

This is where architecture becomes political. We can make an agent extraordinarily capable at finding its way through a rulebook without giving it, or the people using it, any standing to question the rule. Its fidelity can be excellent. The arrangement it faithfully reproduces can remain absurd.

There are harder constraints too. Information takes time to travel. Heat must go somewhere. A living body has tolerances that a deadline cannot repeal. Donella Meadows distinguished the difficulty of rebuilding physical stocks and flows from the greater possibilities in changing information, rules and the capacity to reorganize.[^v2-c20-meadows] All of those can enter the broad architecture we are examining here. The work is to discover which kind of constraint we have met before hiring someone to optimize obedience to it.

### The narrowest passage

Sometimes the limit is quite literal. In a fixed task, work that must proceed in sequence cannot be made parallel by employing more people to watch it. **Amdahl's law** makes the ceiling visible:

$$
S(p)=\frac{1}{s+(1-s)/p}.
$$

Here $s$ is the fraction that stays serial, $p$ the number of ideal parallel workers, and $S$ the speedup over doing the work with one. If five percent remains serial, a thousand workers give a speedup of about 19.63. Even infinitely many cannot exceed twenty. Real coordination costs can make the bargain less generous.[^v2-c20-amdahl] The serial part remains serenely unimpressed by the hiring spree.

This is a bound for the specified work, not a decree against changing the work. A different algorithm, different dependencies or a different task can change the serial share. The point is to find the restriction that the present arrangement actually imposes. Goldratt's theory of constraints made a related practical discipline of finding the limiting step, improving the use of it, changing it where necessary, and then looking again when the constraint moved.[^v2-c20-goldratt]

Interlude 3's memory wall was one such humiliation for computing. Faster arithmetic could leave the processor waiting for data. Caches, locality and reuse mattered because the expensive part of the job could be getting the numbers to the place that would operate on them.[^v2-c20-wulf] We already had an exceptionally clever clerk. The filing cabinet was in another county. Interlude 20 will return briefly to architectures that try to bring memory and work closer together; a faster thinker still needs an arrangement in which it can get something done.

A hospital's narrow passage may instead be a staffed bed, a decision or access to someone who can make it. Those are different constraints. Improving a nonlimiting step may still improve safety, reduce suffering or free resources, even when it doesn't raise throughput. We should be especially suspicious when “remove the bottleneck” means remove the person authorized to say no.

The bottleneck is where ambition collides with physics, procurement or bureaucracy, whichever is least in a charitable mood that week. It tells us where the current arrangement is tight. It does not tell us whether we should push more through it, widen it, route around it, or stop requiring the journey.

## The Industrial Form

Many of our institutions were designed for scale. Once populations thickened, supply chains stretched and strangers had to be served without being personally known, scale made intimacy expensive. Records, specialties and repeatable procedures let civilization accomplish work that goodwill and village memory could not. That achievement is real. It does not confer diplomatic immunity on everything subsequently built in its name.

The industrial form makes people processable. Work is divided into steps, needs into categories, time into slots. A school becomes a scheduling problem; a hospital, a throughput problem; a worker, a role; a citizen, a case; and a child, a test score with legs. We can now move the child efficiently. Whether we have educated him is a question for a different department.

The architectural failure appears where the useful categories acquire exclusive rights to decide what can happen. Consider a service whose intake asks a person to select one problem from a list. That choice sends the case to a queue, the queue assigns a specialist, and the specialist can authorize a limited set of responses. An awkward case may need work across two queues. But its records, budget and decision rights have already taken the first route. Everyone can do the assigned job correctly while the person keeps having the unassigned problem.

Now improve the interface. Make the list prettier, the routing faster and the waiting time more accurately predicted. Add an assistant capable of explaining the categories with infinite patience. None of that necessarily creates a route for the case that crosses them. We have digitized the queue, then given it a sympathetic voice.

There is a useful role for standardization here. A known procedure can restrain favoritism, preserve evidence and let a person challenge a decision. An exception granted only to someone with the right friend is hardly a humane alternative. The failure is an arrangement that provides neither a fitting route nor an effective way to revise the route, while calling the person unreasonable for needing one. “Computer says no” is unusually economical language: it reports the decision and dismisses the possibility of anyone being responsible for it.

On the Boulevard, the autonomous vehicle offers the same question at two scales. Inside the car, perception, prediction and control must preserve a consequential observation across their boundaries. In the Tempe crash, the system detected Elaine Herzberg but repeatedly changed its classification of her, disrupting its account of her likely movement; emergency braking also depended on an arrangement that failed to bring the human operator in effectively.[^v2-c20-tempe] The problem cannot be laid at the feet of boxes and arrows as such. Some boundaries make independent checks possible. What matters is which information and obligations survive the passage through them.

Outside the car is another architecture: the city organized around driving. Better driving can save lives without shortening the distances people must travel, providing a safe crossing, or giving a person another way to get somewhere. The intelligence in the vehicle and the intelligence of the transport arrangement are different achievements. A very clever chauffeur can remain employed by a rather stupid city.

Scale also changes which dependencies hurt. Ten people can resolve an ambiguous rule by talking. Ten million require some way for the answer to travel, for exceptions to be distinguished from favors, and for a mistaken answer to be corrected. Adding capacity at that scale can create more coordination work, which invites more machinery, which itself must be coordinated. Tainter's account of diminishing returns to social complexity is useful as a warning here: added organization has a maintenance bill, and its contribution can fall even while the bill rises.[^v2-c20-tainter] That does not make complexity itself the villain. A sufficiently simple hospital would be a field.

Nor is efficiency automatically an enemy. Removing a pointless step can free the time needed to understand a difficult case. But when a saving is made by removing reserve or making everything depend on everything else arriving precisely on time, the saving has acquired a condition. Chapter 19 followed the bill into the commons. Here we can see the wiring that makes the bill hard to refuse.

## Why We Keep Building Sideways

A tool recruits an environment. Contracts are written around it, people are trained for it, and other tools begin treating its peculiarities as facts of life. Eventually the machine becomes part of the weather. Proposing a replacement sounds less like choosing a better umbrella than asking whether it is strictly necessary to have rain.

Some of that reluctance is justified. A working hospital, payment network or public service cannot simply close while its designers find themselves. Replacement may require old and new systems to coexist, the same obligation to be represented in both, and the results to agree while the work continues. Records must keep their meaning. Permissions must survive. Somebody has to answer the telephone during the migration, possibly on behalf of both systems.

This overlap costs money and attention before it produces a visible gain. An upgrade has an easier story. It improves the machine we already know how to pay for. A redesign may ask several departments to spend now so that somebody else's problem disappears later. The budget has excellent hearing for the first half of that sentence.

But “we cannot stop the service” can also become a permanent dispensation from changing it. There is a difference between a difficult migration and a succession of projects that never makes migration less difficult. If every improvement adds another dependency on the old arrangement, the future is being mortgaged to keep the present looking inexpensive. The people benefiting from that choice are not necessarily the people who will have to untangle it.

In constitutional life, the differences in pace are unusually visible. A broad phrase can acquire new applications through interpretation, while the distribution of representation remains far more resistant. The US Constitution sets a demanding amendment process and expressly protects a state's equal suffrage in the Senate without its consent.[^v2-c20-constitution] These are different ways of being durable. Calling the whole document either flexible or frozen misses where the doors are, who holds their keys, and which occupants benefit when everyone is told to use the stairs.

The Bible's institutions make a related distinction visible. A text can remain fixed while interpretations change greatly. Yet the authority to authorize those interpretations may remain concentrated. The apparent movement of the words does not settle how much freedom their readers have gained. A reform can rearrange the furniture while leaving the same people in charge of the door. Chapter 17 examined the story that protects itself; here the question is how its power is built into the premises.

Our newest tools arrive in this world, not on a cleared site. An AI assistant may learn to read a PDF, copy its fields into a portal, interpret a rejection, search a policy and try again. That can save someone a wretched afternoon. I am not volunteering my afternoon to preserve the purity of architectural criticism.

Still, the achievement needs to be described accurately. We have made an agent capable of negotiating several inherited interfaces. We have not necessarily made the underlying transaction more intelligible, the records less contradictory, or the right to correct them more accessible. The assistant may know exactly why the process is ridiculous and have no more authority to change it than the clerk it replaced.

Interlude 6 called this the thawing of work: procedures that can reorganize themselves around a goal. Its promises had to live somewhere the reorganizing could not quietly erase them. That remains important. But we can freeze too much along with the promises. Preserve the duty to obtain consent, certainly; it does not follow that consent must forever be collected through three incompatible portals and a fax machine with a respected family name.

The distinction is between the obligation and its inherited apparatus. An agent can become more capable inside that apparatus while the people who need the service remain dependent on its owners. If the agent does all the accommodating, the owners may have even less reason to revise it. That possibility is where Alice would like to inspect the house.

## Alice in the Rabbit's House: Too Big for the Room

*The conjecture, in one line: increasingly intelligent inhabitants can make a badly fitting architecture harder to change by becoming better at living with it.*

<!-- Initial ideas for Sam to develop. -->
<!-- AI draft, 2026-11-28: developed architectural-compensation wager, replacing the preliminary bullets; original bullets retained in the source snapshot. -->

The White Rabbit mistakes Alice for his housemaid and orders her to fetch his gloves and fan. She obeys, finds a bottle in his house, and drinks enough to become an architectural emergency. Soon one arm protrudes through the window and one foot occupies the chimney. The Rabbit still wants his gloves. Management has retained a commendable focus on deliverables.

The household tries the available routes. The window proves unwelcoming. Bill the lizard is sent down the chimney and returned by Alice's foot at considerably greater speed. The Rabbit proposes burning the house, a migration strategy with a poor recovery plan. Alice thinks they could take the roof off. Instead, pebbles arrive through the window, turn into little cakes, and give her the means to shrink and escape. Once outside, she wants to regain her right size.[^v2-c20-carroll]

There are several possible changes in that episode: alter the house, destroy it, remove the occupant, or alter her. The outcome does not tell us which was best for the house's future tenants. Alice gets out. The house need learn nothing.

Now let me supply a less fortunate sequel. Suppose Alice becomes wonderfully good at being too large. She learns to take in work through the window, pass it through the chimney and answer the Rabbit without disturbing the roof. Bill gets a safer assignment. Nobody has to stop the household. The Rabbit is delighted, and the architect, if consulted, can point to a considerable increase in productivity.

This Alice has adapted. Her success may have made adaptation of the house less likely.

People do this for institutions all the time. They remember which field must be left misleadingly blank, which office must be telephoned before the formal request, which two incompatible records refer to the same person. Such knowledge can be a practical kindness. It can also become the invisible work holding an arrangement above its own defects. The system appears to function because someone keeps supplying what it does not provide.

The conjecture begins when that accommodating intelligence becomes cheap, plentiful and replaceable. A person eventually gets tired, leaves, or insists that the job be made possible without heroics. An agent can be retrained, copied or replaced by another one willing to contort itself around the same restriction. Under pressure to deliver within existing arrangements, improvements in intelligence may increasingly be spent on compensation. The arrangement can acquire a growing appetite for cleverness while becoming less able to change.

I am proposing a particular sequence. A misfit generates costly exceptions. Better assistance handles them successfully. Their success reduces the visible pressure to remove the cause. More work is then built on the successful accommodation, until changing the cause would also disturb all the work now relying on the cure. The agent's competence has become part of the architecture's defense.

There is a further twist. The house begins to select its inhabitants. An agent that works gracefully through the window is deployable; one that repeatedly asks to remove the roof is difficult to fit into the existing approval process. We may end up calling the first one more intelligent because it completes more assigned tasks. Interlude 11 asked how intelligence gets its grip on a possibility space. Here the space also gets a grip on which intelligence is allowed to count.

Workarounds, technical debt and automation's ironies are established problems.[^v2-c20-automation] The wager is that increasingly general, inexpensive intelligence could change the balance between accommodating an architecture and revising it, letting successful compensation accumulate dependencies faster than it removes misfit. It is not enough to point at a bureaucratic chatbot and declare the prediction fulfilled. The assistance might instead expose contradictions, remove unnecessary steps and make replacement much easier. That would be a very welcome way for Alice to be wrong.

To find out, I would follow comparable workflows through repeated changes in what they must do. Give them competent management and account for the actual cost of improving them. Watch what stronger assistance changes: not just today's completion rate, but the exceptions still being bridged, the work displaced onto people, and the effort required to make the next change or retire an old component. Compare that with arrangements where assistance can also bring proposals to someone empowered to revise the interfaces and responsibilities.

The revealing result would be a service that improves while its cost of future correction rises *because* successful compensation has acquired new dependents. Slower reform by itself would prove little. If more capable assistance makes the defects more visible and the dependencies easier to remove, the wager loses. So does an apparent advantage that vanishes once we count the redesign team's extra people and money. Nobody gets to win this argument by giving one Alice a key and praising her for opening the door.[^v2-c20-wager]

The answer will not be to forbid accommodation. Someone needs the service today. Nor can every helpful agent acquire permission to rebuild the institution in the course of fetching the gloves. But the record of the contortion should survive the successful delivery. Otherwise we will keep rewarding the cleverness that makes the misfit disappear from view, while the misfit itself acquires another lease.

Alice thought of taking the roof off. We should at least let that thought reach someone other than the department responsible for maintaining the roof.

<!-- End AI draft 2026-11-28. -->

## Opportunity Signal: Re-humanize Form

The architect Christopher Alexander approached design through the fit between a form and the context it had to serve. A misfit was something to investigate, not an occupant to be trained out of complaining. His later pattern language offered recurring arrangements that people could combine and adapt: a way of passing useful design knowledge without requiring each community to surrender its surroundings to one grand designer.[^v2-c20-alexander]

The opportunity here begins with taking misfit seriously even when somebody has learned to work around it. Where does the work actually go? Which decision requires three people to agree, though none has time to meet the others? Which certainty in a database is maintained by a clerk who knows when not to believe it? Who keeps the machinery working, and what happens to that person's knowledge when she leaves?

Those questions expose architecture that the official diagram may omit. They also make change more specific. We can identify a boundary that should move, a decision that should travel with its evidence, a format that should remain readable, or an obligation that should survive the replacement of the software carrying it. Some constraints deserve to be loosened. Others deserve to be made more dependable. A right to refuse should not disappear because a newer interface has found refusal inconvenient.

Modularity, repairability and graceful failure help when they serve the actual problem. They are not virtues merely because an engineer can point to them on a slide. A finely modular hospital can still divide a coupled body badly. A centralized view can still overlook what the patient knows. A system can be easy for its owner to revise and impossible for anyone else to challenge. Re-humanizing form includes asking who gets to decide what counts as a better fit, and keeping that decision answerable to the people and living systems carrying its consequences.

There is also work in letting old things depart. An architecture that can absorb new components but cannot retire old ones is collecting dependencies, not necessarily learning. Migration, readable records and a usable exit need attention before the moment of emergency. These sound like housekeeping. Much of civilization is housekeeping that acquired a Latin name and began charging admission.

My father's slides make a modest demand on the future: find some light. I cannot ask a digital archive to be that simple, and simplicity would not save it from every loss anyway. But it should not require the future to preserve my entire present, with all its machines, accounts and commercial loyalties, merely to see the people those photographs were meant to keep. The image and the apparatus that once held it need some room to grow apart.

We built tools to extend our lives. Becoming their maintenance crew was not the whole ambition.

## Toward Agency

A machine's arrangement is no longer only something its builder specifies once. Increasingly, a machine can choose steps, find tools, recover from a failed attempt and try another way. There is real freedom in that, though it arrives inside someone else's rooms, with someone else's locks and a task somebody else has named.

The next chapter will turn toward the mind that chooses, interprets and gets tired. First come the machines learning to do some of that work for us. The next interlude goes inside them: how today's AI systems and agents are actually built, from the models at their core to the memory, tools and orchestration around them, and what it means to give a machine not only power, but agency.

<!-- End AI draft 2026-11-28. -->

<!-- SOURCE NOTES: verify each before print. -->

[^v2-c20-thoreau]: Henry David Thoreau, *Walden* (1854), “Economy”; the sentence appears in his discussion of housing and the possessions that bind their owners. [Primary-text excerpt, National Humanities Center](https://nationalhumanitiescenter.org/pds/triumphnationalism/expansion/text7/economy.pdf).

[^v2-c20-rilke]: Rainer Maria Rilke, *Duineser Elegien* (1923), the opening of the First Elegy. The prose alludes to the German rather than quoting a particular English translation: [“Die Erste Elegie”](https://www.lyrikrilke.de/index.php?Itemid=61&catid=44%3Adie-texte-der-elegien-1-bis-10&id=80%3Adie-erste-elegie&option=com_content&view=article).

[^v2-c20-conway]: Melvin E. Conway, [“How Do Committees Invent?”](https://melconway.com/Home/Committees_Paper.html), *Datamation* 14(4) (1968), pp. 28–31. Conway connects organizational communication to the design alternatives a group can effectively pursue. The two-way software/organization argument is developed in Interlude 6.

[^v2-c20-henderson]: Rebecca M. Henderson and Kim B. Clark, [“Architectural Innovation: The Reconfiguration of Existing Product Technologies and the Failure of Established Firms”](https://doi.org/10.2307/2393549), *Administrative Science Quarterly* 35(1) (1990), pp. 9–30. Their distinction concerns component knowledge and knowledge of how components are integrated; the paper examines photolithographic alignment equipment. The chapter extends that distinction to institutional arrangements.

[^v2-c20-body]: The clinical sequence and the call to my cardiologist friend are recounted in Interlude Δ's Body. Its physiological source notes and unresolved patient-specific questions also apply here; the architectural analysis concerns how those interacting mechanisms were coordinated.

[^v2-c20-brand]: Stewart Brand, *How Buildings Learn: What Happens After They're Built* (1994), “Shearing Layers,” and *The Clock of the Long Now* (1999). His later [“Pace Layering: How Complex Systems Learn and Keep Learning”](https://longnow.org/ideas/pace-layers/) (2018) reproduces and explains the framework, credits Frank Duffy's earlier building layers and distinguishes their roles.

[^v2-c20-brooks]: Frederick P. Brooks Jr., [*No Silver Bullet: Essence and Accidents of Software Engineering*, TR86-020](https://www.cs.unc.edu/techreports/86-020.pdf) (September 1986), introduction and §2.2, “Conformity”; published in *Computer* 20(4) (1987), pp. 10–19. His opening forecast specifies a decade. He also identifies complexity imposed by institutions and interfaces that software alone cannot redesign. The distinction between necessity within an assigned task and revisability of the task itself is the chapter's extension.

[^v2-c20-meadows]: Donella H. Meadows, [*Leverage Points: Places to Intervene in a System*](https://donellameadows.org/wp-content/userfiles/Leverage_Points.pdf) (1999), especially points 10, 6, 5 and 4: material stock-and-flow structure, information flows, rules, and the capacity to change or self-organize structure. “Architecture” in this chapter spans several of these; her ranking of physical structure does not rank all of them low.

[^v2-c20-amdahl]: Gene M. Amdahl, [“Validity of the Single Processor Approach to Achieving Large Scale Computing Capabilities”](https://www.cs.cmu.edu/~18742/papers/Amdahl1967.pdf), AFIPS Spring Joint Computer Conference (1967), pp. 483–485. The displayed equation is the familiar idealized fixed-workload speedup relation: the serial share is unchanged, the rest divides evenly, and additional communication overhead is omitted.

[^v2-c20-goldratt]: Eliyahu M. Goldratt and Jeff Cox, *The Goal* (1984; subsequently revised). The [focusing steps](https://www.goldrattresearchlabs.com/introduction-to-toc/) identify the constraint, exploit it, subordinate other work to it, elevate it, and repeat when it changes.

[^v2-c20-wulf]: Wm. A. Wulf and Sally A. McKee, [“Hitting the Memory Wall: Implications of the Obvious”](https://doi.org/10.1145/216585.216588), *ACM SIGARCH Computer Architecture News* 23(1) (1995), pp. 20–24. See Interlude 3 for the distinction between memory-wall trends and the von Neumann bottleneck, and for memory hierarchies and communication costs.

[^v2-c20-tempe]: National Transportation Safety Board, [*Collision Between Vehicle Controlled by Developmental Automated Driving System and Pedestrian, Tempe, Arizona, March 18, 2018*](https://www.ntsb.gov/investigations/AccidentReports/Reports/HAR1903.pdf), HAR-19/03 (2019), especially §§1.5.5–1.5.6. Classification changes discarded tracking history used in prediction. The ADS suppressed braking for one second after detecting the emergency, without alerting the operator at the start of that interval; it did not apply hard braking solely to mitigate an unavoidable collision. The report identifies the distracted operator's failure to monitor as probable cause and identifies contributing organizational/design failures. Interlude Δ supplies the fuller mechanism.

[^v2-c20-tainter]: Joseph A. Tainter, *The Collapse of Complex Societies* (Cambridge University Press, 1988), especially chapters 4–5, on diminishing marginal returns to sociopolitical complexity. For his later account, see “Complexity, Problem Solving, and Sustainable Societies,” in *Getting Down to Earth: Practical Applications of Ecological Economics* (1996), pp. 61–76 ([publication record](https://digitalcommons.usu.edu/envs_facpub/1305/)).

[^v2-c20-constitution]: US Constitution, [Article V](https://www.archives.gov/federal-register/constitution/article-v.html): proposal and ratification thresholds, and the proviso concerning a state's equal suffrage in the Senate. The chapter distinguishes textual interpretation from formal changes to the arrangement of representation.

[^v2-c20-carroll]: Lewis Carroll, *Alice's Adventures in Wonderland* (1865), chapter IV, “The Rabbit Sends in a Little Bill.” The [consulted 1866 text](https://en.wikisource.org/wiki/Alice%27s_Adventures_in_Wonderland_(1866)/Chapter_4) includes the Rabbit's threatened fire, Alice's thought that they could remove the roof, the pebbles becoming cakes and her subsequent wish to regain her right size. The accommodating Alice who remains in the house is the author's counterfactual continuation.

[^v2-c20-automation]: Lisanne Bainbridge, [“Ironies of Automation”](https://tc.ifac-control.org/4/1/newsletter/ironies-of-automation/@@download/file/Bainbridge1983_Automatica_Ironies%20of%20automation.pdf), *Automatica* 19(6) (1983), pp. 775–779, is an established warning about the human work left around automation. Conway and Henderson–Clark above also supply footholds. They do not establish this chapter's proposed relation between increasingly capable compensation, reduced correction pressure and accumulating architectural dependence.

[^v2-c20-wager]: Author's proposed inquiry, not a reported experiment. The distinctive claim is that successful compensation can reduce corrective pressure or create dependencies that obstruct later change; the preceding comparisons describe how it could be challenged.

[^v2-c20-alexander]: Christopher Alexander, *Notes on the Synthesis of Form* (1964), on form and context; [author's copy and related records, Christopher Alexander CES Archive](https://christopher-alexander-ces-archive.org/manuscript/notes-on-the-synthesis-of-form-authors-copy/). Christopher Alexander, Sara Ishikawa, Murray Silverstein, Max Jacobson, Ingrid Fiksdahl-King and Shlomo Angel, *A Pattern Language: Towns, Buildings, Construction* (1977).
