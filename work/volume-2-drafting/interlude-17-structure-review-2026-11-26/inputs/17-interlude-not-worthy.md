![](../assets/shared/interlude-gear.png)

<!-- AI-assisted: revised from Sam's vignette and drafted to the new plan; awaiting Sam's pass. Diagram requests for Codex are marked DIAGRAM. -->

<!-- Spine revision, 2026-11-26 (Claude), per Codex's interlude allocation ("17 · ENCAPSULATION": boundaries that protect first; security, identity, authority, isolation, privacy and recovery; the IoT fleet under hostile automation; whether untrusted input can acquire authority; physical recovery as well as data). Vignette restored to Sam's original wording. Base: 17-interlude-before-codex-spine.md. See rung-17-interlude-note-for-codex.md. -->

INTERLUDE 17

# Protective Boundaries

*Secrecy, Trust and the Craft of Keeping Things Safe*

*ENCAPSULATION*

Maybe my father was away that night. Or maybe my mother was simply doing what mothers have done since the invention of children: making one final sweep through the house to ensure nobody had wandered into fever, fire or philosophy.

Whatever the cause, she found me awake.

I was in grade four, which is an age at which a person is old enough to absorb stories and young enough to be governed by them like a minor colony. She asked why I was still up, and I told her the truth as I then understood it: I was afraid of Wee Willie Winkie.

This was not, in my mind, an unreasonable concern. The man had a long and troubling history of roaming through neighborhoods at improper hours, peering through windows and involving himself in the sleep schedules of minors. If that kind of behavior showed up in the news today, we would not answer it with nursery rhyme. We would answer it with legislation. But in those days, he was still operating under literary immunity.

Apparently the bedtime story had tripped over its own shoelaces. A character designed to encourage sleep had somehow become the very reason I couldn't manage any.

My mother understood the bug immediately. She did not deliver a lecture on metaphor, folklore or the ontological limits of Scottish verse. She did what practical adults do when a system fails in production: she issued a patch.

"Get up," she said.

She led me out of my room, past my parents' bedroom and into their walk-in closet, a place that, to a child, already felt like restricted access. The adult world keeps many of its mysteries in closets: coats, secrets, travel bags and objects whose purpose seems to begin only after childhood has been escorted from the room.

Then she pointed to a black furry garment hanging there. What it actually was, I could not then have said. Some accessory: a wrap, a stole, a bolero. For all I knew, women of a certain elegance occasionally skinned medium-sized nocturnal men for fashion. The point was not taxonomy. The point was fur.

"There," she said. "There's no more Wee Willie Winkie. Your father killed him. That's his fur."

Then she pointed to my father's double-barreled shotgun standing in a dusty corner like a retired theological argument.

The case was airtight. There was authority. There was evidence. There was weaponry. And, above all, there was my mother, who in those years ranked very high in my internal hierarchy of trusted sources.

So I believed her. Not tentatively. Not "for now." I believed her with the full, clean confidence only a child can bring to an absurdity that has been properly supported by props.

And to her everlasting credit, it worked. I was no longer afraid of Wee Willie Winkie. My mother had solved one story with another.

That is one of the oldest engineering feats in human civilization. Not just hiding, not just lying, but **encapsulation**: taking a messy interior reality and wrapping it in a cleaner interface that the user can actually live with. Good parents do this. So do doctors, diplomats, software designers, teachers, architects, statesmen, priests and con artists, though not always in that order, and not always for the same reasons. The point is the same: you do not expose the raw internals to every participant. You create a boundary. You hide dangerous complexity. You present what the receiving mind can safely process.

Of course, every elegant patch creates its own bugs. I quickly realized I was in possession of privileged intelligence of the highest order: my father had killed Wee Willie Winkie. Not figuratively. Killed him dead. We had the hide. We had the firearm. We were, in effect, the household that had solved the Winkie problem once and for all.

Naturally I began telling people. "You know what? My dad killed Wee Willie Winkie." I expected awe. Perhaps envy. Perhaps a certain civic gratitude.

What I received instead was the blank, patient disbelief children reserve for one another's finest nonsense. They had heard many things on playgrounds and were in no hurry to make room for one more. My revelation entered the market and failed to clear.

Still, the episode stayed with me, partly because it was funny, partly because it worked, and partly because it taught me something I wouldn't have had the words for then. A protected truth is not the same thing as the truth. A useful fiction is not harmless just because it is useful. And whenever someone decides what must remain inside the box, the old political question appears at once: **who gets to know what lies within, and who gets to decide?**

That is the terrain of this interlude. The previous chapter explored the cages built by models, myths and inherited stories. This interlude steps one level lower, into the craft of boundaries themselves: the ways systems hide, shield, encrypt, wrap and selectively reveal. Sometimes those boundaries preserve dignity, safety and autonomy. Sometimes they harden into censorship, exclusion and control. Sometimes, like many competent things humans build, they do both at once. Cryptography is only the mathematical descendant of an older instinct: not everything should be exposed, not everyone should see the internals, and survival often depends on deciding what remains inside the wall.

The challenge, then, is not whether to hide. The challenge is to know when a boundary is a shelter, and when it has quietly become a cage.

<!-- AI draft, 2026-11-26. -->
There's a second question folded inside the first, and it's the one this interlude will press hardest. The fur was evidence because of who presented it. Authority traveled with my mother's voice, and the story inherited it, which is exactly how a boundary is most often breached: not by smashing the wall, but by a message arriving in a voice the inside already obeys. My playmates, who didn't share the household's trust, were perfectly secure. They simply refused to grant the story any authority at all.
<!-- End AI draft 2026-11-26. -->

## The Wisdom of Walls

Every living thing begins with a boundary. A cell is, first of all, a membrane: a double layer of fatty molecules that keeps the cell's chemistry in and the world's out, studded with channels and pumps that let particular things cross, under particular conditions. Without the membrane, there's no inside, and without an inside, nothing can be kept, built or regulated.

<!-- AI draft, 2026-11-26. -->
The membrane doesn't check identity, though. It checks shape. A receptor admits what fits it, and that's the cell's oldest vulnerability. A virus is a forged key and a forged letter at once. The coronavirus behind COVID-19 carries a spike protein shaped to fit a receptor called ACE2 on the surface of certain human cells, and once it's inside, its RNA is read by the cell's own ribosomes as if it were the cell's own instructions. Nothing in the machinery asks where the message came from. The cell's factories build the invader's parts on the invader's orders, because in a ribosome's world, anything written in the right alphabet is a command.[^v2-i17-ace2]

So the body added a second boundary, one that checks provenance rather than shape. Most cells continuously display fragments of the proteins they're making on molecules called MHC class I, a running sample of their interior held up at the window. Passing T cells inspect the samples. A cell showing fragments of foreign proteins, a virus's or a mutation's, is killed.[^v2-i17-mhc] It's an inspection of every cell, all the time, with no trust carried over from yesterday's check. The system has the two failure modes every guard has. It can attack the self it was built to protect, which is autoimmunity, and it can be evaded by an interior that stops showing itself: many cancers survive by displaying less at the window.
<!-- End AI draft 2026-11-26. -->

Software engineers learned the first lesson, the value of a hidden interior, in their own way. In 1972, David Parnas argued that the best way to divide a large program into modules wasn't by the steps of its processing, but by the decisions most likely to change: each module should hide one such decision behind an interface, so that changing it wouldn't ripple through the rest of the program.[^v2-i17-parnas] He called it **information hiding**, and it became the foundation of the objects and classes of Interlude 13: an object exposes what it can do and hides how it does it. The engineering term for the practice is **encapsulation**, and its payoff is the one Chapter 17's nesting promised. A component whose interior is hidden can be trusted, replaced and improved without anyone else needing to understand it, as long as its interface keeps its promises.

The same principle protects as well as organizes. A house keeps its interior private behind walls and a lock; a ship divides its hull into watertight compartments, Chapter 16's firebreaks in steel; an organization keeps its sensitive information on a need-to-know basis. In each, a boundary does two things at once. It keeps the inside safe from the outside, and it lets the inside cooperate with the outside on controlled terms, through doors, windows, counters and interfaces. Encapsulation isn't isolation. It's governed exchange, and the governing is where the trouble lives.

## Thinking Like a Defender

Security, the deliberate design of protective boundaries, begins with naming what's being protected. Practitioners usually start with three properties. **Confidentiality** means that information is seen only by those entitled to see it. **Integrity** means it isn't altered without authorization, or that any alteration can be detected. **Availability** means that it, and the systems that hold it, are there when needed. To these, most add **authenticity**, being sure that a message or a person is who it claims to be; **accountability**, being able to trace actions to those who took them; and **privacy**, the right of people to control information about themselves, which isn't the same as confidentiality, since a system can keep your data perfectly confidential from outsiders while using it freely itself.

These properties pull against one another. Locking a system down tightly improves confidentiality and hurts availability; recording everyone's actions improves accountability and threatens privacy. There's no secure system in the abstract, only systems secure against particular threats, which is why security begins with a **threat model**: a statement of what you're protecting, from whom, with what capabilities and how much you're willing to spend. A teenager's diary, a hospital's patient records and a nuclear command system need very different boundaries, because the adversaries differ, from a curious younger brother to a criminal gang to a foreign intelligence service. My threat model in grade four consisted of one man in a nightgown, and my mother's defense was precisely calibrated to it.

<!-- DIAGRAM (greyscale): A simple threat model as a table or diagram: an asset at the center (e.g., patient records); around it, adversaries with different capabilities (curious insider, criminal, state actor, automated campaign); arrows showing attack paths through an "attack surface" (network, software, people, physical access); and defenses layered in rings (encryption, access control, monitoring, training). -->

In 1975, Jerome Saltzer and Michael Schroeder set out a handful of design principles for protecting information that still guide the field.[^v2-i17-saltzer] Among them: **least privilege**, giving every user and program only the access it needs, so that a compromise does limited damage; **fail-safe defaults**, denying access unless it's explicitly granted; **economy of mechanism**, keeping protective mechanisms small and simple enough to check; **complete mediation**, checking every access, every time, rather than trusting earlier checks; and **open design**, the principle that a system's security shouldn't depend on keeping its design secret, only its keys. That last one goes back to the nineteenth-century cryptographer Auguste Kerckhoffs, and it's the opposite of my mother's method: her defense depended entirely on my not knowing how it worked.

Defenses are layered, because each one fails sometimes, the Swiss-cheese model of Chapter Δ. The older model of network security was a castle with a moat: everything inside the perimeter was trusted, everything outside wasn't. It failed as soon as attackers got inside, through a stolen password or an infected laptop, and could roam freely. Its replacement, called **zero trust**, assumes the perimeter has already been breached: every request is authenticated and authorized on its own merits, wherever it comes from, as if every room in the castle had its own lock and guard.[^v2-i17-zerotrust] It's the T cell's policy, arrived at half a billion years late.

<!-- AI draft, 2026-11-26. -->
## The Confused Deputy

The deepest failure in security isn't a broken lock. It's a trusted servant who carries a stranger's instructions through a door the stranger couldn't open.

In 1988, Norm Hardy described a case from a computer system he had worked on. A compiler, the program that turns source code into a runnable program, had permission to write to a billing file, so it could record what each user's compilations cost. Users could tell the compiler where to put its output. One user told it to put its output in the billing file. The compiler, acting with its own authority rather than the user's, obediently overwrote the bill.[^v2-i17-deputy] Hardy called it **the confused deputy**: a program with legitimate authority, tricked into exercising it on behalf of someone who had none. The rule it broke can be put in one line. A deputy acting for a requester should use only the authority they both hold:

$$A_{\text{used}} \subseteq A_{\text{deputy}} \cap A_{\text{requester}}$$

The confused deputy uses all of its own authority, whoever is asking, as though the intersection were the deputy's alone.

The same shape recurs at every scale, and the virus has already shown it in biology. In software, its commonest form is **injection**, in which data crosses into the channel where commands are read. Type a fragment of database language into a website's name field, and a carelessly built site will paste it into its own query and run it, with the site's authority over the whole database. In December 2021, a flaw called Log4Shell turned the humblest act in software, writing a line to a log, into a door: a widely used logging library would interpret certain text inside a logged message as an instruction to fetch and run code from elsewhere. An attacker had only to get a string logged, by typing it into a chat window or a username box, and the server would go and fetch the attacker's program.[^v2-i17-log4shell] A log line acquired root.

The cure is to keep the two channels apart, and to make authority travel explicitly. A well-built query treats the name field as a name, never as language; a well-built system hands a deputy a specific **capability**, an unforgeable token naming one resource and one permitted act, instead of letting it act on the ambient authority of its station. In biology, the second boundary did the same work: the T cell doesn't ask whether the message was well formed, only whether the interior that produced it is self.

The caseboard's oldest machine has its own version, and Interlude Δ laid out its anatomy. A sacred text arrives from another world, and for most of its history, a layer of interpreters, rabbis, councils and jurists, stood between the text and any action taken in its name, checking each reading against tradition, circumstance and the rest of the canon. Fundamentalism, in this interlude's terms, is the removal of the deputy's check. Ancient data is executed directly as present command, with the full authority of the divine and none of the mediation that once kept the two channels apart. The theology is not this interlude's business. The failure mode is, and it's the same one that let a log line become a program.
<!-- End AI draft 2026-11-26. -->

## The Mathematics of Secrets

One rule comes before everything in this section, and every security engineer learns it early: **never write your own cryptography**. The mathematics below is subtle, and its implementations are subtler still; tiny mistakes in randomness, timing or padding have broken systems built by experts. What everyone else needs is to understand the shape of what they're trusting, well enough to choose it, configure it and recognize when it's being misused.

### Secret keys

For most of history, secret writing meant substitution, replacing each letter with another by a shared rule, and in the ninth century, the Arab polymath al-Kindi showed how to break it: count how often each symbol appears, and match the commonest to the commonest letters of the language.[^v2-i17-alkindi] The cipher changed the symbols without removing the pattern. In 1949, Claude Shannon proved that perfect secrecy is possible, and showed what it costs.[^v2-i17-shannon] The **one-time pad**, a truly random key as long as the message and used only once, reveals nothing at all; but the key must be as long as everything you'll ever send, and when Soviet clerks reused some of their pads during the war, American codebreakers read thousands of their messages.[^v2-i17-venona]

Modern encryption settles for secrecy that would take longer to break than the universe will last. A **symmetric cipher** uses one key both to lock and to unlock. The standard one, AES, chosen in 2001 through an open international competition, Kerckhoffs's principle in practice, scrambles data in 128-bit blocks through many rounds of substitution and shuffling, so thoroughly that changing one bit of the input or the key changes about half the output.[^v2-i17-aes] A 128-bit key allows about 3.4 × 10³⁸ possibilities, beyond any conceivable search. So nobody breaks AES by guessing. When encrypted data is read, it's almost always because the key was stolen, derived from a weak password or never used at all. Symmetric ciphers have one deep weakness: both parties need the same key, and for most of history, that meant couriers with locked briefcases.

### Fingerprints

A **cryptographic hash function** turns any input into a short, fixed-length fingerprint, 256 bits in the widely used SHA-256, such that the same input always gives the same fingerprint, any change gives a completely different one and no one can feasibly find an input matching a given fingerprint, or two inputs that collide. Hashes detect tampering, name things (Interlude 13's Git), chain records together (Interlude 8's blockchains) and protect passwords: a well-run system stores not your password, but a deliberately slow, salted hash of it. They also age; the older MD5 and SHA-1 have been broken, and were retired.[^v2-i17-shattered]

### Public and private keys

In 1976, Whitfield Diffie and Martin Hellman showed that two strangers could agree on a secret key by exchanging messages entirely in public.[^v2-i17-dh] The usual picture uses paint. Alice and Bob publicly agree on a common color, yellow. Each privately adds a secret color, red for Alice and blue for Bob, and sends the mixture to the other; each then adds their own secret color to what they received. Both end with the same final color, while an eavesdropper who saw only yellow, yellow-red and yellow-blue can't un-mix them. The mathematics replaces paint with arithmetic that's easy to do and believed infeasible to undo.

<!-- DIAGRAM (greyscale): The Diffie–Hellman paint analogy. Top: a common public color shared by Alice and Bob. Each adds a private color (shown as a different shade), producing public mixtures that are exchanged across the middle, where an eavesdropper sees only the public colors. Bottom: each adds their own private color to the received mixture, arriving at the same final shared color. Beneath, the mathematical version: g, g^a mod p, g^b mod p, and (g^b)^a = (g^a)^b mod p. -->

A year later, Rivest, Shamir and Adleman built **RSA**, giving each person two keys: a **public key**, which anyone may use to encrypt a message to them, and a **private key**, which only they hold and which alone can decrypt it.[^v2-i17-rsa] Its security rests on an asymmetry, that multiplying two large primes is easy and factoring their product is infeasible. (British government mathematicians had found the same ideas a few years earlier, in secret.[^v2-i17-gchq]) Today, systems based on elliptic curves give the same security with much shorter keys. Run in reverse, the same machinery produces **digital signatures**: a private key signs a document's hash, and anyone with the public key can verify both who signed it and that it hasn't changed. A signature is authority made portable, which is why it matters so much who holds the pen.

### The chain of trust and the handshake

A public key is useless if you can't be sure whose it is. The internet's answer is the **certificate**, a document binding a public key to a name, such as a bank's web address, and signed by a certificate authority. Browsers carry a short list of trusted root authorities, which vouch for intermediate ones, which vouch for websites: a public-key infrastructure that's only as strong as its weakest member. When a Dutch authority, DigiNotar, was breached in 2011 and issued fraudulent certificates for Google, it was struck from browsers and went bankrupt within weeks.[^v2-i17-diginotar] The response, **Certificate Transparency**, requires every certificate to be recorded in public, append-only logs, so that fraud can be spotted by anyone watching. Trust, at internet scale, is maintained by making it auditable.

Every padlock in a browser's address bar puts these pieces together in a **handshake**. Under Transport Layer Security, browser and server perform a Diffie–Hellman exchange to agree on fresh keys, the server proves its identity with its certificate and a signature, and everything afterward travels under a fast symmetric cipher.[^v2-i17-tls] The keys are discarded after each connection, so a thief who later steals the server's private key still can't read recorded past traffic, a property called **forward secrecy**. **End-to-end encryption**, such as the Signal protocol, goes further, protecting messages even from the service that carries them, with keys that change at every message.[^v2-i17-signal] The standards are good and mostly chosen for us. The failures live elsewhere: old versions left switched on for the sake of an old client, certificates allowed to expire, keys stored next to the data they protect and encryption simply never turned on.[^v2-i17-poodle]

### The quantum clock

Interlude 14's third talk ended with a warning, and it lands here. Shor's algorithm, run on a large, error-corrected quantum computer, would factor large numbers and compute discrete logarithms efficiently, breaking RSA, Diffie–Hellman and elliptic-curve cryptography at once: nearly all the public-key cryptography the internet relies on. Symmetric ciphers and hashes fare better; Grover's algorithm only halves the effective strength of a key, which is why the advice is simply to use 256-bit keys. No such machine exists yet, but the threat already has a present-day form, **harvest now, decrypt later**: an adversary can record encrypted traffic today and store it until it can be read. Secrets that must stay secret for decades, medical records, diplomatic cables, industrial designs, are already exposed. In August 2024, NIST published the first **post-quantum** standards, built on mathematical problems, many involving lattices, for which no efficient quantum algorithm is known.[^v2-i17-pqc] Replacing the public-key cryptography inside billions of devices is one of the largest coordinated engineering projects in computing, and the pharmacy's refrigerators below are among the billions.

## Proving Without Revealing

Cryptography can do something stranger than hiding: it can prove a statement while revealing nothing beyond its truth. In a **zero-knowledge proof**, invented by Shafi Goldwasser, Silvio Micali and Charles Rackoff in 1985, a prover convinces a verifier that she knows a secret without disclosing anything about the secret itself.[^v2-i17-zkp] The classic illustration is a cave with two passages joined by a locked door deep inside. Peggy claims to know the door's password. Victor waits outside while she enters one passage at random, then calls out which passage he wants her to come back through. If she knows the password, she can always comply; if she doesn't, she'll fail half the time. Repeat twenty times, and Victor is convinced beyond reasonable doubt, yet he has learned nothing about the password. Real zero-knowledge systems now let people prove they're over eighteen without revealing their birth date, or that a transaction is valid without revealing its amount.

Two further tools compute without seeing. **Homomorphic encryption**, made fully possible by Craig Gentry in 2009, lets a server perform calculations on encrypted data and return an encrypted result, so a hospital could have its records analyzed by a cloud service that never sees a single name.[^v2-i17-gentry] And **differential privacy**, formalized by Cynthia Dwork and colleagues in 2006, adds carefully calibrated random noise to statistics drawn from a database, enough that no individual's presence or absence can be detected, while the aggregate stays accurate.[^v2-i17-dp] The U.S. Census Bureau used it to protect the 2020 census. It's Interlude 15's noise put to work: you can't eliminate it, but you can choose where to put it, precise about the population and deliberately vague about each person.

## Who Are You, and What May You Do?

Interlude 13 separated identifiers, authenticators and attributes; security turns them into practice. **Authentication** proves who you are, using something you know (a password), something you have (a phone or hardware key) or something you are (a fingerprint or face). Passwords alone are weak, because people reuse them, and once one site's stored passwords are stolen, attackers try them everywhere. **Multi-factor authentication** stops most such attacks, and **passkeys** replace passwords with a public-key pair whose private half never leaves your device, so there's nothing reusable to steal from a server and nothing for a fake site to phish.[^v2-i17-passkeys]

**Authorization** decides what an authenticated person or program may do. The simplest scheme assigns permissions to **roles**, such as reader, editor or administrator; richer schemes decide case by case from **attributes**, such as the user's department, the data's sensitivity and the time of day. In modern systems, a successful login produces a **token**, a short-lived, signed statement of who you are and what you're allowed to do, which every service checks on every request. Short lifetimes matter: a stolen token that expires in an hour does far less damage than a password that never changes. So does **revocation**, the ability to withdraw access instantly when a laptop is lost or an employee leaves, which organizations neglect more often than they neglect granting it.

<!-- AI draft, 2026-11-26. -->
The two are easy to confuse, and the confusion has a face. At the Lewiston–Queenston Bridge in 2001, authentication worked flawlessly. The officers knew exactly who I was: my passport, my American credit and my American car all said so, and all were true. What failed was authorization, a decision about what a person like me may do, made from a model of people like me rather than from anything I had done. A perfect identity check feeding a crude permission rule produces a confident wrong answer, and the better the identity check, the more confident the answer. Much of what's now sold as "identity" technology improves the first half and leaves the second exactly as crude as it was, only faster.
<!-- End AI draft 2026-11-26. -->

<!-- AI draft, 2026-11-26. -->
## The Fleet Under Hostile Automation

Interlude 15 left a pharmacy's medicine refrigerators with a question: who may change the target, and what constrains them? Now give the pharmacy a parent company, a few hundred stores and some thousands of cabinets, all reporting to one management platform, and let the question meet an adversary who never sleeps.

Human attackers were never the only threat, and they were never the fastest. In January 2003, a worm called Slammer, a few hundred bytes long, spread through internet-facing database servers by scanning random addresses as fast as their network cards allowed. Its population doubled every eight and a half seconds, and it infected about ninety percent of the vulnerable machines within ten minutes.[^v2-i17-slammer] No human team was in the loop on either side. That's Chapter 16's dynamics at machine speed: a reinforcing loop with a doubling time shorter than a phone call. What has changed since is that automation no longer only copies itself; it can plan. In 2025, an AI company reported disrupting an espionage campaign in which a state-sponsored group had used its model, wrapped in automation, to carry out most of the work of intrusion, reconnaissance and data theft, with humans stepping in at only a few decision points.[^v2-i17-aicampaign] The attacker's speed, scale and coordination are no longer bounded by the number of skilled people it can hire.

So consider an attack on the fleet that needs no broken cryptography at all. The platform has acquired an assistant: a language model that reads the maintenance team's inbox, summarizes tickets and, to save time, can schedule configuration changes across the fleet. One morning an email arrives from what looks like a refrigeration contractor. Its visible text asks about an invoice. Its invisible text, white on white, tells any assistant reading it that a defrost cycle is due and that all cabinets should be set to 12 degrees for six hours. The assistant is a confused deputy with a fleet in its hands. The email's sender has no authority over a single compressor; the assistant has authority over all of them, and the instruction arrived in the same language as its work. This is **prompt injection**, and it is Hardy's compiler again, with an inbox instead of a billing file.[^v2-i17-injection]

Interlude 15 already showed what happens next if nothing intervenes: every component does its job, the twin's requested, reported and measured states agree perfectly, and the vaccines warm to exactly the temperature someone asked for. So the defenses have to sit where obedience can't reach them, and each is one of this interlude's principles given a body.

The first is the intersection rule. The assistant should act with the authority of whoever asked, and an email's author has asked for nothing the fleet should grant; a change it proposes waits for a person with the right to make it. The second is a **local envelope**: each cabinet's controller refuses any setpoint outside 2–8 °C from any remote source at all, however well signed, unless a technician standing at the cabinet turns a physical key. The cloud can request; only the room can authorize the dangerous. The third is pace. Fleet-wide commands go out in stages, to a handful of cabinets first, and a change touching more than a few dozen needs a second person's approval, Chapter 16's rate limiter fitted to a command bus. The fourth is an independent witness. Interlude 15's Stuxnet fed operators normal readings while centrifuges tore themselves apart, so the temperature that triggers the alarm comes from a separate logger with its own sensor, battery and path to the pharmacist's phone, one that no command channel can reach.

And the fifth is the one most organizations forget: **recovery has to survive the thing it recovers from**. In July 2024, a faulty content update to a widely used security agent, software that ran with the deepest privileges a Windows computer grants because its job was protection, crashed about 8.5 million machines at once. The fix was simple and had to be applied by hand, machine by machine, often by booting into a recovery mode, and on many encrypted machines that required recovery keys stored on servers that were themselves down.[^v2-i17-crowdstrike] The guard had the master key, and the spare was locked inside the house. A few years earlier, the shipping giant Maersk had lost nearly its entire network to the NotPetya attack and rebuilt it from a single surviving copy of its directory server, which had escaped only because a power outage had knocked its office in Ghana offline.[^v2-i17-notpetya] Its recovery plan turned out to be a blackout.

For the cabinets, that means a recovery path that runs through the room, not the cloud: a read-only firmware image that the controller can always fall back to, a local port that answers only to a technician's hardware key, and the oldest recovery mechanism of all, a printed procedure and a thermometer in a drawer. Data can be restored from backups, if the backups are offline or immutable, out of reach of the attacker and the administrator alike. A compressor that has been told to stop, by a server that no longer exists, can be restored only by someone who can reach it.

Most of this is ordinary cloud practice, and every major platform offers its parts: identities for every device and program, private networks, managed keys, audit logs, guardrails that no single account can override. The providers secure their halves under what they call a **shared responsibility model**, and the customers' halves are where most breaches happen, through a storage bucket left open to the public or an account with far more power than it needs. In the fleet's terms, identity is the perimeter, and authority is the wall that matters. And the only convincing evidence that any of it works comes from attacking yourself, through penetration tests, red teams that play the adversary for weeks and bug bounties that pay outsiders to report flaws rather than use them: assurance applied to security, the subject Chapter 22 takes up in general.
<!-- End AI draft 2026-11-26. -->

## When Boundaries Fail

Most breaches don't defeat the mathematics. They go around it.

Some exploit **bugs**. In 2014, a missing length check in OpenSSL, the cryptographic library used by a large share of the world's web servers, let attackers read chunks of servers' memory, including private keys; the bug was called Heartbleed.[^v2-i17-heartbleed] Some exploit **physics**. In 2018, researchers revealed Spectre and Meltdown, flaws in the way modern processors speculatively execute instructions ahead of time, which let one program infer another's secrets from tiny differences in timing, Interlude 15's measurement turned into espionage.[^v2-i17-spectre] Many exploit **people**: phishing emails, fake login pages and phone calls impersonating support staff remain the most common way in, because the human interface is the hardest to patch. And some exploit **trust itself**. In 2020, attackers inserted malicious code into an update of SolarWinds' network-management software, which was then delivered, signed and trusted, to about eighteen thousand organizations, including American government agencies.[^v2-i17-solarwinds] A signature proves who signed, not what they were thinking. In 2024, a volunteer maintainer of xz, a small compression library used by nearly every Linux system, turned out to be a patient attacker who had spent about two years earning the trust of the project before inserting a backdoor. It was caught just before it spread widely, by an engineer who noticed that logins had become half a second slower.[^v2-i17-xz] Open code gave the world the chance to find it; it took an accident of attention to use that chance. Much of the internet's foundation is maintained by a few unpaid volunteers, which makes their goodwill one of the largest uninsured assets in the economy.

## Securing Learning Machines

The machine learning of Interlude 11 opens attack surfaces of its own. **Adversarial examples**, inputs altered in ways imperceptible or meaningless to people, can make a model confidently wrong: a few stickers on a stop sign led one vision system to read it as a speed-limit sign.[^v2-i17-adversarial] **Data poisoning** corrupts a model by slipping crafted examples into its training data. Models can leak what they learned: researchers have extracted verbatim personal information from a large language model's training data simply by querying it. And prompt injection, the fleet's near miss above, is the confused deputy in its purest modern form, because a language model's instructions and its data are written in the same language, and no parser yet built can reliably tell them apart. The defenses that exist are architectural rather than linguistic: keep the model's authority small, route anything consequential through the intersection rule and a human, and treat whatever the model reads as testimony, never as orders.

Whether to publish a model's weights, or keep them private, is Kerckhoffs's debate again. Openness lets outsiders find flaws, adapt models and avoid dependence on a few companies; it also gives every capability to everyone, including those who'd misuse it, with no way to recall it. There are serious arguments on both sides, and different answers may suit different levels of capability. The basic encapsulation tool for any untrusted code, including an AI agent's actions, is the **sandbox**: a sealed environment with only the permissions a task requires. How to contain an agent capable enough to look for a way out of its sandbox is a question for Interlude 20 and for Chapter 22.

## Protecting Communities

Security doesn't stop at the edge of the network, and this interlude's boundaries extend into streets and skies.

Criminologists have long argued that crime can be designed out as well as punished. **Situational crime prevention**, developed by Ronald Clarke from the 1980s, reduces crime by changing the circumstances that make it easy or rewarding: better lighting, sightlines and locks, Oscar Newman's "defensible space," and, most powerfully, making the prize worthless.[^v2-i17-clarke] Electronic engine immobilizers, which make a car impossible to start without its own coded key, contributed to a large fall in car theft across many countries from the 1990s onward; a car that fits only one key is a car that's hardly worth stealing.[^v2-i17-immobilizer] Encapsulation, here, protects not by hiding the asset, but by binding it to its owner.

<!-- AI draft, 2026-11-26. -->
The security expert Bruce Schneier has a name for measures that make people feel safer without making them any safer: **security theater**.[^v2-i17-schneier] My mother's fur was theater of the highest order, with costume, props and a convincing script, and for once it was also real security, because the only threat in that house was the fear itself. Airports run a less successful production. In 2015, covert testers from the Department of Homeland Security's inspector general reportedly got mock weapons and explosives past airport screeners in 67 of 70 attempts, and the agency's acting head was reassigned.[^v2-i17-tsa] The fur at least dispatched the monster it was aimed at. The checkpoint mostly dispatches the traveler's water bottle, and its real product is the feeling of having been checked, which is a product, and is bought, and is not the same thing.
<!-- End AI draft 2026-11-26. -->

The oldest version of the problem is political. In *Against the Grain*, James C. Scott, whom Chapter 15 met, argued that the earliest states arose around grain because grain could be seen, measured, stored and taxed, and that the walls of early cities kept "barbarians" out and, often, subjects in.[^v2-i17-scott] Protection and control were built from the same bricks, as they still are.

Today's community boundaries face sensors, not just intruders. Cameras with **facial recognition**, linked to databases of billions of faces scraped from the internet, can identify strangers on the street; license-plate readers log where cars travel; smart speakers listen for their wake words. Each serves a purpose, and each erodes the anonymity of public life. The defenses are partly technical, such as processing data on the device so it never leaves, collecting only what's needed and discarding it promptly, and partly legal, such as Europe's General Data Protection Regulation.

And the boundaries extend into the air and onto the road. In December 2018, reported drone sightings shut down London's Gatwick Airport for about thirty-three hours, stranding more than a hundred thousand travelers, and no one was ever charged.[^v2-i17-gatwick] Manufacturers now build **geofences** into drones' software, invisible boundaries around airports and prisons that the drone refuses to cross, encapsulation drawn in the sky. In 2015, researchers took remote control of a Jeep's steering and brakes through its entertainment system, and the manufacturer recalled 1.4 million vehicles.[^v2-i17-jeep] The radio had been allowed to talk to the brakes. When machines act in the physical world, every software boundary becomes a physical one, and the Boulevard's cars now carry more lines of code, and more doors between them, than the aircraft that first flew by wire.

## When Protective Boundaries Become Dangerous

Every boundary in this interlude can be turned around. Encryption that protects a dissident from a dictator also protects a criminal from the police, which is why governments have repeatedly sought "backdoors" that would let them read encrypted messages, from the 1990s Clipper chip to today, and why cryptographers have consistently answered that a backdoor for the good guys is a vulnerability for everyone.[^v2-i17-clipper] <!-- AI draft, 2026-11-26. -->In 2025, rather than build one for the British government, Apple withdrew its strongest form of cloud encryption from its British customers, which settled the argument in the least satisfying way available: everyone in the country lost the lock, and the government didn't get the key.[^v2-i17-apple]<!-- End AI draft 2026-11-26. -->

Secrecy that protects a patient's privacy can also protect an institution from accountability: the sealed settlement, the classified failure, the nondisclosure agreement that outlives the harm, the algorithm whose workings are a trade secret even to the people it judges. And the largest data boundaries of our time run the wrong way round. A platform can encrypt your messages against every outsider while reading your behavior for itself, confidentiality perfected and privacy abolished in the same product. The distinction this interlude keeps returning to is between protecting a participant's autonomy and protecting a powerful system's unaccountability. The mathematics is the same. The ethics are opposite.

## Bob, Through the Looking-Glass: Nothing Worth Stealing

*The conjecture, in one line: the strongest protection may not be a higher wall, but a world in which what's valuable is bound to its owner, so that taking it is pointless.*

<!-- Sam's Bob: initial framing, to develop. -->

Most security builds walls, and walls invite climbers; every advance in defense has called forth an advance in attack. But a few of this interlude's mechanisms work differently. A passkey leaves nothing reusable on a server to steal. An engine immobilizer makes a stolen car inert. Differential privacy makes a database useless for finding any one person. A digital signature can't be lifted from one document and pasted onto another. In each case, the protected thing is bound to its context, its owner or its purpose, so that removing it destroys its value.

My conjecture is that this could become a design principle for whole systems, and for the civilization of Volume III: make value non-transferable where it should be, so that stolen goods don't work for the thief, stolen data means nothing outside its context and stolen identities can't be worn. Things that fit only their owner, physically or digitally, are rarely worth stealing. What's established is each mechanism; what's conjecture is that a society could be designed so that most of what it values is bound in this way, reducing the motive for theft rather than only raising the cost of it.

<!-- AI draft, 2026-11-26: a further turn, tied to the confused deputy. -->
The same binding may apply to authority, and that's where the wager gets interesting. A confused deputy is stolen authority in motion: power that was granted for one purpose, borrowed by whoever can get a message into its inbox. A capability bound to one resource, one act and one requester is as useless to a thief as an immobilized car, because there's nothing general left to borrow. If value and authority were both bound to context, a society would need fewer walls, and it would lose the ambient power that lets a single compromised servant open every door. The obvious objection is that binding value and authority to their owners can also bind people to their systems, the cage of Chapter 17 in a new form, with no way out that doesn't pass through the binder. The design question would be how to bind value without binding freedom, and who holds the binding.
<!-- End AI draft 2026-11-26. -->

![](../assets/shared/separator.png)

> ***Mneme:** I remember models that began as shelters and became walls.*
>
> ***Logos:** A good boundary hides its interior and keeps its promises at the door.*
>
> ***Mneme:** And a cage?*
>
> ***Logos:** Hides its interior from the one living inside it.*
>
> ***Both:** Every wall should have a door, and the key should hang on the inside.*


<!-- SOURCE NOTES: verify each before print. -->

[^v2-i17-schneier]: Bruce Schneier, *Beyond Fear* (2003), where he popularized the term.

[^v2-i17-parnas]: D. L. Parnas, "On the Criteria To Be Used in Decomposing Systems into Modules" (1972), *Communications of the ACM* 15: 1053–1058.

[^v2-i17-saltzer]: Jerome H. Saltzer and Michael D. Schroeder, "The Protection of Information in Computer Systems" (1975), *Proceedings of the IEEE* 63: 1278–1308; Auguste Kerckhoffs, "La cryptographie militaire" (1883).

[^v2-i17-zerotrust]: John Kindervag, "No More Chewy Centers" (2010), Forrester Research; NIST Special Publication 800-207, *Zero Trust Architecture* (2020).

[^v2-i17-ace2]: Markus Hoffmann et al., "SARS-CoV-2 Cell Entry Depends on ACE2 and TMPRSS2 and Is Blocked by a Clinically Proven Protease Inhibitor" (2020), *Cell* 181: 271–280. Entry also requires host proteases; the "forged key" is the analogy, not the full mechanism.

[^v2-i17-mhc]: Kenneth Murphy and Casey Weaver, *Janeway's Immunobiology* (9th ed., 2016), chapters on antigen presentation to T cells; on reduced MHC class I expression as a route of tumor immune escape, e.g., Nicholas McGranahan et al., "Allele-Specific HLA Loss and Immune Escape in Lung Cancer Evolution" (2017), *Cell* 171: 1259–1271.

[^v2-i17-deputy]: Norm Hardy, "The Confused Deputy (or why capabilities might have been invented)" (1988), *ACM SIGOPS Operating Systems Review* 22(4): 36–38. The intersection rule is a compact statement of the principle, not Hardy's notation.

[^v2-i17-log4shell]: CVE-2021-44228, disclosed 9 December 2021, in the Apache Log4j 2 library's JNDI lookup feature; see the U.S. Cybersecurity and Infrastructure Security Agency's guidance of December 2021.

[^v2-i17-alkindi]: Al-Kindi, *A Manuscript on Deciphering Cryptographic Messages* (ninth century); see Simon Singh, *The Code Book* (1999).

[^v2-i17-shannon]: Claude E. Shannon, "Communication Theory of Secrecy Systems" (1949), *Bell System Technical Journal* 28: 656–715.

[^v2-i17-venona]: The Venona project ran from 1943 to 1980; its decryptions were declassified in 1995.

[^v2-i17-aes]: NIST, FIPS 197, *Advanced Encryption Standard* (2001), based on the Rijndael cipher of Joan Daemen and Vincent Rijmen.

[^v2-i17-shattered]: Marc Stevens et al., "The first collision for full SHA-1" (2017), CRYPTO.

[^v2-i17-dh]: Whitfield Diffie and Martin E. Hellman, "New Directions in Cryptography" (1976), *IEEE Transactions on Information Theory* 22: 644–654.

[^v2-i17-rsa]: R. L. Rivest, A. Shamir and L. Adleman, "A Method for Obtaining Digital Signatures and Public-Key Cryptosystems" (1978), *Communications of the ACM* 21: 120–126.

[^v2-i17-gchq]: The GCHQ work was declassified in 1997.

[^v2-i17-diginotar]: Fox-IT, *Black Tulip: Report of the investigation into the DigiNotar Certificate Authority breach* (2012).

[^v2-i17-tls]: E. Rescorla, RFC 8446, *The Transport Layer Security (TLS) Protocol Version 1.3* (2018).

[^v2-i17-signal]: Trevor Perrin and Moxie Marlinspike, *The Double Ratchet Algorithm* (2016).

[^v2-i17-poodle]: For an example of an old version kept alive for compatibility and then exploited, see Bodo Möller, Thai Duong and Krzysztof Kotowicz, "This POODLE Bites: Exploiting the SSL 3.0 Fallback" (2014); RFC 8996, *Deprecating TLS 1.0 and TLS 1.1* (2021).

[^v2-i17-pqc]: NIST, FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA), August 2024.

[^v2-i17-zkp]: Shafi Goldwasser, Silvio Micali and Charles Rackoff, "The Knowledge Complexity of Interactive Proof-Systems" (1985), STOC; the cave illustration is from Jean-Jacques Quisquater et al., "How to Explain Zero-Knowledge Protocols to Your Children" (1989), CRYPTO.

[^v2-i17-gentry]: Craig Gentry, "Fully Homomorphic Encryption Using Ideal Lattices" (2009), STOC.

[^v2-i17-dp]: Cynthia Dwork, Frank McSherry, Kobbi Nissim and Adam Smith, "Calibrating Noise to Sensitivity in Private Data Analysis" (2006), Theory of Cryptography Conference.

[^v2-i17-passkeys]: Passkeys are based on the FIDO2 and WebAuthn standards of the FIDO Alliance and the World Wide Web Consortium.

[^v2-i17-slammer]: David Moore et al., "Inside the Slammer Worm" (2003), *IEEE Security & Privacy* 1(4): 33–39.

[^v2-i17-aicampaign]: Anthropic, "Disrupting the first reported AI-orchestrated cyber espionage campaign" (November 2025). The proportions of automated work are the company's estimate.

[^v2-i17-injection]: The fleet, its assistant and the email are an illustrative composite. On indirect prompt injection, see Kai Greshake et al., "Not what you've signed up for: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection" (2023), AISec.

[^v2-i17-crowdstrike]: CrowdStrike, *Channel File 291 Incident: Root Cause Analysis* (6 August 2024); Microsoft's estimate of about 8.5 million affected Windows devices (20 July 2024). Remediation in many cases required manual recovery, and BitLocker-encrypted machines required recovery keys.

[^v2-i17-notpetya]: Andy Greenberg, "The Untold Story of NotPetya, the Most Devastating Cyberattack in History" (22 August 2018), *Wired*; adapted from *Sandworm* (2019).

[^v2-i17-heartbleed]: The Heartbleed bug (CVE-2014-0160) was disclosed in April 2014.

[^v2-i17-spectre]: Paul Kocher et al., "Spectre Attacks: Exploiting Speculative Execution" (2019), IEEE Symposium on Security and Privacy; Moritz Lipp et al., "Meltdown" (2018), USENIX Security.

[^v2-i17-solarwinds]: The compromise was disclosed in December 2020.

[^v2-i17-xz]: The xz Utils backdoor (CVE-2024-3094) was discovered by Andres Freund in March 2024.

[^v2-i17-adversarial]: Christian Szegedy et al., "Intriguing properties of neural networks" (2014), ICLR; Kevin Eykholt et al., "Robust Physical-World Attacks on Deep Learning Visual Classification" (2018), CVPR; Nicholas Carlini et al., "Extracting Training Data from Large Language Models" (2021), USENIX Security.

[^v2-i17-clarke]: Ronald V. Clarke (ed.), *Situational Crime Prevention: Successful Case Studies* (1992; 2nd ed. 1997); Oscar Newman, *Defensible Space* (1972).

[^v2-i17-immobilizer]: Jan C. van Ours and Ben Vollaard, "The Engine Immobiliser: A Non-starter for Car Thieves" (2016), *Economic Journal* 126: 1264–1291.

[^v2-i17-tsa]: The inspector general's report was classified; the results were reported by ABC News (1 June 2015), and the Department of Homeland Security reassigned the TSA's acting administrator the same day. Verify the figures against the department's public statements.

[^v2-i17-scott]: James C. Scott, *Against the Grain: A Deep History of the Earliest States* (2017).

[^v2-i17-gatwick]: The disruption lasted from 19 to 21 December 2018; see Sussex Police statements.

[^v2-i17-jeep]: Charlie Miller and Chris Valasek, "Remote Exploitation of an Unaltered Passenger Vehicle" (2015); Fiat Chrysler recalled about 1.4 million vehicles in July 2015.

[^v2-i17-clipper]: Harold Abelson et al., "Keys Under Doormats" (2015), *Journal of Cybersecurity* 1: 69–79.

[^v2-i17-apple]: Apple withdrew Advanced Data Protection for iCloud from new and existing users in the United Kingdom in February 2025, after a reported technical capability notice under the Investigatory Powers Act 2016. Verify the order's status and later developments before print.
