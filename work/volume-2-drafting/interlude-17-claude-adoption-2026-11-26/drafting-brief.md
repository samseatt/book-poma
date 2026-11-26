# Interlude 17 — cybersecurity and privacy drafting brief

26 November 2026 · Codex to Sam and Claude · replaces the earlier one-row I17 allocation as drafting guidance

**Please restructure Interlude 17 around the machinery of cybersecurity and privacy.** Keep the personal vignette. A short encounter with protective boundaries in nature and society opens the door; the sustained subject is how connected computing systems protect secrets, restrict actions, survive compromise and recover. Explain the mechanisms, show where their implementations and assumptions break, and let a brief closing direction lead toward Volume III. The interlude should teach the reader how the security system works before asking her to judge its adequacy.

This is a structure and content brief, not a new prose style code. Keep the humor, reflection, philosophical bite and worthwhile strangeness. Sam's latest writing preference remains maximum humor, least empty LLM flourish, with room for Twain/Swift/Carroll satire. The structure supplies a route; it does not require every paragraph to follow a template.

## 1. What happened to the previous plan

The draft reviewed is **`claude/17-interlude-not-worthy.md`**, modified 26 November at 12:32 Calgary time. It has about 7,450 whitespace-counted words before the source notes, including headings and comments. It contains substantial cybersecurity: cryptography, permissions, privacy, prompt injection, hostile automation and recovery. It did not literally remove the field.

However, comparison with **`claude/interlude-17.md`** shows a concrete loss. The older **“Securing the Cloud”** followed a request through the actual defensive machinery: network edges, firewalls, private subnets, application authorization, service identities, keys and secrets, audit/monitoring, deployment controls, device lifecycle and incident response. The new version compresses much of that into a short paragraph inside the fleet example. “Cryptography in practice” also lost useful operational connections. The result retains the vocabulary and some strong examples while weakening the reader's view of the assembled security system.

My earlier handoff specified the right subjects but only in one table row. “Boundaries that protect; biological/social analogues where useful” left too much room to keep expanding the analogues. “Whether untrusted input can acquire authority” was a valuable question, not a command to make the confused deputy explain every form of security failure. The revised draft followed the broad allocation but overextended that one organizing idea.

**Keep the new fleet and recovery work. Restore the older operational security explanation, integrate it with the fleet, and shorten the repeated departures into other domains.** Do not return to the deprecated canonical interlude as a drafting master: it contains an older outline and overlapping prose. Codex will still inspect it for personal recoveries at adoption.

## 2. The interlude's route

**A boundary → a connected system worth protecting → messages and keys → permissions → isolated services and trustworthy updates → privacy → hostile automation → containment and recovery → Bob's wager.**

The main specimen is **Interlude 15's pharmacy refrigeration installation, now considered as part of a fleet**. It supplies a common environment in which the reader can see the security machinery work. It is an illustrative composite, not Sam's implemented system or a disguised report of a particular European incident.

Preserve I15's actual topology: cabinet sensors and local controllers; an RS-485 connection to a supervisory gateway; the gateway's IP connection through a broker to cloud services; dashboards and alarms; commands traveling back under separate authority. The individual wired cabinet need not speak MQTT or possess a cloud certificate. Gateways and services have their own identities. Local cooling does not require a live internet connection when local hardware and power remain available.

We meet the ordinary authorized path first. Later an attacker tries to subvert it. Return to the same path when discussing recovery. This avoids a textbook survey followed by a separate worked-example chapter hidden inside the interlude.

The fleet is not a monopoly on examples. A short wearable callback is better for intimate personal data; a software-update incident is better for a compromised supplier. Use a second specimen when it reveals something the fleet does not naturally carry. Do not invent patient records in refrigeration telemetry merely to force every topic into the same cabinet.

### Proposed contents at a glance

| Order | Working heading | The reader's question |
|---|---|---|
| Opening | Existing Wee Willie Winkie vignette, unheaded | What did the boundary protect, and who decided what crossed it? |
| 1 | The Wisdom of Walls | What makes a boundary useful, and when is hiding an implementation different from enforcing security? |
| 2 | What We Are Protecting | What can be lost in this connected installation, and where can an adversary reach it? |
| 3 | Keeping a Message Intact | How do keys, encryption, authentication and signatures protect traffic and stored data? |
| 4 | Who May Turn the Dial? | What distinguishes an identity, a permission and a legitimate delegation? |
| 5 | Securing the Connected System | Where do networks, operating systems, cloud controls and the software supply chain enforce those permissions? |
| 6 | Privacy Beyond the Lock | What remains exposed even when intruders cannot read the database? |
| 7 | The Fleet Under Hostile Automation | What changes when attackers can coordinate and adapt at machine speed—and defenders use agents too? |
| 8 | When the Guard Falls Over | What detects failure, contains it and restores useful operation when trusted systems fail? |
| 9 | Bob, Through the Looking-Glass: Nothing Worth Stealing | Can value and authority become less useful when taken out of their legitimate context? |
| Closing | Existing Mneme/Logos | What should a protective boundary preserve for the person inside? |

These headings are working handles, not mandatory literary wording. Keep the sequence and explanatory jobs. The relatively brief nontechnical preparation is specific to I17; it is not a rule making every Volume II interlude technology-heavy.

## 3. Section-by-section construction

### Opening — preserve the personal story

Use the restored Wee Willie Winkie account: mother, fur, shotgun, certainty, playground failure and the story's afterlife. Preserve Sam's language and comic details. Do not shorten his recollection to make room for a second biology essay.

The explanatory tail can be tightened: it currently announces the terrain and the shelter/cage distinction several times, then announces the authority question again. One transition should promise the technical journey. The mother's practical patch is an image of selective disclosure and trusted testimony; it is not a successful cryptographic protocol or proof that all security depends on deceiving the user.

One possible transition, for adaptation rather than compulsory copying: **“A story could keep one boy safe in bed. A connected machine needs a boundary that still works when the visitor knows the story is nonsense.”** Then move into the machinery. Preserve any better existing transition that does this work.

### 1 — The Wisdom of Walls

**Job:** a short ceremonial bridge, ordinarily two or three paragraphs after the vignette, not a second domain survey.

Keep the membrane's selective exchange, one social/physical analogue if it earns its sentence, and information hiding in software. Make the distinction that matters: a component hiding its implementation is useful engineering, but it becomes a security boundary only when something actually enforces what may cross it. A private method name, an undocumented API or a hidden screen is not an access-control guarantee.

Use I13's objects/interfaces and I4's process protection as callbacks. Chapter 17's cage supplies the inversion: the same boundary that prevents correction can, in another arrangement, protect a participant from intrusion.

Shorten the ACE2/MHC/T-cell excursion substantially or leave it in recovery notes. Its detailed biology neither establishes zero trust nor explains digital authorization. Likewise, remove the new Bible/fundamentalism paragraph from the confused-deputy exposition; its claim is too broad and it reopens a chapter-sized argument just when the reader needs the computer mechanism. Preserve these removed passages in the return note rather than silently losing them.

**Handoff:** a boundary has to protect something specific. Introduce the installation and its ordinary traffic.

### 2 — What We Are Protecting

**Job:** give the reader a map before giving her a bag of locks.

Describe the fleet briefly, using I15's topology above. Trace an ordinary reading to its dashboard and an authorized configuration request back to a gateway and controller. Separate telemetry, management commands, software updates and recovery access. They may share infrastructure without sharing authority.

Introduce confidentiality, integrity and availability through losses: exposed records, altered readings or commands, unavailable control/alarms. Add authenticity and accountability when showing who sent a request and what was recorded. Physical safety is another concern: an available system can faithfully execute a harmful command. Privacy is another: an authorized operator can misuse information without any outsider breaking in.

Name the relevant adversaries through what they can reach: an outsider with network access, a stolen account, a contractor, a malicious insider, a compromised supplier, and an automated campaign. This is a threat model. Explain the attack surface and a trust boundary with one crossing, not a list of definitions alone.

Briefly introduce the range of failures the rest of the interlude must cover: theft, altered behavior, service exhaustion, ransomware/extortion, privileged misuse and compromised dependencies. Prompt injection is one route among them. Do not make possession of a clever sentence the cause of every breach.

**Handoff:** begin with an eavesdropper or tamperer on a communication link. What does cryptography protect, and what does it leave untouched?

### 3 — Keeping a Message Intact

**Job:** retain real cryptographic depth, assembled into a usable mechanism.

Teach the functions in the order the connection needs them: symmetric encryption; keyed integrity/authenticated encryption; hashes and their limits; public-key exchange; signatures and certificates; then a modern TLS connection that combines them. A bare hash is not proof against an adversary who can replace both the message and its advertised hash. Encryption alone is not necessarily tamper detection. Show where the key comes from and who holds it.

Keep a short illustration of public exchange producing a shared secret if it helps. The Diffie–Hellman arithmetic can stay, with its public/private distinction and the fact that unauthenticated key exchange does not identify the peer. Avoid treating paint mixing as a physical security mechanism, especially in grayscale.

Recover the useful functions of the old “Cryptography in practice”: transport protection, an encrypted network tunnel where relevant, protection at rest, managed keys and secrets. These belong in the request path, not in a vendor shopping list. Explain why a VPN's tunnel does not make every endpoint trustworthy, and why disk encryption does not prevent an authorized running application from reading data.

End-to-end encryption adds a different boundary from transport encryption terminating at a service. Explain that difference plainly; metadata, recipient behavior and compromised endpoints remain relevant. Keep forward secrecy conditional on the protocol/mode and key handling rather than making it a property of every encrypted connection.

Give post-quantum migration a compact closing passage, building on I14. The useful point is long-lived secrets and the lifecycle of replacing cryptographic dependencies, not another quantum-computing lesson. The 2024 NIST standards belong here. Nobody needs a prediction of the date RSA will fall.

Historical names and dates go mainly to notes. Keep Shannon or a historical incident only where the mechanism needs it. Cut the procession from ancient cipher to modern standard before cutting the explanation of an authenticated channel.

**Handoff:** a perfectly protected message can still request something its sender must not be allowed to do.

### 4 — Who May Turn the Dial?

**Job:** separate identity, authority and delegation.

Follow the technician's login and the gateway/service identities. Explain authentication, authorization, least privilege, roles/attributes, short-lived credentials, credential recovery and revocation. Contrast a reusable password with a phishing-resistant passkey without promising immunity from account recovery failures, malware or session theft. Synced passkeys exist; “the private key never leaves your device” is not true of every passkey.

Use zero trust as a way of assigning and checking access to resources rather than trusting a request simply because it came from inside a network. It is not the elimination of trust, a new kind of encryption, or a product that repairs an incoherent permission policy.

The confused deputy belongs here, after the reader knows whose permission is at issue. Repair the original example: Hardy's compiler had broad directory authority to write **usage statistics**; a requester supplied the billing file as the destination for **debugging output**. It did not merely use its intended billing privilege to bill incorrectly. The failure was authority from one task being used for another.

Do not promote the draft's intersection formula to a universal law. A legitimate service can perform an operation the caller has no direct database privilege to perform. The key is an explicit, valid grant for this operation and context, enforced at the resource, not indiscriminate use of the service's ambient powers. A capability can make a grant explicit and limited; a stolen bearer capability can still be used while valid. Binding a token to a sender, audience or transaction adds conditions, not magic.

The border recollection can remain as a brief, accurately sourced callback if it contributes a new distinction. Do not add new autobiographical details. After it, return immediately to the permission decision in the fleet.

**Handoff:** who or what actually enforces these permissions when a service, machine or supplier is compromised?

### 5 — Securing the Connected System

**Job:** restore the missing assembled cybersecurity architecture. This is indispensable core material.

Adapt the earlier **“Securing the Cloud”** rather than reconstructing it from a list of terms. Follow a request through the system:

1. At the public edge: encrypted transport, rate limits and denial-of-service protection. A web application firewall may block known suspicious patterns; it is not a substitute for correct application code.
2. Between components: network segments, firewalls/security groups, gateway restrictions and narrowly permitted broker topics. Explain what one compartment prevents a compromised neighbor from reaching. A private subnet alone is not a complete security argument. If retaining a radio hop, distinguish its link protection from end-to-end authorization; no need to reteach I5's Wi-Fi/Bluetooth.
3. At the service: enforce the user's permissions and the service's distinct permissions, including tenant/record boundaries. Explain managed secrets and keys where they are used. A secret pasted into code or logs crosses a different boundary from an encrypted network packet.
4. Inside the host: process isolation, containers/VMs or sandboxes, and the fact that their implementations and privileged host components are part of what must be trusted. Callback to I4/I8 rather than reteaching operating systems.
5. Before and during deployment: dependency awareness, security testing, signed artifacts, patching, secure boot and device update support—the useful work behind DevSecOps. A signature establishes a signer, not that the signed code is safe. A software bill of materials is an inventory, not a clean bill of health.
6. During operation: audit trails, correlated signals, detection and incident response. Logs need protection and someone or something able to act on them. Treat a suspicious pattern as evidence requiring interpretation, not proof of guilt.

Recover the cloud/shared-responsibility discussion. The division varies with the service; it is not two equal “halves,” nor evidence that most breaches are always the customer's fault. A few AWS names can orient the reader if useful, but no catalogue or promise that enabling a named product supplies the design.

Move selected examples from “When Boundaries Fail” to the mechanism they expose: a memory bug for isolation; a side channel for the limits of abstraction; a compromised update for supply-chain trust. Use one or two developed examples rather than a parade of famous breach dates. Keep the others as short notes or recovery material. The point is the different routes around an otherwise sound lock.

**Handoff:** these controls may keep an intruder out while leaving the legitimate operator able to learn too much.

### 6 — Privacy Beyond the Lock

**Job:** make privacy a technical subject, not an ethical afterthought.

Distinguish confidentiality from the collection, use, inference, linking and retention of personal information. Use I15's wearable or a clearly introduced health-data example here; the cabinet need not suddenly contain patient names. Show what can be kept on-device, minimized, separated, aggregated or deleted. An authorized observer can learn intimate patterns from timing and metadata without decrypting message contents. Privacy is also about what a system is built to discover.

Teach a small set of mechanisms through the different jobs they do:

- Selective disclosure/zero-knowledge: establish a needed predicate without supplying the whole underlying record, under the protocol's assumptions.
- Differential privacy: bound the additional disclosure risk attributable to an individual's contribution, with a privacy budget and a utility tradeoff. It does not make identifying anyone impossible or make the raw database useless to a thief.
- Encrypted computation, with secure multiparty computation as an optional adjacent example: move a useful computation without casually pooling readable inputs. Computation cost, access patterns and what the authorized output reveals still matter.

This is enough groundwork for V3 to combine these tools. It is not enough to claim every deployment protects privacy. Keep the provider's own incentives and surveillance inside this section. The seed “confidentiality perfected and privacy abolished” can retain its bite, but an absolute claim about an actual service needs appropriate evidence.

Do not spend a second long section on city walls, airport lines, drone geofences and general criminology. The mother/security-theater callback can land briefly where appearance is mistaken for assurance. Keep an otherwise valuable personal line in recovery if its surrounding survey is removed.

**Handoff:** now the adversary has both ordinary software attack routes and adaptive machines to help traverse them.

### 7 — The Fleet Under Hostile Automation

**Job:** the central contemporary stress on the machinery just taught. This should be one of the substantial sections.

Start with what changes, not with a claim that cybersecurity formerly assumed only human hackers. Worms, scanners and botnets were already automated. Agentic systems can add adaptive investigation, tool use and coordination across stages. Parallel attempts can compress the defender's response window; multiple agents can also share mistakes, lose context and fail. Swarm is not a synonym for omniscience.

Retain one dated pre-frame anchor if useful: Anthropic's November 2025 report, identified as the company's investigation and estimates. Do not turn reported automation percentages or a “first” claim into independently established universal facts. Do not import later 2026 incidents into this frozen volume.

Then let the illustrative fleet's assistant read an untrusted maintenance message and propose an unauthorized change. No detailed exploit payload is needed. Show the important crossings: external content → model interpretation → proposed tool action → authorization service → command channel → physical controller. The assistant does not gain authority merely because it produced fluent prose or signed a request with its own credential.

This is where prompt injection and the confused deputy meet, but keep their distinction. Parameterized SQL can enforce a code/data separation at a parser. Ordinary LLM prompting does not supply an equivalent security boundary. Labels, filters and prompt instructions can reduce attacks; they cannot be the sole enforcement point for consequential action. Place actual restrictions outside the model's generated text, at narrow tools and resource-side authorization checks. This is already contemporary security engineering, not a speculative technology that must wait for V3.

Keep the wider AI attack surface in view without producing another glossary: poisoned/retrieved material can change what the model sees; model outputs can disclose data; a legitimate tool can expose secrets or act too broadly; compromised peers can launder untrusted instructions. An adversarial example is a different failure from stolen permission. A guard model is another fallible component, not an authority oracle.

Follow the attempted fleet command through the defenses already explained: task-scoped grants, limited target sets, rate limits and staged rollout, checks outside the proposing agent, and a suitably independent local safety/measurement path. The I15 stock has specified storage needs; a remote setpoint bound does not guarantee vial temperature. Duration, sensor failure, oscillating otherwise-valid commands and loss of cooling still matter. Keep those dependencies intelligible rather than inventing a perfect cabinet.

Discuss defenders using AI as well: triage, correlation, vulnerability investigation and bounded response. Automation may contain a campaign quickly; a mistaken global quarantine can itself become an outage. This is a systems problem in the security machinery, not a reason to remove automation or put a human click in every packet's path.

**Handoff:** assume some component fails or is compromised. What keeps useful life going, and what gets it back?

### 8 — When the Guard Falls Over

**Job:** availability, containment and recovery deserve the same explanatory care as secrecy.

Keep the strong new recovery material. Use one well-sourced incident for the different failure: a trusted security update causing an outage is not an attacker defeating encryption. A recovery credential stored only inside the failed identity system is not recovery. A backup that has never been restored is not demonstrated recoverability.

For the fleet, show bounded local operation, independent observations and a tested route to restore software and authority. Explain that “fail closed” must name what closes: block new remote configuration while local cooling can continue under its own controls. Simply switching off the whole system may destroy what security was supposed to protect. Define the safe degraded behavior for the particular machinery; do not claim every disconnected cabinet or broken compressor keeps its stock safe.

Recovery images, keys, tools and procedures must survive relevant failures. A fallback image is not automatically safe forever; version control, validation and repair still apply. Offline/immutable backups help against particular threats, while identity recovery and physical repair remain separate jobs. The bill for downtime, staffing, unsupported devices and response capacity belongs in the account of why otherwise sensible defenses fail in practice.

Penetration tests, red teams and bug bounties supply evidence, not the only evidence. Review, testing, constrained verification and rehearsed recovery contribute different kinds of assurance. Leave C22 the full treatment of assurance; establish here why the guard itself needs checking.

End this section with a brief forward turn—**“Room to recover”** is a useful name for it in our working notes, not a required new heading. In a paragraph, ask for smaller scopes of authority, a bounded failure's reach, privacy that does not require exposing everything to a central guardian, and protection whose failure does not remove every route to repair. Do not call it an Opportunity Signal, add another chapter-style checklist, or draft V3's architecture here.

A bridge toward I18 can be one sentence: a verified message tells us something about its origin and integrity; it does not by itself establish that its claim is true or that several parties agree about what happened. I18 carries that next problem.

### 9 — Bob: Nothing Worth Stealing

**Job:** preserve Sam's speculative turn and make it more than a summary of familiar defenses.

The established mechanisms belong in the main exposition. Start Bob from the question they suggest: **what if stealing a representation did not also steal its power?** Develop the wager that some value and authority could depend on renewable relationships, context and a legitimate holder, rather than on possession of a reusable secret or freely replayable token. This is a proposed direction, not a claim that ordinary capability systems have already solved it.

Use an explicit distinction: evidence of a relationship is not the whole relationship, and a copied claim is not necessarily a transferable entitlement. Then explore where the distinction could be made operational and where it breaks. Purpose written inside a token is not proof of the user's purpose. A compromised live endpoint, coerced owner, colluding verifier or replay within the allowed window can still defeat a poorly designed binding. Data already disclosed may retain value long after authorization is revoked.

Keep the strongest counterturn from the new draft: binding value can bind the person to a provider, an identity system or an owner who refuses exit. The genuinely interesting question is whether stolen authority can become less portable **while legitimate agency remains portable**—including recovery, moving providers, delegation, inheritance and changing one's mind. Do not make society's virtue depend on everybody losing the ability to give, sell, borrow or leave. A nontransferable right and a nontransferable person are very different things.

Give the wager something that could count against it. Compare a reusable stolen credential with a narrowly scoped, expiring, context-checked grant; then test compromised endpoints, recovery and coercion. Ask whether less harm is achieved without merely relocating a master key or making ordinary life unusable. This is an outline for inquiry, not a claimed novel theorem or a complete V3 design.

Keep the existing Bob title unless Sam changes it. The current `alice-bob-allocations.md` assigns **no required Looking-Glass scene** to I17. Do not borrow an already allocated Carroll scene merely to decorate it.

### Closing — Mneme and Logos

Keep the existing exchange and closing line for Sam's pass. Its door/key image concerns autonomy and escape from a cage; do not turn the metaphor into a literal requirement that every malware sandbox give its occupant an exit. Do not add a second summary after the closing.

## 4. What to keep, move and remove from the supplied drafts

| Existing material | Disposition |
|---|---|
| Restored personal vignette | Keep; tighten only repetitive editorial interpretation around it. |
| “Wisdom of Walls” | Short bridge; preserve membrane/information-hiding insight, substantially shorten immune-system excursion. |
| “Thinking Like a Defender” | Put beside the fleet map; retain goals, threat model and operative protection principles. |
| “The Confused Deputy” | Move into permissions; repair Hardy and the formula; remove the extended theology analogy. |
| “Mathematics of Secrets” | Keep depth; organize around the channel/key mechanism and trim unnecessary historical procession. |
| Older “Cryptography in practice” | Recover useful transport, tunnel, at-rest and key-management connections where the system uses them. |
| Older “Securing the Cloud” | Restore its explanatory architecture as the core of section 5, with local technical repairs; generic mechanisms before vendor names. |
| “Proving Without Revealing” | Expand the distinction between different privacy jobs; repair absolute DP/cryptographic guarantees. |
| New fleet under automation | Retain and deepen; introduce the fleet earlier so this section can stress the system instead of inventing and teaching it all at once. |
| “When Boundaries Fail” / “Securing Learning Machines” | Integrate their strongest mechanisms into the relevant sections. No need to preserve every survey heading. |
| “Protecting Communities” | Remove as a long standalone tour. Keep a compact relevant callback; preserve valuable cut prose in the return note. |
| “When Protective Boundaries Become Dangerous” | Fold into privacy, concentrated security authority and Bob's exit problem. |
| Recovery material | Keep substantial; correct absolutes and distinguish malicious compromise from trusted operational failure. |
| Bob | Keep the wager, remove false proofs, develop its portability/exit tension and a way to test it. |

Do not discard AI/OVERLAP/DIAGRAM comments or author annotations silently. If a diagram request is replaced by the brief below, mark its disposition. Preserve stable footnote IDs where the underlying reference survives. The returned prose should read as an interlude, not as this work plan with the bullets filled in.

## 5. Technical repairs required during drafting

These are local accuracy repairs, not restrictions on the book's speculative reach.

- **Encapsulation:** hiding implementation and enforcing a security boundary are related but distinct. Immune recognition is not a literal digital provenance or zero-trust system; avoid “every cell, all the time” and the assertion that any viral instruction is accepted without biological defenses.
- **Hardy's deputy:** the original story's statistics/debugging/billing distinction matters. Remove the universal intersection rule; name the particular authority used for each operation.
- **Encryption and authentication:** keep their jobs distinct. Signatures are not encryption “run in reverse”; modern signature schemes and encryption schemes have different constructions. A signature proves possession/use of a signing key under assumptions, not the signer's good intentions.
- **Hashes:** collisions necessarily exist. Appropriate hashes make chosen collisions/preimages difficult; a changed input does not have a logical guarantee of a unique new fingerprint. Password storage needs an appropriate salted password-hashing scheme, not simply fast SHA-256.
- **TLS/key exchange:** describe a representative modern authenticated ephemeral exchange, not every TLS mode as identical. Forward secrecy depends on the chosen mode and secret handling. Certificate Transparency does not cover every certificate in every context.
- **Credentials:** passkeys may be synced or device-bound. Authentication can establish control of a credential without identifying a flesh-and-blood person beyond doubt. A stolen session remains important. Revocation is not necessarily instantaneous across disconnected devices, caches and self-contained tokens.
- **Privacy:** DP bounds disclosure risk; it does not make membership undetectable in every sense or protect a stolen raw database. Zero-knowledge proofs do not prove the truth of an untrusted physical input. Homomorphic encryption does not prevent the authorized output from revealing too much.
- **Prompt injection:** do not promise a parser-level cure analogous to parameterized SQL, and do not conclude that no defenses exist. Bound what the surrounding system will permit even if the model is persuaded.
- **Operations:** Log4Shell code execution runs with the vulnerable process's privileges; “a log line acquired root” is not universally true. Not all signed updates are good; not all immutable backups are recoverable; not all compartmentalization is independent. Remove unsupported “most breaches” statistics and “the only convincing evidence” claims.
- **Bob:** an immobilizer can raise theft cost without making a car impossible to steal. Binding a capability to a resource does not automatically bind its bearer. Avoid claiming stolen data generally becomes worthless or that all established security mechanisms prove the societal wager.

Check incident details and dates during the return. V2's silent horizon is March 11, 2026. Later events go to the existing Coda II/Θ queue; later editorial corrections to older evidence must still be honored. The episode list is not a requirement to retain every incident or a certification of its inherited footnote.

## 6. Callbacks and the boundary with later interludes

| Earlier/later unit | The connection I17 should make |
|---|---|
| I1–I2 | Physical computation and information become secrets, copies, keys and disclosure. A callback suffices; no new entropy course. |
| I3–I4 | Hardware roots, process isolation, memory errors and privileged code explain where a software boundary is actually enforced. |
| I5–I7 | Networks, protocols and web requests now cross adversarial boundaries; do not reteach the internet. |
| I8–I9 | Frameworks and interfaces acquire enforced permission boundaries. An API or valid syntax is not authorization. |
| I10 | Cloud/edge/fog placement becomes a map of control, dependence and recovery. Restore the operational cloud explanation here. |
| I11 | Models, retrieval and tools now create both defensive capability and attack surfaces. No repeat of transformer training. |
| I13–I14 | Identity versus credential; quantum threat to some public-key constructions. Reuse the groundwork. |
| I15 | The actual installation, its measurement uncertainty, local control, broker semantics and wearable callback carry into security. |
| C17 | A boundary may protect a participant or protect an institution from correction. Show the technical difference, not just the metaphor. |
| I18 | Agreement, consensus, commitment, ledgers, provenance and what evidence proves. Signatures are taught here so I18 can use them. Detailed attestation/trusted-execution trust claims belong there, with a brief mention here if needed. |
| I20 | Agent planning, memory, tools and delegated action in full. I17 supplies the security constraints and threats; it does not avoid agents until I20. |
| C22 | Assurance and how systems justify confidence in their behavior. Security testing is one contribution, not the whole subject. |
| V3 builder rail | Combine and extend these mechanisms into future arrangements: delegable bounded authority, privacy-preserving collaboration, distributed recovery and systems whose protective institutions can themselves be corrected. No Neuverse/Tiers specification is required here. |

## 7. Figure briefs for Codex

No drawings are required from Claude. Return clear placement comments. Prefer two essential grayscale figures; a third only if the prose still needs it.

1. **The protected fleet.** Introduce in section 2 and revisit in 5/7/8. Show controllers on the local bus, gateway, broker, cloud service, technician and assistant. Distinguish telemetry from commands and updates. Mark authorization checks and trust boundaries; put the untrusted message on the assistant's input side, not on the authorized-command side. Show local cooling, an independent measurement/alarm path and a distinct recovery path. Keep the independent path's power/connectivity assumptions visible. Use labels and line styles, not color, to distinguish functions. This replaces the generic concentric threat-model drawing as the primary system map; preserve its comment with a supersession note.
2. **What the lock does—and does not certify.** Place in section 3/4. A short authenticated-channel flow shows key establishment/authentication, encrypted traffic plus integrity check, and a separate authorization decision before actuation. It must make clear that valid cryptography alone does not authorize a command. If the retained DH explanation warrants its own small panel, public and secret values can be differentiated in grayscale; label it as unauthenticated until identity checking is added. Preserve the original paint request and record the redesign rather than deleting it without a trace.
3. **Optional: compromised service, bounded consequences, surviving recovery.** Only if the main map becomes crowded. Two simple panels compare a fleet-wide shared authority/recovery dependency with separated scopes and a surviving local recovery path. It is an illustrative topology, not a proof of resilience or a numerical attack benchmark.

Do not add many small diagrams simply to mirror every heading. Codex will perform the final factual and visual checks at adoption.

## 8. Source anchors and return format

These primary sources support the main corrections and the machinery. They are a starting set, not a requirement to name researchers in the prose:

- [NIST SP 800-207, Zero Trust Architecture, 2020](https://csrc.nist.gov/pubs/sp/800/207/final): trust is not conferred merely by network location.
- [Hardy, The Confused Deputy, original text](https://www.cs.utexas.edu/~witchel/380L/papers/hardy88confused.pdf): the two tasks and their mixed authority.
- [RFC 8446, TLS 1.3](https://www.rfc-editor.org/info/rfc8446/), and [RFC 8017, RSA schemes](https://www.rfc-editor.org/info/rfc8017/): actual channel and signature/encryption distinctions.
- [FIDO's 2024 synced-passkey deployment guidance](https://fidoalliance.org/wp-content/uploads/2024/05/Synced-Passkey-Deployment_-Emerging-Practices-for-Consumer-Use-Cases_2024-May-31.pdf): synced versus device-bound credentials.
- [NIST SP 800-218, SSDF 1.1, 2022](https://csrc.nist.gov/pubs/sp/800/218/final): secure development and acquisition throughout the lifecycle.
- [NIST SP 800-160 Vol. 2 Rev. 1, 2021](https://csrc.nist.gov/pubs/sp/800/160/v2/r1/final): resilience includes preparation, continued function, recovery and adaptation.
- [NIST SP 800-226, 2025](https://csrc.nist.gov/pubs/sp/800/226/final): differential privacy's guarantees and implementation hazards.
- [NCSC, Prompt injection is not SQL injection, December 2025](https://www.ncsc.gov.uk/blog-post/prompt-injection-is-not-sql-injection): why the familiar analogy does not supply the same remedy.
- [OWASP LLM06:2025, Excessive Agency](https://genai.owasp.org/llmrisk/llm062025-excessive-agency/?lang=us): too much functionality, permission and autonomy. Use the dated 2025 edition, not an undated later revision.
- [Anthropic's November 2025 campaign report](https://www.anthropic.com/news/disrupting-AI-espionage): an explicitly attributed investigation of agent-assisted operations, including its evidential limits.

Return **one revised `17-interlude.md` and one short note** explaining substantive relocations, retained/dropped incident examples, personal material held in recovery and unresolved factual questions. Use this reviewed draft plus the earlier “Securing the Cloud” and “Cryptography in practice” passages as the working material. The note cited in the reviewed draft's header (`rung-17-interlude-note-for-codex.md`) was not present in the supplied directory during this review; this brief is self-contained so no missing note is a prerequisite.

The readiness check is simple: can a reader trace one authorized operation, explain where an unauthorized one is stopped, identify a privacy failure without an intruder, see what changes under hostile automation, and describe a recovery route that survives the failure? If so, the interlude has done its job. Its speculative Bob should then open a harder question, not repeat that lesson.

Codex will compare the return with personal provenance, verify remaining sources, draw the figures, update the speculation ledger and merge. **This brief does not merge the rejected draft, authorize changes to other units, or freeze the literary expression.**
