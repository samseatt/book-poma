![](../assets/shared/interlude-gear.png)

<!-- AI-assisted: revised from Sam's vignette and drafted to the new plan; awaiting Sam's pass. Diagram requests for Codex are marked DIAGRAM. -->

INTERLUDE 17

# Protective Boundaries

*Secrecy, Trust and the Craft of Keeping Things Safe*

*ENCAPSULATION*

Maybe my father was away that night. Or maybe my mother was simply doing what mothers have done since the invention of children: making one final sweep through the house to make sure nobody had wandered into fever, fire or philosophy.

Whatever the cause, she found me awake.

I was in grade four, old enough to absorb stories and young enough to be governed by them like a minor colony. She asked why I was still up, and I told her the truth as I then understood it: I was afraid of Wee Willie Winkie.

This wasn't, in my mind, an unreasonable concern. The man had a long and troubling history of roaming the town at improper hours, peering through windows and involving himself in the sleep schedules of minors. If that kind of behavior showed up in the news today, we wouldn't answer it with a nursery rhyme. We'd answer it with legislation. But in those days, he was still operating under literary immunity. The bedtime story had tripped over its own shoelaces: a character designed to encourage sleep had become the very reason I couldn't manage any.

My mother understood the bug immediately. She didn't deliver a lecture on metaphor, folklore or the limits of Scottish verse. She did what practical adults do when a system fails in production: she issued a patch.

"Get up," she said.

She led me out of my room, past my parents' bedroom and into their walk-in closet, a place that, to a child, already felt like restricted access. The adult world keeps many of its mysteries in closets: coats, secrets, travel bags and objects whose purpose seems to begin only after childhood has been escorted from the room. She pointed to a black, furry garment hanging there. What it actually was, I couldn't have said. A wrap, a stole, a bolero; for all I knew, women of a certain elegance occasionally skinned medium-sized nocturnal men for fashion. The point wasn't taxonomy. The point was fur.

"There," she said. "There's no more Wee Willie Winkie. Your father killed him. That's his fur."

Then she pointed to my father's double-barreled shotgun, standing in a dusty corner like a retired theological argument.

The case was airtight. There was authority, evidence and weaponry, and above all, there was my mother, who in those years ranked very high in my internal hierarchy of trusted sources. So I believed her, not tentatively, but with the full, clean confidence only a child can bring to an absurdity properly supported by props. And to her everlasting credit, it worked. I was no longer afraid of Wee Willie Winkie. My mother had solved one story with another.

Every elegant patch creates its own bugs. I realized I was in possession of intelligence of the highest order: my father had killed Wee Willie Winkie. Not figuratively. Dead. We had the hide; we had the firearm. Naturally, I began telling people. "You know what? My dad killed Wee Willie Winkie." I expected awe, perhaps envy, perhaps a certain civic gratitude. What I received was the blank, patient disbelief children reserve for one another's finest nonsense. My revelation entered the market and failed to clear.

The security expert Bruce Schneier has a name for measures that make people feel safer without making them any safer: **security theater**.[^v2-i17-schneier] My mother's fur was theater of the highest order, with costume, props and a convincing script. But it was also, for once, real security, because the only threat in that house was the fear itself, and the theater dispatched it completely. What it couldn't do was survive outside the house, where nobody shared the trust that made it work.

That's the terrain of this interlude. Chapter 17 explored the cages built by models and inherited stories. This interlude steps down to the craft of boundaries themselves, the ways systems hide, shield, encrypt, wrap and selectively reveal: sometimes to preserve dignity, safety and autonomy, sometimes to entrench control, and often both at once. And beneath it all lies the question my mother answered so quickly that night: who gets to know what lies inside the box, and who decides?

## The Wisdom of Walls

Every living thing begins with a boundary. A cell is, first of all, a membrane: a double layer of fatty molecules that keeps the cell's chemistry in and the world's out, studded with channels and pumps that let particular things cross, under particular conditions. Without the membrane, there's no inside, and without an inside, nothing can be kept, built or regulated. Interlude 16's immune system is a boundary of another kind, a living line between self and other, drawn molecule by molecule.

Software engineers learned the same lesson. In 1972, David Parnas, then at Carnegie Mellon University, argued that the best way to divide a large program into modules wasn't by the steps of its processing, but by the decisions most likely to change: each module should hide one such decision behind an interface, so that changing it wouldn't ripple through the rest of the program.[^v2-i17-parnas] He called it **information hiding**, and it became the foundation of the objects and classes of Interlude 13: an object exposes what it can do and hides how it does it. The engineering term for the practice is **encapsulation**, and its payoff is the one Chapter 17's nesting promised. A component whose interior is hidden can be trusted, replaced and improved without anyone else needing to understand it, as long as its interface keeps its promises. Encapsulation is what lets complex things be built from simpler ones without collapsing under their own detail.

The same principle protects as well as organizes. A house keeps its interior private behind walls and a lock; a bank keeps its money in a vault; a ship divides its hull into watertight compartments, Chapter 16's firebreaks in steel; an organization keeps its sensitive information on a need-to-know basis. In each, a boundary does two things at once. It keeps the inside safe from the outside, and it lets the inside cooperate with the outside on controlled terms, through doors, windows, counters and interfaces. Encapsulation isn't isolation. It's governed exchange.

## Thinking Like a Defender

Security, the deliberate design of protective boundaries, begins with naming what's being protected. Practitioners usually start with three properties, sometimes called the CIA triad. **Confidentiality** means that information is seen only by those entitled to see it. **Integrity** means it isn't altered without authorization, or that any alteration can be detected. **Availability** means that it, and the systems that hold it, are there when needed. To these, most add **authenticity**, being sure that a message or a person is who it claims to be; **accountability**, being able to trace actions to those who took them; and **privacy**, the right of people to control information about themselves, which isn't the same as confidentiality, since a system can keep your data perfectly confidential from outsiders while using it freely itself.

These properties pull against one another. Locking a system down tightly improves confidentiality and hurts availability; recording everyone's actions improves accountability and threatens privacy. There's no secure system in the abstract, only systems secure against particular threats, which is why security begins with a **threat model**: a statement of what you're protecting, from whom, with what capabilities and how much you're willing to spend. A teenager's diary, a hospital's patient records and a nuclear command system need very different boundaries, because the adversaries differ, from a curious younger brother to a criminal gang to a foreign intelligence service. My threat model at nine years old consisted of one man in a nightgown, and my mother's defense was precisely calibrated to it.

<!-- DIAGRAM (greyscale): A simple threat model as a table or diagram: an asset at the center (e.g., patient records); around it, adversaries with different capabilities (curious insider, criminal, state actor); arrows showing attack paths through an "attack surface" (network, software, people, physical access); and defenses layered in rings (encryption, access control, monitoring, training). -->

In 1975, Jerome Saltzer and Michael Schroeder, at MIT, set out a handful of design principles for protecting information that still guide the field.[^v2-i17-saltzer] Among them: **least privilege**, giving every user and program only the access it needs, so that a compromise does limited damage; **fail-safe defaults**, denying access unless it's explicitly granted; **economy of mechanism**, keeping protective mechanisms small and simple enough to check; **complete mediation**, checking every access, every time, rather than trusting earlier checks; and **open design**, the principle that a system's security shouldn't depend on keeping its design secret, only its keys. That last one goes back to the nineteenth-century cryptographer Auguste Kerckhoffs, and it's the opposite of my mother's method: her defense depended entirely on my not knowing how it worked.

Defenses are layered, because each one fails sometimes, the Swiss-cheese model of Chapter Δ: a firewall at the edge, authentication at the door, encryption on the data, monitoring that watches for unusual behavior, and people trained to recognize deception. The older model of network security was a castle with a moat: everything inside the perimeter was trusted, everything outside wasn't. It failed as soon as attackers got inside, through a stolen password or an infected laptop, and could roam freely. Its replacement, called **zero trust**, assumes the perimeter has already been breached: every request is authenticated and authorized on its own merits, wherever it comes from, as if every room in the castle had its own lock and guard.[^v2-i17-zerotrust] Saltzer and Schroeder's complete mediation, half a century later, became an architecture.


## The Mathematics of Secrets

One rule comes before everything in this section, and every security engineer learns it early: **never write your own cryptography**. The mathematics below is subtle, and its implementations are subtler still; tiny mistakes in randomness, timing or padding have broken systems built by experts. Builders use vetted libraries and standard protocols, maintained and attacked by thousands of specialists for years. What everyone else needs is to understand the shape of what they're trusting, well enough to choose it, configure it and recognize when it's being misused.

### Secret keys

For most of history, secret writing meant substitution, replacing each letter with another by a shared rule, and in the ninth century, the Arab polymath al-Kindi showed how to break it: count how often each symbol appears, and match the commonest to the commonest letters of the language.[^v2-i17-alkindi] The cipher changed the symbols without removing the pattern. In 1949, Claude Shannon proved that perfect secrecy is possible, and showed what it costs.[^v2-i17-shannon] The **one-time pad**, a truly random key as long as the message and used only once, reveals nothing at all; but the key must be as long as everything you'll ever send, and when Soviet clerks reused some of their pads during the war, American codebreakers read thousands of their messages.[^v2-i17-venona]

Modern encryption settles for secrecy that would take longer to break than the universe will last. A **symmetric cipher** uses one key both to lock and to unlock. The standard one, AES, chosen in 2001 through an open international competition, Kerckhoffs's principle in practice, scrambles data in 128-bit blocks through many rounds of substitution and shuffling, so thoroughly that changing one bit of the input or the key changes about half the output.[^v2-i17-aes] A 128-bit key allows about 3.4 × 10³⁸ possibilities, beyond any conceivable search. So nobody breaks AES by guessing. When encrypted data is read, it's almost always because the key was stolen, derived from a weak password or never used at all. Symmetric ciphers are fast, and they have one deep weakness: both parties need the same key, and for most of history, that meant couriers with locked briefcases.

### Fingerprints

A **cryptographic hash function** turns any input into a short, fixed-length fingerprint, 256 bits in the widely used SHA-256, such that the same input always gives the same fingerprint, any change gives a completely different one and no one can feasibly find an input matching a given fingerprint, or two inputs that collide. Hashes detect tampering, name things (Interlude 13's Git), chain records together (Interlude 8's blockchains) and protect passwords: a well-run system stores not your password, but a deliberately slow, salted hash of it. They also age; the older MD5 and SHA-1 have been broken, and were retired.[^v2-i17-shattered]

### Public and private keys

In 1976, Whitfield Diffie and Martin Hellman showed that two strangers could agree on a secret key by exchanging messages entirely in public.[^v2-i17-dh] The usual picture uses paint. Alice and Bob publicly agree on a common color, yellow. Each privately adds a secret color, red for Alice and blue for Bob, and sends the mixture to the other; each then adds their own secret color to what they received. Both end with the same final color, while an eavesdropper who saw only yellow, yellow-red and yellow-blue can't un-mix them. The mathematics replaces paint with arithmetic that's easy to do and believed infeasible to undo.

<!-- DIAGRAM (greyscale): The Diffie–Hellman paint analogy. Top: a common public color shared by Alice and Bob. Each adds a private color (shown as a different shade), producing public mixtures that are exchanged across the middle, where an eavesdropper sees only the public colors. Bottom: each adds their own private color to the received mixture, arriving at the same final shared color. Beneath, the mathematical version: g, g^a mod p, g^b mod p, and (g^b)^a = (g^a)^b mod p. -->

A year later, Rivest, Shamir and Adleman built **RSA**, giving each person two keys: a **public key**, which anyone may use to encrypt a message to them, and a **private key**, which only they hold and which alone can decrypt it.[^v2-i17-rsa] Its security rests on an asymmetry, that multiplying two large primes is easy and factoring their product is infeasible. (British government mathematicians had found the same ideas a few years earlier, in secret.[^v2-i17-gchq]) Today, systems based on elliptic curves give the same security with much shorter keys. Run in reverse, the same machinery produces **digital signatures**: a private key signs a document's hash, and anyone with the public key can verify both who signed it and that it hasn't changed, which is how software updates prove where they came from.

### The chain of trust and the handshake

A public key is useless if you can't be sure whose it is. The internet's answer is the **certificate**, a document binding a public key to a name, such as a bank's web address, and signed by a certificate authority. Browsers carry a short list of trusted root authorities, which vouch for intermediate ones, which vouch for websites: a public-key infrastructure that's only as strong as its weakest member. When a Dutch authority, DigiNotar, was breached in 2011 and issued fraudulent certificates for Google, it was struck from browsers and went bankrupt within weeks.[^v2-i17-diginotar] The response, **Certificate Transparency**, requires every certificate to be recorded in public, append-only logs, so that fraud can be spotted by anyone watching. Trust, at internet scale, is maintained by making it auditable.

Every padlock in a browser's address bar puts these pieces together in a **handshake**. Under Transport Layer Security, browser and server perform a Diffie–Hellman exchange to agree on fresh keys, the server proves its identity with its certificate and a signature, and everything afterward travels under a fast symmetric cipher.[^v2-i17-tls] The keys are discarded after each connection, so a thief who later steals the server's private key still can't read recorded past traffic, a property called **forward secrecy**. **End-to-end encryption**, such as the Signal protocol used by WhatsApp and others, goes further, protecting messages even from the service that carries them, with keys that change at every message.[^v2-i17-signal]

### Cryptography in practice

What a builder actually meets is a short list of standards, and most of the work is choosing them, configuring them correctly and keeping them current.

On the web, that means **HTTPS everywhere**, which is HTTP carried inside TLS, with TLS 1.3 as the current version. Its predecessors are cautionary relics. SSL 3.0 was broken in 2014 by an attack called POODLE, which exploited the way it padded messages, and TLS 1.0 and 1.1 were formally retired in 2021; servers that still accept them, to accommodate old clients, can be pushed into using them by an attacker.[^v2-i17-poodle] A server should also tell browsers never to connect to it without encryption, a policy called HTTP Strict Transport Security. Free, automatically renewed certificates have made all of this nearly effortless.

Between networks, **virtual private networks** wrap traffic in an encrypted tunnel. The long-established standard, IPsec, is powerful and notoriously complex; a newer design, WireGuard, does the same job in a few thousand lines of code, small enough to audit, Saltzer and Schroeder's economy of mechanism in practice, and it was built into Linux in 2020.

For data at rest, the standard is AES with 256-bit keys, which also leaves margin against quantum attack: on disks, through full-disk encryption; in databases and storage services, usually by the platform, with keys held in a managed key service. For real-time audio and video, calls and conferences use the **Secure Real-time Transport Protocol**, SRTP, typically with AES, whose keys browsers negotiate automatically for video calls through a TLS-like handshake.[^v2-i17-srtp] The right algorithms, in the right modes, are already chosen by the standards. The common failures are elsewhere: old versions left switched on, certificates allowed to expire, keys stored next to the data they protect and encryption simply never turned on.

## The Quantum Threat

Interlude 14's third talk ended with a warning, and it lands here. Shor's algorithm, run on a large, error-corrected quantum computer, would factor large numbers and compute discrete logarithms efficiently, breaking RSA, Diffie–Hellman and elliptic-curve cryptography at once: nearly all the public-key cryptography the internet relies on. Symmetric ciphers and hashes fare better. Grover's algorithm speeds up brute-force search only quadratically, effectively halving the strength of a key, which is why the recommendation is simply to use 256-bit keys.

No quantum computer can yet do this, and estimates of when one might keep shifting. But the threat has a present-day form, called **harvest now, decrypt later**: an adversary can record encrypted traffic today and store it until a quantum computer can read it. Secrets that must stay secret for decades, medical records, diplomatic cables, industrial designs, are already exposed. So in August 2024, NIST published the first **post-quantum** standards: new public-key methods built on mathematical problems, many of them involving lattices, high-dimensional grids of points, for which no efficient quantum algorithm is known.[^v2-i17-pqc] The migration, replacing the public-key cryptography inside billions of devices, browsers and servers, is one of the largest coordinated engineering projects in computing, and it's already underway. (Quantum key distribution, which detects eavesdroppers through Interlude 15's back-action, is elegant but limited in range; most of the work will fall to the new mathematics.)


## Proving Without Revealing

Cryptography can do something stranger than hiding: it can prove a statement while revealing nothing beyond its truth. In a **zero-knowledge proof**, invented by Shafi Goldwasser, Silvio Micali and Charles Rackoff in 1985, a prover convinces a verifier that she knows a secret, such as a password or the solution to a puzzle, without disclosing anything about the secret itself.[^v2-i17-zkp] The classic illustration is a cave with two passages joined by a locked door deep inside. Peggy claims to know the door's password. Victor waits outside while she enters one passage at random, then calls out which passage he wants her to come back through. If she knows the password, she can always comply, opening the door if necessary; if she doesn't, she'll fail half the time. Repeat twenty times, and Victor is convinced beyond reasonable doubt, yet he has learned nothing about the password. Real zero-knowledge systems now let people prove they're over eighteen without revealing their birth date, or that a transaction is valid without revealing its amount.

Two further tools compute without seeing. **Homomorphic encryption**, made fully possible by Craig Gentry in 2009, lets a server perform calculations on encrypted data and return an encrypted result, so a hospital could have its records analyzed by a cloud service that never sees a single name.[^v2-i17-gentry] It remains slow, but it's improving. And **differential privacy**, formalized by Cynthia Dwork and colleagues in 2006, adds carefully calibrated random noise to statistics drawn from a database, enough that no individual's presence or absence can be detected, while the aggregate stays accurate.[^v2-i17-dp] The U.S. Census Bureau used it to protect the 2020 census. It's Interlude 15's squeezed light in social form: you can't eliminate the noise, but you can choose where to put it, precise about the population, deliberately vague about each person.

## Who Are You, and What May You Do?

Interlude 13 separated identifiers, authenticators and attributes; security turns them into practice. **Authentication** proves who you are, using something you know (a password), something you have (a phone or hardware key) or something you are (a fingerprint or face). Passwords alone are weak, because people reuse them, and once one site's stored passwords are stolen, attackers try them everywhere. **Multi-factor authentication** stops most such attacks, and **passkeys**, adopted widely since 2022, replace passwords with a public-key pair whose private half never leaves your device, so there's nothing reusable to steal from a server and nothing for a fake site to phish.[^v2-i17-passkeys]

**Authorization** decides what an authenticated person or program may do. The simplest scheme assigns permissions to **roles**, such as reader, editor or administrator, and roles to people; richer schemes decide case by case from **attributes**, such as the user's department, the data's sensitivity and the time of day. In modern systems, a successful login produces a **token**, a short-lived, signed statement of who you are and what you're allowed to do, which every service checks on every request. That's how single sign-on works, and how an app can be granted limited access to your calendar without ever seeing your password, through a standard called OAuth. Short lifetimes matter: a stolen token that expires in an hour does far less damage than a password that never changes. And so does **revocation**, the ability to withdraw access instantly when a laptop is lost or an employee leaves, which organizations neglect more often than they neglect granting it.

## Securing the Cloud

Put the pieces together, and the defense of a modern organization's software, data and uptime has a recognizable shape. The patterns are the same on every major cloud platform; the examples in parentheses use the names on Amazon Web Services, the largest, as one concrete instance. It's easiest to see by following a single request.

A customer opens the company's app and asks to see her account. Her request first reaches the **edge** of the provider's network, where services absorb denial-of-service floods, attempts to overwhelm a site with junk traffic (AWS Shield), and a **web application firewall** (AWS WAF) inspects the request for known attack patterns, such as attempts to slip database commands into a form field. It arrives over TLS, so it can't be read or altered on the way. A load balancer passes it into the company's **private network** (a virtual private cloud, or VPC), divided into subnets: public-facing services in one, application servers in another, databases in a third with no route to the internet at all. Between them, **firewalls** enforce rules. Simple ones filter traffic by address and port; stateful ones track each conversation and admit only replies to connections properly opened; in the cloud, each server or service carries its own firewall, a security group, which admits only the specific traffic it needs, from the specific places it should come from.

The application checks her **token**, confirming who she is and what she may see, and asks the database for her records, using its own identity, an IAM role, with permission to read only what it needs. The database decrypts the data with a key it requests from a **managed key service** (AWS KMS), which logs every use; the application's own credentials come from a **secrets store** (AWS Secrets Manager) rather than being written into its code. Every step leaves a record in **audit logs** (AWS CloudTrail), gathered in one place and watched by rules and, increasingly, by machine learning (Amazon GuardDuty), for anything unusual: a login from a new country, a sudden mass download, an administrator acting at three in the morning.

Behind that path stand the practices that keep it safe. The cloud runs on a **shared responsibility model**: the provider secures its data centers, hardware and core services, and the customer secures its own configurations, identities and data, which is where most cloud breaches happen, through a storage bucket left open to the public or an account with far more power than it needs. So **identity is the perimeter**: least privilege for every person and program, multi-factor authentication for every administrator, no long-lived access keys and the all-powerful root account locked away for emergencies. Organizations with many accounts set guardrails across all of them at once, policies that no individual account can override, and switch on settings that block public access to storage by default. Infrastructure is defined as **code**, as Interlude 10 described, so that automated checks can catch a misconfiguration before it's deployed, and scanners continuously check the live environment against policy (AWS Config and Security Hub).

Software reaches production through a **pipeline** that tests it for security as well as for function, the practice called DevSecOps: scanning code and its dependencies for known vulnerabilities, keeping a software bill of materials that lists every component, scanning container images, signing builds so that only verified code can be deployed and patching promptly when a flaw is announced. Data is **backed up** in copies that ransomware can't reach, either offline or immutable, locked so that not even an administrator can delete them before their time. And there's a rehearsed **incident response** plan, because the question isn't whether a breach will happen, but how quickly it will be detected, contained and recovered from.

Connected devices extend all of this to the edge. Interlude 15 described their particular defenses, secure boot, unique identities, signed updates and the end of default passwords; the general pattern is to treat them as untrusted, isolate them on their own network segments and plan for their whole lifetime of updates, including the day the maker stops supporting them. On AWS, devices connect through a service called IoT Core, each authenticating with its own certificate and allowed only the topics its policy permits, and edge software called Greengrass extends the same identities, permissions and signed updates to gateways that run code locally, Interlude 15's fog layer with the cloud's security model carried down to it.

Finally, an organization needs evidence that its defenses work, and the most direct evidence comes from attacking itself. In a **penetration test**, authorized specialists try to break in, by every means an attacker might use, and report what they found. Larger organizations run **red teams**, which play the adversary over weeks or months, against **blue teams**, which defend, and many pay outsiders through **bug bounties** for reporting flaws rather than exploiting them. AI is now part of this work on both sides, a tool for finding weaknesses faster. It's assurance applied to security, the subject Chapter 22 will take up in general.

## When Boundaries Fail

Most breaches don't defeat the mathematics. They go around it.

Some exploit **bugs**. In 2014, a missing length check in OpenSSL, the cryptographic library used by a large share of the world's web servers, let attackers read chunks of servers' memory, including private keys; the bug was called Heartbleed.[^v2-i17-heartbleed] Some exploit **physics**. In 2018, researchers revealed Spectre and Meltdown, flaws in the way modern processors speculatively execute instructions ahead of time, which let one program infer another's secrets from tiny differences in timing, Interlude 15's measurement turned into espionage.[^v2-i17-spectre] Many exploit **people**: phishing emails, fake login pages and phone calls impersonating support staff remain the most common way in, because the human interface is the hardest to patch. And some exploit **trust itself**. In 2020, attackers inserted malicious code into an update of SolarWinds' network-management software, which was then delivered, signed and trusted, to about eighteen thousand organizations, including American government agencies.[^v2-i17-solarwinds] In 2024, a volunteer maintainer of xz, a small compression library used by nearly every Linux system, turned out to be a patient attacker who had spent about two years earning the trust of the project before inserting a backdoor. It was caught just before it spread widely, by a Microsoft engineer who noticed that logins had become half a second slower.[^v2-i17-xz] Open code gave the world the chance to find it; it took an accident of attention to use that chance.

## Securing Learning Machines

The machine learning of Interlude 11 opens attack surfaces of its own. **Adversarial examples**, inputs altered in ways imperceptible or meaningless to people, can make a model confidently wrong: a few stickers on a stop sign led one vision system to read it as a speed-limit sign.[^v2-i17-adversarial] **Data poisoning** corrupts a model by slipping crafted examples into its training data. Models can leak what they learned: researchers have extracted verbatim personal information from a large language model's training data simply by querying it. And language models and the agents built on them face **prompt injection**: instructions hidden in a web page, email or document that the model reads as part of its task, and may follow as if they came from its user. It's the oldest problem in security, the confusion of data with commands, in a new and slippery form, because a language model's instructions and its data are written in the same language.

Whether to publish a model's weights, or keep them private, is Kerckhoffs's debate again. Openness lets outsiders find flaws, adapt models and avoid dependence on a few companies; it also gives every capability to everyone, including those who'd misuse it, with no way to recall it. There are serious arguments on both sides, and different answers may suit different levels of capability.

AI is also now an actor in security. Defenders use it to find vulnerabilities before attackers do; attackers use it to write convincing phishing, find flaws and, according to public reports in 2025, run large parts of intrusion campaigns with little human direction. The basic encapsulation tool for any untrusted code, including an AI agent's actions, is the **sandbox**: a sealed environment with only the permissions a task requires. How to contain an agent capable enough to look for a way out of its sandbox is a question for Interlude 20 and for Chapter 22.

## Protecting Communities

Security doesn't stop at the edge of the network, and this interlude's boundaries extend into streets and skies.

Criminologists have long argued that crime can be designed out as well as punished. **Situational crime prevention**, developed by Ronald Clarke from the 1980s, reduces crime by changing the circumstances that make it easy or rewarding: better lighting, sightlines and locks, Oscar Newman's "defensible space," and, most powerfully, making the prize worthless.[^v2-i17-clarke] Electronic engine immobilizers, which make a car impossible to start without its own coded key, contributed to a large fall in car theft across many countries from the 1990s onward; a car that fits only one key is a car that's hardly worth stealing.[^v2-i17-immobilizer] Encapsulation, here, protects not by hiding the asset, but by binding it to its owner.

The oldest version of the problem is political. In *Against the Grain*, James C. Scott, whom Chapter 15 met, argued that the earliest states arose around grain because grain could be seen, measured, stored and taxed, and that the walls of early cities kept "barbarians" out and, often, subjects in.[^v2-i17-scott] Protection and control were built from the same bricks, as they still are.

Today's community boundaries face sensors, not just intruders. Cameras with **facial recognition**, linked to databases of billions of faces scraped from the internet, can identify strangers on the street; license-plate readers log where cars travel; smart speakers listen for their wake words. Each serves a purpose, and each erodes the anonymity of public life, which the drawer's civilizational back-action warned about. The defenses are partly technical, such as processing data on the device so it never leaves, collecting only what's needed and discarding it promptly, and partly legal, such as Europe's General Data Protection Regulation.

And the boundaries extend into the air. In December 2018, reported drone sightings shut down London's Gatwick Airport for about thirty-three hours, stranding more than a hundred thousand travelers, and no one was ever charged.[^v2-i17-gatwick] Counter-drone systems detect drones by radar, radio signals, sound and cameras, and stop them with jamming, nets or other drones, though jamming is tightly restricted, since it disrupts everything nearby. Manufacturers build **geofences** into drones' software, invisible boundaries around airports and prisons that the drone refuses to cross, encapsulation drawn in the sky. And since 2023, most drones flying in the United States must broadcast a **remote identification** signal, a license plate for the air. The same logic now extends to every machine that moves on its own: in 2015, researchers took remote control of a Jeep's steering and brakes through its entertainment system, and the manufacturer recalled 1.4 million vehicles.[^v2-i17-jeep] When machines act in the physical world, a software boundary becomes a physical one.

## When Protective Boundaries Become Dangerous

Every boundary in this interlude can be turned around. Encryption that protects a dissident from a dictator also protects a criminal from the police, which is why governments have repeatedly sought "backdoors" that would let them read encrypted messages, from the 1990s Clipper chip to today, and why cryptographers have consistently answered that a backdoor for the good guys is a vulnerability for everyone.[^v2-i17-clipper] Secrecy that protects a patient's privacy can also protect an institution from accountability: the sealed settlement, the classified failure, the algorithm whose workings are a trade secret even to the people it judges. The distinction this interlude keeps returning to is between protecting a participant's autonomy and protecting a powerful system's unaccountability. The mathematics is the same. The ethics are opposite.

## Bob, Through the Looking-Glass: Nothing Worth Stealing

*The conjecture, in one line: the strongest protection may not be a higher wall, but a world in which what's valuable is bound to its owner, so that taking it is pointless.*

<!-- Sam's Bob: initial framing, to develop. -->

Most security builds walls, and walls invite climbers; every advance in defense has called forth an advance in attack. But a few of this interlude's mechanisms work differently. A passkey leaves nothing reusable on a server to steal. An engine immobilizer makes a stolen car inert. Differential privacy makes a database useless for finding any one person. A digital signature can't be lifted from one document and pasted onto another. In each case, the protected thing is bound to its context, its owner or its purpose, so that removing it destroys its value.

My conjecture is that this could become a design principle for whole systems, and for the civilization of Volume III: make value non-transferable where it should be, so that stolen goods don't work for the thief, stolen data means nothing outside its context and stolen identities can't be worn. Things that fit only their owner, physically or digitally, are rarely worth stealing. What's established is each mechanism; what's conjecture is that a society could be designed so that most of what it values is bound in this way, reducing the motive for theft rather than only raising the cost of it. The obvious objection is that binding value to its owner can also bind people to their systems, the cage of Chapter 17 in a new form. The design question would be how to bind value without binding freedom.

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

[^v2-i17-pqc]: NIST, FIPS 203 (ML-KEM), FIPS 204 (ML-DSA) and FIPS 205 (SLH-DSA), August 2024.

[^v2-i17-zkp]: Shafi Goldwasser, Silvio Micali and Charles Rackoff, "The Knowledge Complexity of Interactive Proof-Systems" (1985), STOC; the cave illustration is from Jean-Jacques Quisquater et al., "How to Explain Zero-Knowledge Protocols to Your Children" (1989), CRYPTO.

[^v2-i17-gentry]: Craig Gentry, "Fully Homomorphic Encryption Using Ideal Lattices" (2009), STOC.

[^v2-i17-dp]: Cynthia Dwork, Frank McSherry, Kobbi Nissim and Adam Smith, "Calibrating Noise to Sensitivity in Private Data Analysis" (2006), Theory of Cryptography Conference.

[^v2-i17-passkeys]: Passkeys are based on the FIDO2 and WebAuthn standards of the FIDO Alliance and the World Wide Web Consortium.

[^v2-i17-heartbleed]: The Heartbleed bug (CVE-2014-0160) was disclosed in April 2014.

[^v2-i17-spectre]: Paul Kocher et al., "Spectre Attacks: Exploiting Speculative Execution" (2019), IEEE Symposium on Security and Privacy; Moritz Lipp et al., "Meltdown" (2018), USENIX Security.

[^v2-i17-solarwinds]: The compromise was disclosed in December 2020.

[^v2-i17-xz]: The xz Utils backdoor (CVE-2024-3094) was discovered by Andres Freund in March 2024.

[^v2-i17-adversarial]: Christian Szegedy et al., "Intriguing properties of neural networks" (2014), ICLR; Kevin Eykholt et al., "Robust Physical-World Attacks on Deep Learning Visual Classification" (2018), CVPR; Nicholas Carlini et al., "Extracting Training Data from Large Language Models" (2021), USENIX Security.

[^v2-i17-clarke]: Ronald V. Clarke (ed.), *Situational Crime Prevention: Successful Case Studies* (1992; 2nd ed. 1997); Oscar Newman, *Defensible Space* (1972).

[^v2-i17-immobilizer]: Jan C. van Ours and Ben Vollaard, "The Engine Immobiliser: A Non-starter for Car Thieves" (2016), *Economic Journal* 126: 1264–1291.

[^v2-i17-scott]: James C. Scott, *Against the Grain: A Deep History of the Earliest States* (2017).

[^v2-i17-gatwick]: The disruption lasted from 19 to 21 December 2018; see Sussex Police statements.

[^v2-i17-jeep]: Charlie Miller and Chris Valasek, "Remote Exploitation of an Unaltered Passenger Vehicle" (2015); Fiat Chrysler recalled about 1.4 million vehicles in July 2015.

[^v2-i17-clipper]: Harold Abelson et al., "Keys Under Doormats" (2015), *Journal of Cybersecurity* 1: 69–79.

[^v2-i17-poodle]: Bodo Möller, Thai Duong and Krzysztof Kotowicz, "This POODLE Bites: Exploiting the SSL 3.0 Fallback" (2014); RFC 8996, *Deprecating TLS 1.0 and TLS 1.1* (2021).

[^v2-i17-srtp]: RFC 3711, *The Secure Real-time Transport Protocol (SRTP)* (2004); WebRTC uses DTLS-SRTP (RFC 5764) to negotiate keys.
