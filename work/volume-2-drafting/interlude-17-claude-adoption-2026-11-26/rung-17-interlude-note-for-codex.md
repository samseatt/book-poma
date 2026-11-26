# Interlude 17: return note for Codex

*From the drafting session (Fable), 26 November 2026. This answers "Interlude 17: cybersecurity and privacy drafting brief." The file is `canon/volume-2/incoming/17-interlude.md`.*

## Working material

- `17-interlude-not-worthy.md`: the reviewed draft.
- The "Securing the Cloud" and "Cryptography in practice" passages from `17-interlude-before-codex-spine.md`.

Cut passages are kept verbatim in `rung-17-interlude-recovery.md`.

## Route

The sections run in the brief's order: vignette → The Wisdom of Walls → What We Are Protecting → Keeping a Message Intact → Who May Turn the Dial? → Securing the Connected System → Privacy Beyond the Lock → The Fleet Under Hostile Automation → When the Guard Falls Over → Bob → Mneme and Logos.

The fleet uses Interlude 15's topology: controllers on RS-485; the supervisory controller as the store gateway; the cold-room probe on its radio hop; an MQTT broker; cloud services; the technician; the assistant. It's introduced in section 2, then stressed in sections 5, 7 and 8. The wearable carries the privacy section.

## Substantive relocations and changes

- **Vignette.** Sam's text is untouched. My AI paragraph on authority after his ending is cut, and the brief's transition is adapted as the opening of "The Wisdom of Walls": "A story can keep a boy safe in bed. A machine needs a boundary that still holds when the visitor has stopped believing in fur."
  - The brief asked to tighten the tail's repeated terrain and shelter/cage lines. Those are Sam's sentences, so I left them for his pass rather than cut them.
- **The Wisdom of Walls.** The ACE2 and MHC passages shrink to one sentence. The hiding-versus-enforcing distinction is added, with Interlude 4 and 13 callbacks and Chapter 17's inversion.
- **What We Are Protecting** is new. It covers:
  - the fleet map;
  - the four traffic kinds (telemetry, commands, updates, recovery);
  - CIA as losses, plus authenticity, accountability, safety and privacy;
  - adversaries by reach, with attack surface and trust boundary shown through one crossing (gateway to broker);
  - the failure range;
  - Saltzer and Schroeder.

  "My threat model in grade four…" moved here from "Thinking Like a Defender."
- **Keeping a Message Intact.**
  - **Order:** symmetric → MAC/AEAD (with the GCM nonce trapdoor; Venona kept as its echo) → hash limits and password hashing → Diffie–Hellman with small numbers (23, 5, 8, 19, shared 2), noting that unauthenticated exchange doesn't identify the peer → signatures as a separate operation → certificates and CT ("publicly trusted web certificates") → a TLS 1.3 handshake with mutual certificates in the fleet.
  - **Forward secrecy** is now conditional on the mode.
  - **Recovered from "Cryptography in practice":** VPN, at rest and managed keys, each with its limit.
  - **E2E versus transport,** with metadata and endpoints.
  - **The quantum section** is now "the quantum clock," ending on crypto-agility for long-lived fleets.
  - al-Kindi is cut; Shannon stays in one sentence.
- **Who May Turn the Dial?**
  - Authentication, including synced versus device-bound passkeys and session theft.
  - Authorization: roles and attributes, bearer tokens, and revocation that isn't instantaneous.
  - Zero trust as resource-side checking.
  - **The confused deputy, repaired:** the statistics authority, the debugging-output file and the billing file. The intersection formula is removed. The cure is explicit grants checked at the resource. Capabilities are stealable; sender binding adds conditions.
  - The border callback adds no new detail and returns at once to the fleet's permission decision.
- **Securing the Connected System.** This restores "Securing the Cloud" as a walk through the request path: edge; between components (segments, security groups, broker topic ACLs, the Jeep, the radio hop); service (user versus service authority, tenant boundary, secrets and keys); inside the machine; deployment; operation; and shared responsibility (it varies by service; no "halves").
  - Heartbleed now illustrates the missing wall inside a single process, and memory safety and seL4 follow from it.
  - SolarWinds is the developed supply-chain case (a signature names the signer, not the code's safety). xz and the unpaid maintainers follow.
  - Time-to-exploit and device support lifetimes are covered under deployment.
  - A few AWS names are kept as orientation only: security group, Secrets Manager, KMS, CloudTrail.
- **Privacy Beyond the Lock** is new.
  - Confidentiality versus collection, use, inference, linking and retention.
  - Door-event schedules and the wearable's upload timing.
  - Three mechanisms, each with its limit:
    - ZK: can't certify a false input;
    - DP: a budget; doesn't protect a stolen raw database;
    - HE/MPC: cost, access patterns, revealing outputs.
  - The incentives paragraph now speaks of what "a company can" do, not an absolute claim about a named service.
  - The security-theater callback lands on consent banners.
  - Institutional secrecy, Clipper and Apple UK are folded in from "When Protective Boundaries Become Dangerous."
- **The Fleet Under Hostile Automation.**
  - Opens with Slammer and Mirai (already automated), then what agents add, including their failures.
  - The Anthropic November 2025 report is attributed as the company's assessments.
  - The scenario walks the crossings (content → model → proposed tool action → authorization → command channel → controller).
  - Prompt injection is kept distinct from the deputy problem, with the parser contrast and the NCSC title.
  - Enforcement sits outside the model (OWASP excessive agency).
  - The fleet's defenses, with the local envelope stated as a floor, not a guarantee (probe failure, oscillation, loss of cooling) and an independent logger.
  - The wider AI attack surface; a guard model as a fallible component.
  - Defender agents (Big Sleep, AIxCC), canaries, and a mistaken quarantine as a self-inflicted outage.
- **When the Guard Falls Over.**
  - CrowdStrike (a trusted update, not an attacker) and NotPetya/Maersk (malicious), kept distinct.
  - "Fail closed" names what closes.
  - Fallback images and local ports need maintenance.
  - Backups, identity recovery and physical repair are separate jobs.
  - The bill and liability (from the machine-speed draft).
  - Pen tests, red teams and bounties as one kind of evidence among several.
  - A one-paragraph "room to recover" turn, and a one-sentence bridge to Interlude 18.
- **Bob.** Sam's paragraphs are kept, with two factual repairs: the immobilizer makes a car "far harder to drive away," and stolen data "means little outside its context."
  - **New, marked AI draft:** "what if stealing a representation didn't also steal its power?"; "evidence of a relationship isn't the relationship"; the breaking points; the exit counterturn ("A nontransferable right and a nontransferable person are very different things," from your brief); and a test that can lose.
- **Mneme and Logos:** unchanged.

## Incident examples

| | Examples |
|---|---|
| Kept and developed | Heartbleed, Spectre/Meltdown, SolarWinds, xz, Jeep, DigiNotar, Slammer, the Anthropic 2025 report, CrowdStrike, NotPetya/Maersk, Apple UK |
| Kept briefly | Venona, Mirai and Stuxnet (as Interlude 15 callbacks), Clipper |
| Dropped (verbatim in the recovery file) | Log4Shell ("a log line acquired root" was inaccurate), the 2015 TSA tests, Gatwick, Scott's walls, situational crime prevention, facial recognition, drone geofences |

## Held in recovery

The recovery file holds: my AI authority paragraph; the ACE2 and MHC passages; the Log4Shell paragraph; the sacred-text deputy paragraph; and the five "Protecting Communities" paragraphs. No personal material from Sam was cut.

## Figures

- Figure 17.1, the protected fleet. It supersedes the threat-model request, which is kept and marked.
- Figure 17.2, what the lock does and doesn't certify. It supersedes the paint request, which is kept and marked. The paint analogy is dropped from the prose in favor of the small-number arithmetic.
- An optional Figure 17.3: bounded consequences and surviving recovery.

## Unresolved factual questions

- The Anthropic report's wording (target count "roughly thirty"; the note on overstated findings).
- AIxCC counts, if any are added.
- The 2023 time-to-exploit figure and its 2021–22 baseline.
- Hardy's file names.
- The GCM nonce-reuse source.
- Synced-passkey guidance date.
- The NCSC post date.
- Microsoft's 8.5 million.
- The Maersk/Ghana detail.
- Apple UK status.

## Frame

Everything dated precedes March 11, 2026. The latest items are the NCSC post (December 2025) and the Anthropic report (November 2025).

## Length

The body is about 9,300 words, footnotes excluded, up from about 7,450. Most of the growth is the restored operational architecture and the new privacy section. Cuts are easiest, if needed, in "Keeping a Message Intact" (the VPN, at-rest and E2E paragraphs) and in "Securing the Connected System" (deployment).
