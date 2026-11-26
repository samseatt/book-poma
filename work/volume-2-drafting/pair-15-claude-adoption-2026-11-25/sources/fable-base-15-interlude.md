![](../assets/shared/interlude-gear.png)

<!-- AI-assisted: drafted from Sam's sketch and the new plan; awaiting Sam's pass. Diagram requests for Codex are marked DIAGRAM. -->

INTERLUDE 15

# Signals and Sensors

*Measurement, Actuation and the Internet of Things*

*MEASUREMENT*

Let me assure you, first, that I've never been slapped at work, or anywhere else in my adult life. I must come clean about one exception: I was once slapped by a cat. It was entirely my fault. I petted her the way you'd pet a dog, which is to say I called a dog's interface on a cat, and the cat, being pedantic, as cats are, returned an exception.

I have, however, been yelled at twice in my illustrious career. Neither was fully earned, and worse, for a consultant, neither came with a billing code. Both arrived as complete surprises, and the bigger surprise was that I stayed calm, which is saying something for a man who can be kept awake by a minor logical inconsistency.

The first came during my years at a large consulting firm, on a project for a Japanese consumer-electronics company: an application to manage their product catalog and inventory. The software was nearly done. What wasn't done was a hole in my own firm's firewall. Our building, built for consultants who make slides rather than test servers, wouldn't let my lab talk to the outside world, and punching a hole through it required the blessing of corporate IT, possibly at the national level, possibly at the global one, possibly from God, who reportedly doesn't return calls either. So I did what one does: waited, escalated, checked, escalated again, and quietly drafted plans for which towel to throw to whom when the final "no" arrived. In the end, my practice's partner talked to another partner, and after two weeks the hole appeared, as holes do once the right two people have lunch. I ran the last tests and closed the work without fanfare.

Meanwhile, as far as I can reconstruct, the client had been asking about progress through a channel of its own, one that never crossed my radar and that ran to my boss's boss. Business analysts draw communication plans; executives communicate by other means: golf courses, dinners, personal emails and a very specific brother-in-law named Guido. Somewhere along that channel, "waiting on firewall" had become "stalled," and "stalled" had become "Sam."

My boss, a highly intelligent, caring man and something of a mentor to me, arrived unannounced and unloaded a scold. There was no pause to interrupt, so I didn't. It went on, loud and passionate, for what felt like ten minutes, long enough for me to understand, gradually, what it was about. When he finally drew breath, I told him, quietly, that we'd gotten the connectivity and finished the system two days earlier. He left.

The architect whose team I was leading stared at me from his desk. We'd finished two days ago, he said; why on earth hadn't I said so right away? I told him I respected the man and wanted to hear him out. The real reason may have been simpler: I'd never been yelled at so thoroughly, and I wanted to hear how it ended. And in fairness to the scold, it wasn't entirely misdirected. The wait had cost the project a week, and the gods of firewalls, who answer to no one, were owed a hearing too. The scold had its place in the cosmos. It had merely landed slightly off in space and time. In my boss's defense, I'd made no noise about finishing. People expect success to announce itself, and silence is easily read as failure. Perhaps a little noise is good. Hold that thought.

The second came a few years later, on another assignment. I'd made a consultant's cardinal mistake, sympathizing with the client's urgency and giving an estimate to match, and was now working eighteen-hour days while billing eight. The project had looked like a row of identical modules. I'd estimated one cat; I got nine lives. Late one night, with the database administrator, a friend, off for the day, I made a small change to the structure of our own development database rather than lose a day, wrote the script he'd need to carry it forward and went home, planning to hand it to him in the morning. In hindsight, I should have emailed him that night. The next morning, I strolled in at an hour that could still be described as nine o'clock, coffee in hand, and found him at my desk, yelling, the favorite pastime of database administrators everywhere, at contractors in particular. He'd found the change before I could tell him about it, and assumed that people were changing things willy-nilly behind his back. He asked if I'd changed anything else. I hadn't. He turned and left before I could hand him the script.

Both men were people I liked and respected, with standards high enough to make broken patterns intolerable. And in both cases, our closeness made things worse: because we worked so well together, each expected me to be on the same page, so the moment something looked off the page, the alarm fired. The alarm worked perfectly both times. What failed was the mapping from what it detected to what was true. And half the fault, both times, was mine: I'd kept the cat in the box too long, sending no signal while the state of the work was known only to me. Come to think of it, I'd done the same with the cat who slapped me, leaving her in a superposition of cat and dog right up until I petted her.

Which brings me to another cat. Schrödinger's cat, in Interlude 14, sat sealed in a box, alive and dead at once, until someone opened the lid. Opening the box is the ultimate measurement: the moment a possibility becomes a fact. The two men who yelled at me each opened a box and found a cat he'd already decided was there. But the stranger lesson is about how long the boxes stayed closed. For two weeks in one case, and one night in the other, the state of the work was, for anyone outside, in a kind of superposition, finished and unfinished, sanctioned and rogue, and different channels, entangled with different people, collapsed it differently. When a measurement arrives late, through a channel no one is watching, you don't just get the wrong answer. You get two answers, racing each other, and whichever arrives first wins the argument. Engineers have a name for that: a race condition. This interlude is about what it actually means to open a box: how a property of the world becomes a signal, a signal becomes a measurement, a measurement becomes knowledge and knowledge becomes action. And it ends with the billions of small boxes we've scattered through the world, sensors and actuators opening and closing on our behalf every second, which, taken together, are giving a civilization something it has never had: senses of its own.

## Measurement at the Bottom

Interlude 14 left the measurement problem where physics leaves it: decoherence explains why the world looks classical, and the question of why there's a single outcome remains open. But quantum mechanics has more to say about measurement than its famous problem, and much of it is practical.

### Every measurement is an actuation

You can't measure something without interacting with it, and every interaction disturbs. Heisenberg's own illustration was a microscope: to see an electron, you must bounce at least one photon off it, and the photon's kick changes the electron's momentum, more the more precisely you try to locate it. Physicists call this disturbance **back-action**, and it means that measurement and action aren't opposites. Every measurement is a small actuation, and every instrument is, in a sense, an actuator that reads its own effect.

Back-action sets a floor on how precisely some quantities can be measured with ordinary methods, called the **standard quantum limit**. The detectors of the Laser Interferometer Gravitational-Wave Observatory, LIGO, which measure changes in the length of their four-kilometer arms smaller than a ten-thousandth of the width of a proton, ran up against that limit: the very photons used to measure the mirrors' positions jostle them. Since 2019, LIGO has injected **squeezed light**, light whose quantum fluctuations have been reshaped, reduced in the property that matters for the measurement at the cost of increasing them in one that doesn't, to measure below the limit that ordinary light would allow.[^v2-i15-squeezed] It's a trade made possible by the uncertainty principle itself: you can't eliminate the quantum noise, but you can choose where to put it.

### Reality as a consensus of records

Why do all observers agree about what a measurement found? If a quantum system is in a superposition, and decoherence entangles it with its environment, why does everyone who looks see the same result? Wojciech Zurek's answer, which he calls **quantum Darwinism**, is that the environment doesn't just make one record of a system's state; it makes many redundant copies.[^v2-i15-darwinism] Light scattered from a teacup carries information about its position in countless photons, each of which could tell a different observer where the cup is. Only certain states, the pointer states of Interlude 13, survive this copying intact, the way only well-adapted traits survive selection; those are the states the environment can broadcast widely and consistently, and they're the ones we experience as objective. In this picture, what we call objective reality is what many independent records agree on. <!-- AI draft, 2026-11-22. -->In Chapter Δ's terms, the milieu is the witness: a holon becomes a fact by leaving copies of itself in its surroundings.<!-- End AI draft 2026-11-22. --> Experiments since 2019 with defects in diamond and with photons have begun to observe the predicted redundancy directly.[^v2-i15-darwinismexp] It's an idea that will return, in a very different setting, in Interlude 18: agreement as the foundation of what a group of observers can treat as real.

<!-- AI draft, 2026-11-13. -->
This also closes a loop Interlude 14 left open. A quantum state can't be copied; that was the no-cloning theorem. So whatever the environment manages to copy a thousand times over can't be the quantum state itself. It is the part that survives copying, and that part is all we ever mean by a classical fact. Chapter 1 called a fact a mark with many witnesses. This is where the witnesses come from, and why there is nothing for them to witness until something has been disturbed.
<!-- End AI draft 2026-11-13. -->

### Weak measurement

Not every measurement has to collapse a system decisively. A **weak measurement** couples an instrument to a system only slightly, extracting a little information while disturbing it only a little. A single weak measurement tells you almost nothing, buried in noise. But averaged over many identically prepared systems, weak measurements can reveal what strong ones destroy. In 2011, a team led by Aephraim Steinberg at the University of Toronto used weak measurements of photons' momentum, followed by strong measurements of their position, to reconstruct the average paths that photons follow through a double-slit apparatus, trajectories that the standard picture says can't be observed for any single photon.[^v2-i15-weak] What they reconstructed was an average, not a path any individual photon is claimed to have taken, but it showed that the boundary between what can and can't be measured is subtler than the textbooks of the first talk suggested.

### Quantum sensing

The fragility that makes quantum computers hard to build makes quantum systems superb sensors: anything that disturbs a delicate quantum state can be detected by it. Atomic clocks, Interlude 12's most precise instruments, are quantum sensors of time. Atom interferometers split atoms into superpositions of two paths and recombine them, measuring gravity and acceleration precisely enough to map underground structures or navigate without satellites. Defects in diamond called nitrogen-vacancy centers, single misplaced atoms in the crystal lattice, carry electron spins so sensitive to magnetic fields that they can map the fields of single cells. And superconducting devices called SQUIDs measure magnetic fields a hundred billion times weaker than the Earth's, sensitive enough to record the faint fields produced by the electrical activity of the human brain, which Interlude 21 will meet.[^v2-i15-sensing] Quantum metrology, the science of using entanglement and squeezing to beat classical limits, aims eventually at what's called the Heisenberg limit, the ultimate precision quantum mechanics allows.


## What a Measurement Is

<!-- AI draft, 2026-11-13. -->
Strip the quantum vocabulary away, and the floor has shown what every measurement is made of, at any size. First, an interaction that leaves an instrument correlated with the thing measured. Second, an amplification of that correlation into a record that can't practically be undone, which in real instruments costs energy and produces entropy, as the clocks of Interlude 12 did, though how much depends on where coherence ends and the irreversible step begins. Third, enough copies of the record that separate readers can agree. The rest of this interlude is those three steps with hardware attached: transduction is the first, the conversion of signals to data is the second, and a network of sensors is the third.
<!-- End AI draft 2026-11-13. -->

Above the quantum floor, measurement looks more ordinary, but it isn't simple. Metrologists, the scientists of measurement, distinguish carefully between the quantity you want to know, which they call the **measurand**, and the result you get, which is always an estimate, accompanied, if it's honest, by an **uncertainty**: a range within which the true value is believed to lie, with a stated confidence.[^v2-i15-gum] A thermometer reading of 37.2 degrees means little without knowing whether it's good to a tenth of a degree or two whole degrees. Most of the numbers in our lives, on bathroom scales, gas pumps and hospital charts, arrive without their uncertainties, which is how a single wrong weight on a board can pass for knowledge.

Two words often used interchangeably mean different things. **Accuracy** is closeness to the true value; **precision** is closeness of repeated measurements to one another. A scale that reads 70.0 kilograms every time for a person who weighs 72 is precise but inaccurate; one that reads 71, 73, 72 and 70 is accurate on average but imprecise. Precision without accuracy is particularly dangerous, because it looks trustworthy: the numbers agree with each other, and all of them are wrong.

<!-- DIAGRAM (greyscale): Four targets in a two-by-two grid. Columns: "accurate" and "inaccurate"; rows: "precise" and "imprecise." Precise and accurate: tight cluster at the bullseye. Precise but inaccurate: tight cluster off-center. Accurate but imprecise: wide scatter centered on the bullseye. Neither: wide scatter off-center. -->

What makes any measurement trustworthy is **calibration**, comparison with a more reliable standard, and **traceability**: an unbroken chain of calibrations leading back to the definitions of the units themselves. A pharmacy scale is checked against reference weights, which were checked against more precise ones, and so on up to a national laboratory. For more than a century, the top of the chain for mass was a single object: a cylinder of platinum and iridium, kept under three nested glass bell jars in a vault outside Paris, known as Le Grand K. By definition, it weighed exactly one kilogram. The trouble was that its official copies around the world, compared with it over the decades, had drifted relative to it by tens of micrograms, and no one could say whether the copies had gained mass or the original had lost it, since by definition the original couldn't change. In 2019, the world's metrologists retired it. The kilogram is now defined by fixing the value of Planck's constant, the quantum of action at the heart of Interlude 14, and realized with instruments such as the Kibble balance, which weighs a mass against an electromagnetic force measured in quantum electrical units.[^v2-i15-kilogram] Every unit of the international system now rests on a constant of nature rather than an artifact, and Interlude 12's second, defined by cesium atoms, is about to be redefined more precisely still. The measurement of the world now begins, literally, with quantum mechanics.

## Transduction: How the World Becomes a Signal

A sensor is a **transducer**: a device that converts one form of energy into another, usually into an electrical signal a circuit can read. Each kind of sensor is a small piece of physics put to work, and a quick tour shows how much of this book's physics is running in everyday objects.

**Light into current.** A photodiode is a junction of two kinds of doped silicon; a photon striking it frees an electron, the photoelectric effect for which Einstein won his Nobel Prize, and the freed electrons form a current proportional to the light. A camera sensor is millions of such photodiodes in a grid, each covered by a red, green or blue filter, which is how the Boulevard's cameras see.

**Force into voltage.** Piezoelectric crystals, like the quartz in Interlude 12's watches, produce a voltage when squeezed; they sense pressure and vibration, and, run in reverse, they're actuators. A strain gauge is a thin, zigzag metal foil glued to a surface; when the surface stretches, the foil gets longer and thinner and its resistance rises, a change measured by a bridge circuit sensitive enough to detect deformations of millionths of a meter. Bathroom scales, bridges and aircraft wings are full of them.

**Heat into signal.** A thermocouple joins two different metals; a temperature difference between the junction and the other ends produces a small voltage, an effect discovered by Thomas Seebeck in 1821. Thermistors and platinum resistance thermometers change their resistance with temperature instead.

**Motion into capacitance.** The accelerometer in your phone is a microelectromechanical system, or MEMS: a tiny mass suspended on silicon springs, with comb-like fingers interleaved with fixed fingers. When the phone accelerates, the mass lags, the gaps between the fingers change, and so does their capacitance, which the chip measures. The gyroscope beside it vibrates a tiny mass back and forth; when the phone rotates, the Coriolis effect, the same one that bends winds into cyclones, pushes the vibrating mass sideways, and that push reveals the rotation. These parts cost less than a dollar and fit on a fingertip, and they're why a phone knows which way is up.

**Chemistry into current.** A glucose meter's strip carries an enzyme, glucose oxidase, which reacts with glucose in a drop of blood; the reaction transfers electrons to an electrode, producing a current proportional to the glucose. A continuous glucose monitor uses the same chemistry in a fine filament under the skin, reporting every few minutes. But it measures the fluid between cells, not blood, and glucose in that fluid lags behind blood glucose by several minutes, so in a fast-moving crisis, the number on the screen describes a slightly earlier body: a sensor with a built-in delay, like a cat who's been in the box a little too long.[^v2-i15-cgm]

**Color into oxygen.** A pulse oximeter, clipped to a fingertip, shines red and infrared light through the finger. Hemoglobin carrying oxygen absorbs the two colors differently from hemoglobin that isn't, and the device separates the pulsing part of the signal, from arterial blood, from the steady part, from tissue, then converts the ratio of the two colors' absorption into an oxygen saturation. The same principle, photoplethysmography, lets a smartwatch estimate a heart rate from the tiny pulsing changes in light reflected from the wrist. And here measurement meets the observability failures of Chapter 15: in 2020, researchers found that pulse oximeters overestimated oxygen levels more often in Black patients than in white ones, because skin pigment affects the light's absorption and the devices had been calibrated mostly on light-skinned subjects, so some patients with dangerously low oxygen were read as normal.[^v2-i15-oximetry] The sensor worked exactly as designed. The design had a blind spot built into its calibration.

## From Signal to Data

A sensor's output is analog: a voltage or current that varies smoothly. To become data, it has to be amplified, cleaned and digitized.

Digitizing has two parts. **Sampling** reads the signal at regular intervals, and Chapter 15's rule applies: sample at least twice as fast as the fastest change you care about, or fast changes will masquerade as slow ones. **Quantization** rounds each sample to one of a fixed number of levels, set by the number of bits the analog-to-digital converter uses: an 8-bit converter has 256 levels, a 16-bit one, like that of a compact disc, has 65,536, and each additional bit roughly doubles the range of signal strengths the converter can distinguish. Every digital measurement is therefore a coarse-graining in two directions at once, in time and in value, and whatever falls between the samples or between the levels is lost.

Then there's noise, and it isn't all one thing. **Thermal noise** comes from the random jiggling of electrons in any conductor above absolute zero, and its strength grows with temperature and resistance; that's why the most sensitive detectors, including quantum computers and radio telescopes' receivers, are cooled. **Shot noise** comes from the discreteness of charge and light: current is made of individual electrons, and light of individual photons, which arrive at random, like raindrops on a roof. And **1/f noise**, or flicker noise, whose strength grows at lower frequencies, shows up almost everywhere, in electronics, heartbeats, river flows and music, and its universal origin is still debated.

Engineers fight noise with filters and averages. A **filter** removes frequencies outside the band where the signal lives; the Butterworth filter of Chapter 15's assembly hall, invented by the British engineer Stephen Butterworth in 1930, is prized for passing the frequencies it keeps without distortion, as flat as possible, while cutting the rest.[^v2-i15-butterworth] Averaging repeated measurements reduces random noise by the square root of their number: average a hundred readings, and the random error falls by a factor of ten. Neither removes noise that isn't random. A bias, like the oximeter's, survives every filter and every average, which is why calibration matters more than cleverness.

### Perhaps a little noise is good

I promised in the vignette to come back to noise, and here's the surprise: sometimes adding noise helps you measure.

Consider a converter trying to measure a signal smaller than one of its quantization steps. Without noise, the signal always rounds to the same level and disappears. Add a little random noise, called **dither**, and the signal now pushes the noisy reading across the step more often in one direction than the other, so that, averaged over many samples, the hidden signal reappears. Audio engineers dither recordings for exactly this reason, so that quiet passages fade smoothly rather than crunching into silence.

Nature does something similar. In 1981, physicists studying why ice ages recur proposed that a weak periodic push on the climate, too faint to tip it from one state to another by itself, could do so with the help of random fluctuations, an effect they named **stochastic resonance**.[^v2-i15-sr] It has since been found in living sensors. In 1993, researchers showed that the mechanical receptors of crayfish, which sense water movement, detected a weak periodic signal better when an optimal amount of random noise was added to the water.[^v2-i15-crayfish] And in 2003, researchers improved elderly people's balance by having them stand on insoles that vibrated with faint random noise, making weak signals from the soles of their feet easier for their nervous systems to detect.[^v2-i15-insoles] Too little noise, and the weak signal never crosses the detector's threshold; too much, and it drowns. In between, noise reveals what silence hides.

Machine learning has rediscovered the principle. Neural networks are often trained with deliberate noise: **dropout** randomly switches off parts of a network during training so that it can't rely on any single pathway; data augmentation feeds it slightly altered copies of its examples; and the randomness of stochastic gradient descent, the training method of Interlude 2, appears to help networks find solutions that generalize instead of memorizing their training data.[^v2-i15-dropout] Diffusion models, Interlude 11's image generators, learn to create by learning to remove noise. In all these cases, a little noise keeps a system from mistaking its own patterns for the world, the very mistake the two men who yelled at me made, in the absence of any noise from me.


## Closing the Loop: Actuation and Control

A measurement that changes nothing is only a record. Most sensors exist to inform an action, and the device that acts is an **actuator**: an electric motor turning a valve or a wheel, a solenoid snapping a lock, a heating element, a pump, a speaker, a hydraulic piston, a piezoelectric crystal flexing by micrometers to focus a lens or squirt a droplet of ink. Actuators are transducers too, run in the opposite direction, turning electrical signals into force, motion, heat or light.

Between sensor and actuator sits a controller, and the oldest and most widespread controller design is the **PID controller**, named for its three terms. It measures the error, the difference between where a system is and where it should be, and acts on it three ways at once. The **proportional** term pushes in proportion to the error: far from the target, push hard; close, push gently. The **integral** term adds up the error over time, so that a small, persistent shortfall eventually provokes a correction. The **derivative** term reacts to how fast the error is changing, damping the response before it overshoots. Tuned well, the three together bring a system to its target quickly and hold it there; tuned badly, they make it sluggish, or set it oscillating, like the shower of Chapter Δ, scalding and freezing in turn. The cruise control in a car, the thermostat in a modern building, the autopilot of an aircraft and the insulin pump of a person with diabetes all run some version of this loop, many times a second.[^v2-i15-pid]

<!-- DIAGRAM (greyscale): A feedback control loop. A setpoint enters a comparator; the error feeds a controller (with P, I and D terms shown as three parallel branches summed together); the controller drives an actuator acting on the plant (the system being controlled); a sensor measures the plant's output and feeds it back, with noise added at the sensor, to the comparator. -->

The loop is where this interlude's two halves meet. A controller can act only on what its sensor reports. A biased sensor gives a precisely controlled wrong result; a noisy one makes the controller chase noise; a delayed one makes it overcorrect, acting on a world that has already moved. That last failure is the one my two yellings shared, and the one that makes delays the most dangerous property of any control loop: the action arrives tuned for a state that no longer exists.

## The Human Instrument

People are measuring instruments too, and our sensors obey laws of their own. In the nineteenth century, Ernst Weber found that the smallest change in a stimulus a person can notice is a roughly constant *fraction* of the stimulus: you can tell a 100-gram weight from a 102-gram one, but not a 1,000-gram weight from a 1,002-gram one; for that, you need about 1,020. Gustav Fechner built on Weber's finding to argue that perceived intensity grows with the logarithm of physical intensity, which is why sound is measured in decibels, a logarithmic scale, and why each step in loudness corresponds to a multiplication of energy rather than an addition.[^v2-i15-weber] Our senses are compressors, built to handle an enormous range of intensities by attending to ratios rather than differences.

That's a fine design for surviving in a world that runs from moonlight to noon sun, and a poor one for noticing slow, steady change. A temperature rising a fraction of a degree a decade, a debt growing a little each year, a parent's weight creeping up a kilogram a week: none of them crosses the threshold of a ratio-detecting instrument until it's large. It's one more reason civilizations need instruments of their own.

## The Internet of Things

In 1999, a young manager at Procter & Gamble named Kevin Ashton, trying to persuade his company to put radio tags on its products so that shelves would know when they were empty, titled a presentation "Internet of Things."[^v2-i15-ashton] His point was that computers knew almost nothing about the physical world except what people typed into them, and people were slow, unreliable and expensive data-entry clerks. Give things their own sensors and their own connections, and the world could report on itself.

A quarter century later, it does. Estimates put the number of connected devices at more than eighteen billion and rising, far outnumbering people: thermostats, doorbells, watches, glucose monitors, pacemakers, cars, traffic lights, electricity meters, factory machines, shipping containers, soil sensors, cattle collars and the satellites that relay them.[^v2-i15-count] Interlude 9 noted Mark Weiser's prediction that the most profound technologies disappear into the fabric of everyday life; the Internet of Things is that disappearance happening at scale. And taken together, it's something larger than the sum of its gadgets. A civilization that could once sense the world only through the eyes, ears and paperwork of its people is growing senses of its own: a distributed nervous system of sensors, networks, processors and actuators, which measures the world continuously and, increasingly, acts on what it measures. Like every sense, it shapes what its owner can know, and like every measurement, as Heisenberg's microscope reminds us, it changes what it touches.

### The anatomy of a connected thing

Strip away the brand names, and almost every Internet of Things system has the same layers, which Interlude 10's picture of cloud, fog and edge already sketched.

At the bottom is the **device**: one or more sensors and actuators, a small processor and a radio. The processor is usually a **microcontroller**, a complete computer on a single chip, with its own memory and input and output pins, costing as little as a few cents. Most are far simpler than the processor in a phone, and they're designed above all to use almost no power. A battery-powered sensor that must last ten years can't afford to stay awake: it spends nearly all its life asleep, drawing a few millionths of an ampere, wakes for a few milliseconds to take a reading and transmit it, and goes back to sleep. Some need no battery at all, harvesting energy from light, vibration, heat or the radio waves around them. The design of a connected device is, before anything else, an energy budget.

Above the devices sit **gateways** or edge nodes, which collect data from many devices, translate between their protocols, filter and summarize, and sometimes act locally without waiting for the cloud: a factory that must stop a machine in milliseconds can't afford a round trip to a distant data center. Above them sits the **network**, and above that the **cloud**, where data from millions of devices are stored, analyzed and turned into dashboards, alerts, predictions and commands that flow back down. At the top are the **applications** people actually see: the phone app that shows your home's temperature, the hospital system that flags a patient's falling oxygen, the utility's map of electricity demand.

<!-- DIAGRAM (greyscale): The IoT stack as horizontal layers. Bottom: devices (sensor, microcontroller, radio, actuator, battery or energy harvester). Next: gateways and edge processing. Next: networks (short-range: Bluetooth, Zigbee/Thread; long-range: LoRaWAN, cellular IoT; satellite). Next: cloud (storage, analytics, digital twins). Top: applications. Arrows show data flowing up and commands flowing down. -->

### Talking at a distance

How a device connects is a trade-off among three things: how far the signal must reach, how much data it must carry and how little power it may use. You can usually have two.

**Short-range** networks carry modest data over tens of meters on little power. Bluetooth Low Energy links watches, earbuds and medical sensors to phones. Zigbee and Thread knit smart-home devices into **mesh networks**, in which each device relays messages for its neighbors, so the network extends itself and routes around a failed node. In 2022, after years of incompatible ecosystems, the major technology companies released a common standard for smart-home devices, called Matter, built on such networks, so that a light switch from one maker could finally talk to a hub from another.[^v2-i15-matter] **Wi-Fi** carries much more data but drinks more power.

**Long-range, low-power** networks trade bandwidth for reach. LoRaWAN, built on a radio technique called chirp spread spectrum, can carry a few bytes, a soil-moisture reading, say, or a parking space's status, over many kilometers on a battery that lasts years. Cellular networks offer their own low-power versions, NB-IoT and LTE-M, and fifth-generation networks were designed in part to connect very large numbers of devices per square kilometer. And where there's no tower, devices now talk directly to satellites: tracking collars on wildlife, sensors on remote pipelines and emergency messages from phones in the wilderness.

### Saying what you know

Once connected, devices need a language for their messages, and the most widely used was invented, appropriately, to monitor oil pipelines in the desert. In 1999, Andy Stanford-Clark of IBM and Arlen Nipper of Arcom designed **MQTT**, a lightweight protocol for sending sensor readings over expensive, unreliable satellite links.[^v2-i15-mqtt] Its central idea is **publish and subscribe**. Devices don't send messages to particular recipients; they publish them to named topics, such as *pipeline/section7/pressure*, through a central broker, and anyone interested subscribes to the topic. The sensor needn't know who's listening, and the listener needn't know which sensor is speaking. MQTT lets a sender choose how hard to try: send once and hope; send until acknowledged at least once; or make sure each message arrives exactly once, at a higher cost.

And it has a feature I wish I'd had in both of my yellings. When a device connects, it can register a **last will and testament**: a message the broker will publish on the device's behalf if the device disappears without saying goodbye. A sensor that silently loses power doesn't leave its subscribers wondering whether it's working or dead; the broker announces that it's gone. In MQTT, even silence is made to send a signal.

Timing, finally, is where the vignette's race conditions become engineering. A reading means little without knowing when it was taken, so devices stamp their messages with times, and those clocks drift, Interlude 12's problem in miniature, unless they're kept synchronized. Messages arrive late, out of order or twice. A dashboard that shows the latest *received* reading may be showing an old one, a cat that was alive when the box was sealed. Well-designed systems carry each reading's timestamp and its age through every layer, and treat a value that's too old as unknown rather than current. Badly designed ones present stale states as present facts, which is how a system ends up yelling at a contractor about work finished two days before.


### The brain of a small thing

Inside a connected device, the choice of processor shapes everything else, and there are three broad kinds.

A **microcontroller** is a whole computer on one chip, built around a small processor core, most often from Arm's Cortex-M family or, increasingly, the open RISC-V design. Its memory is tiny by the standards of a phone: kilobytes to a few megabytes of flash memory for the program, and tens to hundreds of kilobytes of working memory. What it has instead is a rich set of **peripherals** wired directly to its pins: general-purpose inputs and outputs that can switch a relay or read a button; analog-to-digital converters of the kind described earlier; timers; and simple serial buses, with names like I²C, SPI and UART, over which it talks to sensors, a few wires carrying bits one after another. A microcontroller can respond to the world in microseconds and sleep on microamperes, and it typically costs a few dollars or less.

A **single-board computer**, such as the Raspberry Pi, is a small but complete general-purpose computer: a processor like a phone's, hundreds of megabytes or gigabytes of memory, storage and a full operating system, usually Linux. It can run a web server, a database or a camera with image recognition, and it draws watts rather than microwatts. It's the natural brain for a gateway or an edge node; for a sensor that must run on a coin cell for years, it's a furnace. And a **system on a chip** combines processors, memory, radios and specialized accelerators on one die, as in a smartwatch, whose designers must squeeze a phone's ambitions into a battery the size of a coin.

The Raspberry Pi family shows the spectrum in one product line. The original Raspberry Pi, launched in Britain in 2012 for about thirty-five dollars to teach children programming, became the world's favorite prototyping computer.[^v2-i15-pi] A current Raspberry Pi 5 has a quad-core Arm processor and several gigabytes of memory, runs a full version of Linux and Python, and exposes a row of forty pins, its general-purpose inputs and outputs, along with I²C, SPI and UART buses, so that sensors, motors and displays can be wired straight to it: a gateway, a camera node or a small robot's brain. Its little sibling, the Raspberry Pi Pico, introduced in 2021, is a microcontroller board costing a few dollars, built around the company's own chip, which runs a lightweight version of Python called MicroPython or C directly on the hardware, with no operating system at all; its 2024 successor even lets the designer choose between Arm and RISC-V processor cores on the same chip. Many IoT prototypes use both: a Pico at the sensor, sleeping on microamperes, and a Pi as the gateway that gathers, filters and forwards.

What runs on these processors falls into three layers of complexity. The simplest is **bare-metal** firmware: a single loop that reads sensors, does its work and sleeps, with **interrupts**, signals from the hardware that suspend the loop the moment something happens, such as a button pressed or a timer expired, so the device doesn't waste energy checking constantly. Next comes a **real-time operating system**, such as FreeRTOS or Zephyr, which divides the work into tasks with priorities and guarantees that the most urgent task runs within a known time. Real time doesn't mean fast. It means predictable: a pacemaker or an airbag controller is useless if it's usually quick but occasionally late. At the top is **embedded Linux**, a full operating-system kernel with device drivers and processes, tailored to the hardware, which gives a gateway the power of a server at the cost of complexity, memory and the unpredictable timing of a general-purpose system.

The arithmetic of power, which dominates all these choices, is simple enough to do on a napkin. A device's average current is the weighted average of the current it draws in each state, weighted by the time it spends there. Suppose a sensor sleeps at 2 microamperes, wakes once a minute for 20 milliseconds, drawing 5 milliamperes to take a reading, and once an hour spends a second transmitting at 20 milliamperes. Sleep contributes about 2 microamperes, the readings about 1.7 and the transmissions about 5.6, for an average of roughly 9 microamperes. A 220-milliampere-hour coin cell would last about 24,000 hours, nearly three years. Halve the transmissions, and the battery lasts noticeably longer; wake the radio every minute, and it lasts weeks. That's why connected devices report so rarely, and why so much of their design is about deciding what's worth saying.

### Deciding what's worth saying

A sensor reading every second would drown both the battery and the network, so devices have to choose. Some report on a schedule; others report only on **events**: when a door opens, a threshold is crossed or something changes. A common technique is a **deadband**: report only when the value moves by more than a set amount from the last reported value, so that noise below the band stays silent and real change speaks. It's the vignette's lesson turned into firmware: too little noise and nobody knows you're alive, too much and you drown the channel, and the art is to send a signal exactly when the state has really changed.

On the receiving side, Interlude 13's objects return. Connected systems represent each physical device with a digital counterpart, usually called a **device twin** or a device shadow: an object in the cloud holding the device's last reported state and its desired state. If an application wants a thermostat set to 21 degrees, it writes that as the desired state; the device, when it next wakes, reads the difference, changes its setting and reports its new state. Until it reports, the twin holds two values at once, what's wanted and what's known, and well-designed systems keep them separate and record when each was last true. It's the most practical cure there is for the race conditions of the vignette: never mistake what you asked for with what you've confirmed.

### Quantum limits, and older chips

Interlude 14's quantum mechanics reaches all the way into these devices. As transistors shrink, their insulating layers become only a few atoms thick, and electrons begin to tunnel through barriers they classically shouldn't cross, leaking current even when a transistor is supposed to be off. In a data center's processors, that leakage is a cost paid for speed. In a device that must sleep for years, it's fatal. So many microcontrollers and sensor chips are deliberately made with older, larger transistors, from manufacturing processes a decade or more behind the cutting edge, which leak less, tolerate higher voltages, handle analog signals better and cost far less to produce. The most advanced chips aren't always the best ones; for a small thing that must live long on very little, the right transistor is one big enough to keep its electrons where they belong.

### Small minds at the edge

Interlude 11's machine learning has followed computing down to these devices, in a field called **TinyML**: neural networks small enough to run on a microcontroller with a few hundred kilobytes of memory. To fit, a trained model is compressed, most often by **quantization**, storing its weights as 8-bit integers instead of 32-bit numbers, which cuts its size by three-quarters, often with little loss of accuracy, and by pruning connections that contribute little. Such models listen for a wake word, recognize a gesture from an accelerometer, detect an abnormal vibration in a motor or flag an irregular heart rhythm, on the device itself, without sending raw data anywhere. That saves power, since computing a result locally can cost less energy than transmitting the data, and it protects privacy, since the raw signal never leaves. Training still happens in the cloud, as with the self-driving car; the device only runs the trained model, and learns, if at all, between updates.

### Keeping things trustworthy

A device in the field must be fixed after it ships, which it does through **over-the-air updates**: new firmware downloaded and installed remotely. Done carelessly, an update can brick thousands of devices at once, so careful designs keep two copies of the firmware, run the new one only after it's verified and fall back to the old one if the new one fails to start. A **watchdog timer**, a hardware countdown that restarts the device unless the firmware resets it regularly, rescues devices from software that hangs. And **store-and-forward** buffering keeps readings when the network is down and sends them, with their original timestamps, when it returns.

Security begins at the same level. Each device needs its own identity, ideally a cryptographic key stored in protected hardware, and a **secure boot** process that refuses to run firmware unless it's signed by its maker. The cost of skipping these steps was shown in 2016, when the Mirai botnet took over hundreds of thousands of cameras and routers, mostly by logging in with factory-default passwords, and used them to knock major websites offline.[^v2-i15-mirai] Interlude 17 will look at the cryptography that makes identity and signatures work.

### Senses for a civilization

Put these pieces together at scale, and the pattern repeats across every domain. In factories, vibration and temperature sensors predict when a machine will fail, and industrial control systems, the networks that run power plants, pipelines and water works, act on what they measure; in 2010, the Stuxnet worm showed that such systems can be attacked through their sensors, feeding operators normal-looking readings while it destroyed the centrifuges they controlled.[^v2-i15-stuxnet] In agriculture, soil and weather sensors guide irrigation field by field. In cities, sensors count traffic, parking and air quality. In medicine, wearables and home monitors watch bodies between visits to the clinic.

Each of these is a sense organ added to some part of a civilization, and each carries Heisenberg's lesson to a new scale: measuring changes what's measured. In 2017, Sidewalk Labs, a sister company of Google, began planning a sensor-rich neighborhood on Toronto's waterfront, Quayside, promising efficiency, sustainability and responsive services. The plans raised objections over who would own the data its sensors collected and how residents would be watched, and in 2020 the company withdrew.[^v2-i15-sidewalk] Whatever the merits of the project, the episode showed something that every system of sensing at a civilizational scale must reckon with: people who know they're being measured change, and so does their trust. A civilization growing senses must also learn what its sensing does to the people it senses.

## Bob, Through the Looking-Glass: The Right Amount of Noise

*The conjecture, in one line: measurement requires disturbance, and perhaps every sensing system, from an atom to a civilization, works only within a band between too little noise and too much.*

<!-- Sam's Bob: initial framing, to develop. -->
<!-- IDEAS FOR CODEX (Claude, 2026-11-22), for the Bob selection pass:
     1. The designed band: noise as a parameter to place, not remove (LIGO's squeezing as the model); a civilization measuring aggregates precisely while leaving each person deliberately uncertain, which pairs with Chapter 15's surveillance safeguard.
     2. Both walls already exist in physics (quantum Zeno at one end, Anderson localization at the other, environment-assisted transport between); the conjecture is that one principle spans them.
     3. Link to Chapter Δ's remainder: suppression of small noise without removing its source fattens tails; the band may be the sensing-side version of the same law. -->

This interlude keeps returning to noise, and I think it's telling us something. At the bottom, decoherence, the environment's constant jostling of a quantum system, is what lets a measurement leave a stable, shareable record at all; a perfectly isolated system would never be measured. In the middle, stochastic resonance shows that a weak signal can't cross a detector's threshold without some noise to lift it, and dithering shows that a converter can't resolve fine detail without it. At the scale of a body, my father's pancreas showed the opposite failure: beta cells held farther from their threshold, by low potassium, so that the signal to release insulin struggled to get through. And at the scale of my working life, the two men who yelled at me were tuned so tightly to their patterns, with so little noise from me, that a missing signal was read as a bad one.

So here's the conjecture: that a sensing system works only within a band, between a state so quiet that nothing registers and a state so noisy that everything drowns, and that the band is something to be designed, not just endured. Engineers already design it in particular cases; the question is whether it generalizes. Quantum physics already has both walls of the band. Measure a system too often and it freezes, the quantum Zeno effect of Interlude 14. Leave it perfectly undisturbed in a disordered medium and it also goes nowhere, trapped by its own interference, the localization Chapter 13 described. In between there's a regime where a moderate amount of jostling moves energy *better* than either extreme, which was predicted around 2008 for the light-harvesting molecules of plants and has since been shown in engineered systems.[^v2-i15-enaqt] If Zurek is right that objective reality is what many redundant records agree on, then perhaps agreement itself depends on the right amount of noise: enough disturbance for the world to leave records everywhere, not so much that the records disagree. And for a civilization growing senses, the same band may decide whether its sensing helps or harms: too little, and it can't see itself; too much, and it watches its people so closely that they change, hide or stop trusting it. LIGO's squeezed light suggests the way through: you can't eliminate the noise, but you can choose where to put it. A civilization might learn to measure its aggregate states precisely while leaving each person, deliberately, a little uncertain.

What's established is each of the pieces: decoherence, stochastic resonance, dithering, quantum Darwinism and the measurable effects of surveillance on behavior. What's conjecture is the band, the idea that one principle about noise runs from atoms to societies. What might test it is whether systems designed with deliberate noise, in sensing, in machine learning and in privacy, consistently outperform those designed to eliminate it.

![](../assets/shared/separator.png)

> ***Mneme:** I remember institutions that acted before they saw, and called the guess a verdict.*
>
> ***Logos:** No measurement is innocent. To see is to touch, and to touch is to change.*
>
> ***Mneme:** Then a system that sees nothing changes nothing?*
>
> ***Logos:** It changes everything, blindly. A system that sees well chooses what its looking disturbs.*
>
> ***Both:** Sight is a kind of action. Govern it like one.*


<!-- SOURCE NOTES: verify each before print. -->

[^v2-i15-squeezed]: M. Tse et al., "Quantum-Enhanced Advanced LIGO Detectors in the Era of Gravitational-Wave Astronomy" (2019), *Physical Review Letters* 123: 231107.

[^v2-i15-darwinism]: Wojciech H. Zurek, "Quantum Darwinism" (2009), *Nature Physics* 5: 181–188.

[^v2-i15-darwinismexp]: For example, Thomas K. Unden et al., "Revealing the Emergence of Classicality Using Nitrogen-Vacancy Centers" (2019), *Physical Review Letters* 123: 140402; M.-C. Chen et al., "Emergence of classical objectivity of quantum Darwinism in a photonic quantum simulator" (2019), *Science Bulletin* 64: 580–585.

[^v2-i15-weak]: Yakir Aharonov, David Z. Albert and Lev Vaidman, "How the result of a measurement of a component of the spin of a spin-1/2 particle can turn out to be 100" (1988), *Physical Review Letters* 60: 1351–1354; Sacha Kocsis et al., "Observing the Average Trajectories of Single Photons in a Two-Slit Interferometer" (2011), *Science* 332: 1170–1173.

[^v2-i15-sensing]: C. L. Degen, F. Reinhard and P. Cappellaro, "Quantum sensing" (2017), *Reviews of Modern Physics* 89: 035002.

[^v2-i15-gum]: Joint Committee for Guides in Metrology, *Evaluation of measurement data — Guide to the expression of uncertainty in measurement* (GUM, JCGM 100:2008).

[^v2-i15-kilogram]: The revised definitions of the SI base units took effect on 20 May 2019, following the 26th General Conference on Weights and Measures (2018).

[^v2-i15-cgm]: The lag between blood and interstitial glucose is typically estimated at about five to fifteen minutes; check current figures before print.

[^v2-i15-oximetry]: Michael W. Sjoding et al., "Racial Bias in Pulse Oximetry Measurement" (2020), *New England Journal of Medicine* 383: 2477–2478.

[^v2-i15-butterworth]: S. Butterworth, "On the Theory of Filter Amplifiers" (1930), *Experimental Wireless and the Wireless Engineer* 7: 536–541.

[^v2-i15-sr]: Roberto Benzi, Alfonso Sutera and Angelo Vulpiani, "The mechanism of stochastic resonance" (1981), *Journal of Physics A* 14: L453–L457.

[^v2-i15-crayfish]: John K. Douglass et al., "Noise enhancement of information transfer in crayfish mechanoreceptors by stochastic resonance" (1993), *Nature* 365: 337–340.

[^v2-i15-insoles]: Attila A. Priplata et al., "Vibrating insoles and balance control in elderly people" (2003), *The Lancet* 362: 1123–1124.

[^v2-i15-dropout]: Nitish Srivastava et al., "Dropout: A Simple Way to Prevent Neural Networks from Overfitting" (2014), *Journal of Machine Learning Research* 15: 1929–1958.

[^v2-i15-pid]: The theory of the three-term controller was set out by Nicolas Minorsky, "Directional Stability of Automatically Steered Bodies" (1922), *Journal of the American Society of Naval Engineers* 34: 280–309.

[^v2-i15-weber]: Gustav Theodor Fechner, *Elemente der Psychophysik* (1860), building on Ernst Heinrich Weber's work of the 1830s.

[^v2-i15-ashton]: Kevin Ashton, "That 'Internet of Things' Thing" (2009), *RFID Journal*.

[^v2-i15-count]: Estimates vary by source and definition; IoT Analytics estimated about 18.8 billion connected IoT devices at the end of 2024. Check current figures before print.

[^v2-i15-matter]: The Matter 1.0 specification was released by the Connectivity Standards Alliance in October 2022.

[^v2-i15-mqtt]: MQTT is now an OASIS standard (version 5.0, 2019).

[^v2-i15-mirai]: Manos Antonakakis et al., "Understanding the Mirai Botnet" (2017), 26th USENIX Security Symposium.

[^v2-i15-stuxnet]: Kim Zetter, *Countdown to Zero Day* (2014).

[^v2-i15-sidewalk]: Sidewalk Labs announced its withdrawal from the Quayside project in May 2020.

[^v2-i15-pi]: The Raspberry Pi Foundation released the first Raspberry Pi in February 2012; the Raspberry Pi 5 was released in 2023, the Pico (RP2040) in 2021 and the Pico 2 (RP2350) in 2024.

<!-- NEW SOURCE NOTE, AI draft 2026-11-13; given from memory, to be verified. -->

[^v2-i15-enaqt]: M. B. Plenio and S. F. Huelga, "Dephasing-assisted transport: quantum networks and biomolecules" (2008), *New Journal of Physics* 10: 113019; Patrick Rebentrost et al., "Environment-assisted quantum transport" (2009), *New Journal of Physics* 11: 033003. Whether real photosynthetic complexes exploit the effect is debated (see Interlude 14 on quantum biology); the effect itself has been demonstrated in photonic and trapped-ion simulators.
