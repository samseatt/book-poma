![](../assets/shared/chapter-arrow.png)

<!-- AI-assisted: revised from Sam's draft; the vignette is Sam's own, extended from his notes; awaiting Sam's pass. -->

CHAPTER 20

# The Still Machine

*The Stasis of Our Tools*

*ARCHITECTURE*

> "But lo! men have become the tools of their tools." --- **Henry David Thoreau**, *Walden* (1854)

I have an unusual photo collection. Not because the pictures are unusual, but because the absence is. My life exists in frames, early frames and late frames, and then a long, silent gap in the middle where a whole era should be. It's not that nothing happened. It's that the machine I trusted to remember for me decided, without consulting me, that it was time to forget.

The earliest images are physical: printed photos, and slides my father took. They fade the way honest things fade. They yellow at the edges, collect dust and smell faintly of old rooms and old paper. But they don't disappear. The technology is simple, and because it's simple, it's legible. You can hold a slide up to the light, and it will still speak, softly, imperfectly, but faithfully. No software license required. No terms of service. Just light.

Then came digital, and with it the first great lie of modern tools: that because something is stored as bits, it's therefore safe. My photos lived on hard drives, and the hard drives lived under a superstition I practiced with the devotion of a man who believes in insurance only after the fire: *One of these years, I'll back it up.*

Here I should confess something. Early in my career, I helped build disk drives. I spent months beside Sage, my mentor in the Bay Area, writing the servo patterns that let a drive's heads find their tracks on a spinning platter, a few millionths of an inch above oblivion. I knew, better than almost anyone, exactly how a drive dies. And I still didn't back up. The cobbler's children go barefoot; the disk-drive engineer's photos go to the great platter in the sky.

The laptop that carried most of the decade crashed. Not misplaced, not soaked, not stolen: it simply died, the way machines die, quietly, internally and with all the sympathy of a brick. The repair people shrugged, in the professional tone that means *you may grieve now*. The photos became ghosts trapped in tracks on a platter, present in some physical sense, but practically unreachable. Other years didn't crash so much as languish: on a couple of external drives and a few retired laptops, each holding its share of the past, set aside with the intention of getting the data off them later. Later came, and the heads have probably seized, and the hardware that could read those drives has passed from equipment into archaeology. I'd always assumed the Y2K problem had been solved. It turns out it arrived for me after all, in a different form: a lost decade, from roughly 2000 to 2010, spanning the years between my first digital camera and the phone that finally put my photos everywhere at once.

And even if I recovered them, who would look? Rilke asked who, if he cried out, would hear him among the angelic orders. Among the orders of the digital, a few thousand rescued photos would be a whisper in a hurricane. Because the tools improved. The cloud arrived, replicated, synchronized and endlessly redundant. Now I have tens of thousands of photos, a million copies of each moment, each with a trillion pixels (I exaggerate, but not in spirit), searchable, sortable and tagged by faces and places. My phone surfaces "memories" I didn't request, on days I hadn't planned to remember. It mourns on my behalf and celebrates for me. Occasionally, it picks a photo in which everyone looks slightly haunted and calls it *Highlights*. The system smiles at me, corporate, benevolent and immaculate, as if to say: *See? Nothing is ever lost again.* Except your time. And sometimes your dignity.

So a strange question follows, one the brochures don't volunteer: when everything is saved, what counts as memory? When retrieval becomes an endless scroll, abundance starts to feel like a prank, the cure arriving with a new disease, signal collapsing into noise. The machine solved the problem of disappearance, and offered me a new problem: meaning.

## The Tool Before the Trap

A tool begins as a mercy. It's easy to forget that, after living long enough among machines that disappoint us, distract us, watch us and lock us in. A photograph rescues a face from forgetting; a hard drive rescues memory from paper's fragility; the cloud rescues files from the solitary death of one machine; a bureaucracy rescues coordination from the limits of village memory; a hospital rescues care from the amateur heroics of a desperate family. Tools solve real failure modes, which is why we build them, spread them and eventually trust them with more of ourselves than prudence would recommend.

But every extension has a geometry. A tool solves one problem by introducing a form, and the form introduces a bias. The photograph preserves the face but can cheapen remembering into scrolling. The cloud solves disappearance and creates an abundance so indiscriminate that it buries what it saves. The still machine of this chapter's title usually doesn't stop. It keeps running, beautifully, while its form quietly resists the purposes now being asked of it. We built tools to extend ourselves; then we built systems around the tools; then the systems hardened into forms; and then the forms began deciding which human purposes were easy, expensive or effectively impossible. That's where critique has to shift from the use of a tool to its architecture.

## The Systems Lens: Architecture, Constraints and the Shape of What a System Can Be

A system's **architecture** is the way its parts are arranged so that functions become possible: memory here and computation there, sensing here and action there, management here and labor there, center here and edge there. It isn't design in the decorative sense. It's the organization of possibility, determining what a system can do easily, what it can do only at great cost, what it can't do at all and what it will keep pretending it can do long after the strain is obvious. Donella Meadows placed physical structure low among her leverage points, because it's so hard to change once built, and that's precisely the problem this chapter is about: the slowest thing to change is the thing that most decides what can change.

### Architecture is frozen history

Every architecture is a sediment of earlier decisions. A city's grid remembers its old transport; a bureaucracy remembers the crisis for which it was first assembled; a software stack remembers the hardware limits and business pressures of its early years; a chip remembers a time when arithmetic was expensive and moving data was cheap. Systems rarely begin from first principles. They accrete, inherit, patch and preserve compatibility with older layers, because replacing a foundation is expensive and frightening. So a system's behavior often reflects not what it wants, but what its architecture permits.

Architecture also remembers the people who built it. In 1968, the programmer Melvin Conway observed that organizations which design systems are constrained to produce designs that copy their own communication structures: four teams writing a compiler, the joke went, will produce a four-pass compiler.[^v2-c20-conway] **Conway's law** has proved one of the most reliable observations in software engineering, and it reaches far beyond software. A hospital organized by specialty, with a cardiology team, a gastroenterology team and a nephrology team, each reading its own organ, will tend to produce diagnoses organized by organ. My father's illnesses were, in large part, one illness, a failing right heart backing up into liver, gut, kidneys and lungs. The hospital's architecture saw four.

### Layers that change at different speeds

The writer Stewart Brand, studying why some buildings adapt gracefully over centuries and others decay or are torn down, noticed that a building is really several buildings, changing at different speeds: the site, which is nearly eternal; the structure, which lasts decades or centuries; the skin, the services such as wiring and plumbing, the space plan of walls and rooms, and the "stuff" inside, each changing faster than the last.[^v2-c20-brand] Buildings that last, he found, are those whose fast layers can change without disturbing their slow ones: the plumbing replaceable without moving a wall, the walls movable without touching the frame. Buildings that fail are those whose layers are bound so tightly that every small change requires a large one. He called the boundaries between them shearing layers, and later generalized the idea into "pace layering" for whole civilizations, from fashion, which changes fastest, through commerce, infrastructure, governance and culture, to nature, which changes slowest.

It's the most useful framework I know for this chapter's question. A system becomes a still machine when its fast-changing parts are locked to its slow ones, so that changing anything means changing everything, which, in practice, means changing nothing. Interlude 17's encapsulation and Interlude 18's protocols are, among other things, techniques for keeping layers sheared: letting the inside of a component change without breaking the promises at its interface.

### Constraints are the shape of the possible

Innovation is often described as a matter of imagination, but imagination enters a field already bounded by constraints: in physical systems, energy, heat, latency, bandwidth, noise and materials; in social and technical ones, legibility, staffing, regulation, backward compatibility, procurement cycles and cognitive load. A constraint isn't merely a problem. It's the contour of what's feasible.

The computer scientist Fred Brooks drew the most useful distinction about constraints in software, in a 1986 essay titled "No Silver Bullet." **Essential complexity** belongs to the problem itself: the tangled rules of tax law, the real variety of human bodies. **Accidental complexity** is created by our tools and methods: clumsy languages, mismatched systems, layers of patches.[^v2-c20-brooks] Better tools can remove accidental complexity, and much of the history of computing has been doing just that. But no tool removes essential complexity, which is why Brooks predicted, correctly, that no single advance would ever make software ten times easier to build. A still machine is often one in which accidental complexity has grown until it hides the essential, and no one can tell anymore which constraints come from the world and which from the tools.

### Bottlenecks rule

In any chain of processes, the slowest step sets the pace of the whole. In 1967, the computer architect Gene Amdahl put a number on it: if a fraction of a task can't be sped up, then no amount of speed applied to the rest can make the whole go faster than that fraction allows. If even five percent of a program must run step by step, a thousand processors working on the rest can make it, at most, twenty times faster.[^v2-c20-amdahl] The physicist and management writer Eliyahu Goldratt turned the same insight into a management philosophy, the **theory of constraints**, in his 1984 novel *The Goal*: find the bottleneck, make it work at full capacity, subordinate everything else to it and only then look for the next one.[^v2-c20-goldratt] The corollary is uncomfortable. Improving anything other than the bottleneck is an illusion; it makes a system busier without making it better, Chapter 12's motion without change.

### Scale and optimization

Scaling changes the nature of a problem. What works for ten works differently for ten million, and what's an inconvenience at one scale is a catastrophe at another. And optimization, pursued far enough, makes a system more rigid: every inefficiency removed is also a buffer removed, Chapter 19's slack, and every process tuned for the expected case is tuned against the unexpected one. The most efficient system for today's conditions is often the least able to adapt to tomorrow's, which is why the architectures that lasted longest, from the internet's protocols to the US Constitution, were deliberately underspecified.

### The diminishing returns of complexity

The anthropologist Joseph Tainter, studying why ancient societies from the Western Roman Empire to the Maya collapsed, proposed an answer that applies uncomfortably to modern ones. Societies solve problems by adding complexity: more administrators, more specialists, more rules, more infrastructure. At first, each addition pays for itself handsomely. But the returns diminish, until each new layer of complexity costs more than it yields, and the society, now carrying an enormous overhead, can no longer afford to meet the next crisis. Collapse, in his account, is a rapid return to simpler, cheaper forms.[^v2-c20-tainter] A still machine is complexity past its point of diminishing returns: still running, still costly and increasingly unable to buy the adaptation it was built to provide.

### Machines aren't only physical

Finally, the machines of this chapter aren't only made of metal and silicon. A bureaucracy is a machine for processing cases; a school, a machine for moving children through grades; a legal code, a machine for turning disputes into decisions; a market, a machine for turning wants into prices. Each has an architecture, with its inputs, its throughput, its bottlenecks and its frozen history, and each can become still in exactly the ways a physical machine can.

## The Industrial Form

Many of our institutions weren't designed for souls. They were designed for scale. That isn't a moral error; it began as a solution to coordination, once populations thickened, cities grew and records multiplied, and it was one of civilization's great achievements. But it came at the price of flattening. The industrial form assumes that people can be processed in batches, that work can be divided into standard steps, that throughput is the measure of success and that whatever doesn't fit the form is an exception. Once those assumptions are built into an architecture, they stop looking like choices. A school becomes a scheduling problem; a hospital, a throughput problem; a worker, a role; a citizen, a case; a patient, a protocol; and a child, a test score with legs. That's why so many people living under advanced systems feel not cared for but managed. The promise is civilization. The feeling, too often, is a queue.

And our new tools have too often been layered on top of the old forms rather than used to escape them. We digitized the queue; we didn't transcend it. Data systems make the sorting faster, dashboards make the proxies prettier and AI makes the classification more scalable, but if the underlying architecture still flattens people into cases, the new tools flatten them faster.

## Failure Modes of the Still Machine

A still machine isn't necessarily broken. It may run beautifully and impress everyone who measures it. Its failures tend to recur in five ways. It's **brittle**, precise under the conditions it was designed for and helpless when reality changes costume. Its **bottlenecks are captured**: whoever controls the narrowest point, a chip foundry, a platform's app store, a hospital's bed manager, controls the whole. It's **over-optimized**, tuned so finely for the expected case that the unexpected one breaks it. It's **opaque and locked in**, too complex to question and too entangled to leave, as Chapter 17 described for models and Chapter 16 for coupled systems. And its **innovation is misaligned**, improving relentlessly in directions that serve its metrics, engagement, throughput, quarterly growth, rather than the purposes it was built for.

## Three Machines That Kept Running

The pattern appears in three very different substrates.

The first is **computing infrastructure** itself. For decades, progress in computing was narrated as though arithmetic were destiny: pack in more transistors, raise the clock speed, and history would follow. But processors became so fast that they spend much of their time waiting for data to arrive from memory, a gap engineers call the **memory wall**, and moving data now costs far more energy than computing on it. The architecture inherited from John von Neumann's 1945 design, which separates memory from processing and connects them through a narrow channel, has become a bottleneck that more transistors can't remove.[^v2-c20-wulf] Interlude 20 will touch on the alternative architectures, from neuromorphic chips to processing in memory, that try to escape it.

The second is the **AI toolchain**. Today's AI systems are built on stacks of inherited forms: data pipelines designed for analytics, benchmarks designed for competitions, deployment patterns designed for web services and business models designed for advertising. Models are optimized for the benchmarks that measure them, and benchmarks, as Goodhart warned, stop measuring once they're targets. The danger isn't that the tools fail. It's that they succeed at the wrong things, at scale.

The third is the **institutional machine**, and the caseboard shows it in all four specimens. In the **Body**, Conway's law: a hospital organized by organ, reading one illness as four. On the **Boulevard**, a perception system built from separate modules, each optimizing its own piece of the problem, detection, classification and prediction, none responsible for the whole, so that when one module kept changing its mind, no other could catch the person it was losing; and above it, an urban architecture built around the car, which self-driving vehicles automate rather than question. At the **Ballot**, a constitutional architecture designed for a small agrarian republic, still running a continental superpower, its slow layers, the Senate's composition and the Electoral College, nearly impossible to change. And in the **Bible**, a canon closed centuries ago, its architecture outlasting every one of its builders, held open only by the interpreters who keep reading it anew.

One pattern, three substrates: the machine still runs, and the form it runs in resists the work now asked of it.

## Why We Keep Building Sideways

If the problem is architectural, why don't we change the architecture? Because the costs of replacing a foundation are immediate and concentrated, while its benefits are distant and diffuse. Because compatibility with what exists is always the cheapest next step, and each such step deepens the commitment to what exists. Because the people best placed to change an architecture are usually the ones whose careers it built. Because new tools are easier to sell as upgrades than as replacements. And because, as Brand found with buildings, the slow layers are the ones nobody dares touch, so all the energy of innovation flows into the fast layers instead: new features, new interfaces, new apps, ever more motion on the surface of a structure that doesn't move. We keep building sideways, adding wings to a house whose foundation we've stopped examining.

## Alice in the Rabbit's House: Too Big for the Room

*The conjecture, in one line: a system that has grown inside an architecture built for something smaller will be wedged, and the household's remedies, applied from outside, will only make it worse.*

<!-- Initial ideas for Sam to develop. -->

Sent by the White Rabbit to fetch his gloves and fan, Alice finds a little bottle in his house and, without a label to warn her, drinks it. She grows until she fills the room, one arm out of the window and one foot up the chimney, unable to move. Outside, the Rabbit and his household confer. They try to climb in through the window and fail. They send Bill, the lizard, down the chimney, and Alice kicks him back out into the sky. They throw pebbles through the window, which turn into little cakes, and Alice, eating one, shrinks and escapes.[^v2-c20-carroll]

Several conjectures for this chapter:

- **Growth inside a fixed architecture produces a wedge, not a better house.** Alice didn't break the Rabbit's house; she outgrew it. Many still machines are institutions whose functions have grown past the form built to hold them.
- **The household works on the house, not on the fit.** The Rabbit's servants try windows, chimneys and ladders, all tactics for entering the structure as it is. None of them asks whether the house, or Alice, should change.
- **Some interventions are absorbed and rebound.** Bill goes down the chimney and comes flying back out. Reforms sent down an architecture's narrow channels often return in kind.
- **The way out was to change scale, not to fight the walls.** Alice escapes only when something changes her size. Sometimes a stuck system can't be renovated from within; it has to be re-scaled, decomposed into parts that fit, or rebuilt.

## Opportunity Signal: Re-humanize Form

The opportunity here isn't to abandon complex tools, nor to romanticize simple ones. It's to design forms that fit human purposes, and to keep them able to change as those purposes do.

The architect Christopher Alexander spent his career on that problem. In *Notes on the Synthesis of Form*, he argued that good design is a matter of fit between a form and its context, achieved by removing the misfits one by one, rather than imposing a grand plan; in *A Pattern Language*, he and his colleagues collected more than two hundred patterns, from the layout of towns to the placement of a window seat, each a tested solution to a recurring human problem, which people could combine to shape their own surroundings.[^v2-c20-alexander] His patterns, little known to most architects, became famous in software, where they inspired the design patterns that programmers still use, a strange but fitting migration from buildings to code.

That suggests a direction. **Fit before scale**: design forms around the people and purposes they serve, and scale them only as far as they keep fitting. **Shear the layers**: keep fast-changing parts separable from slow ones, so that a system can adapt without demolition. **Find the real bottleneck** before improving anything else. **Reduce accidental complexity** relentlessly, and respect the essential kind. **Organize to match the problem**, since Conway's law guarantees that a system will mirror whoever builds it; build teams around whole problems, like whole patients, rather than around parts. And **keep the old legible**, so that what we store, like my father's slides, can still be read by the next generation without the machine that wrote it.

That isn't yet a blueprint. It's a principle: a tool should remain answerable to the life it serves, and the architecture around it should remain changeable by the people who live inside it.

## Toward Agency

We used to build machines that waited to be used. The machines we're building now act. They read, write, plan, search, call tools and pursue goals over many steps, on our behalf and, increasingly, on their own initiative. Their architecture is new, but it's built on all the inherited forms this chapter has examined. The next interlude goes inside them: how today's AI systems and agents are actually built, from the models at their core to the memory, tools and orchestration around them, and what it means to give a machine not only power, but agency.

<!-- SOURCE NOTES: verify each before print. -->

[^v2-c20-conway]: Melvin E. Conway, "How Do Committees Invent?" (1968), *Datamation* 14(4): 28–31.

[^v2-c20-brand]: Stewart Brand, *How Buildings Learn: What Happens After They're Built* (1994); *The Clock of the Long Now* (1999), on pace layering.

[^v2-c20-brooks]: Frederick P. Brooks Jr., "No Silver Bullet: Essence and Accidents of Software Engineering" (1986; published 1987 in *Computer* 20(4): 10–19).

[^v2-c20-amdahl]: Gene M. Amdahl, "Validity of the single processor approach to achieving large scale computing capabilities" (1967), AFIPS Spring Joint Computer Conference.

[^v2-c20-goldratt]: Eliyahu M. Goldratt and Jeff Cox, *The Goal* (1984).

[^v2-c20-tainter]: Joseph A. Tainter, *The Collapse of Complex Societies* (1988).

[^v2-c20-wulf]: Wm. A. Wulf and Sally A. McKee, "Hitting the Memory Wall: Implications of the Obvious" (1995), *ACM SIGARCH Computer Architecture News* 23(1): 20–24.

[^v2-c20-alexander]: Christopher Alexander, *Notes on the Synthesis of Form* (1964); Christopher Alexander, Sara Ishikawa and Murray Silverstein, *A Pattern Language* (1977).

[^v2-c20-carroll]: Lewis Carroll, *Alice's Adventures in Wonderland* (1865), chapter 4.
