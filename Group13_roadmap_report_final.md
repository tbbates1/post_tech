# Technology roadmap 2026–2036 for the open modular robotic sorting line: recommendation to the Executive Board

## 1 Summary and the decision we ask for

### Where are we now?

Swiss Post's parcel centres sort with conveyors and proven AI singulation. Only about 60% of critical parts can be replaced without replacing major parts of the installation (own estimate), and parcels the machines cannot process are still sorted by hand. The three national parcel centres will be renovated over the next 10 to 15 years, starting with Härkingen from 2030, so results from the 2028 pilot can feed into the renovation tenders.

### Where do we want to go?

By 2028, the pilot should show 30% fewer misroutes for customers and 20% more parcels per hour at peak, at a lower cost per correctly sorted parcel (H2). From the 2029 rollout, each parcel should use at most 90% as much energy as today (FR-2), and employees affected by automation should be offered a redeployment assessment and training beforehand (FR-4).

### How can we get there?

Through R&D projects, we will evaluate and release three technologies, beginning with the most mature:

- the modular line: pilot 2027–28, rollout from 2029

- the open plug-in standard in one centre: about 2031

- AI picking cells on that standard: decision in 2032

The roadmap ends with the decision whether to build or buy the control system for these new lines around 2036. Along the way, Swiss Post builds the in-house maintenance and interface know-how it needs to run the line and to judge AI picking before investing in it.

### The decision we ask for

At ◆1 (2027), incorporating the quotes from the suppliers into this plan, we ask the Executive Board to approve the P1 pilot; the initial agreements with the start-up Omnimod, to develop the open plug-in standard (P2), and with the Karlsruhe Institute of Technology (KIT), to research self-controlling modules for the future control system; and the plan and funding for P3's robotic testing.

## 2 Why, what and how

### 2.1 Why: drivers, strategy, needs

Our PESTEL analysis shows that letters have fallen by about a third in ten years [1], while competitors such as DHL invest heavily in automation [2]. Swiss Post plans about CHF 1.5 billion for parcel processing by 2030 [3]. Job fears and data protection are the main risks, so we automate the parcel centres step by step and scale only once a solution is proven. The robotic line deepens the existing parcel service for private and business customers; it does not open a new one. Our value hypothesis H2 states the need: more sorting capacity and fewer misroutes, manual investigations and rework.

Our Want, Find, Get & Manage analysis sets the strategy. We buy what is mature: label readers, sorters and conveyor modules. Interroll builds the drives, and we set the energy target. We develop the connector standard in collaboration with Omnimod. We build only the link to our own parcel management system ourselves, because that is where our knowledge is strongest.

### 2.2 What: form, functions, performance

We propose a modular sorting line that reads labels, sorts parcels, diverts unreadable ones and lets technicians swap modules one by one. Our PRD and FSD set four targets: every critical unit replaceable, checked with a timed swap test; at most 90% of today's electricity per correctly sorted parcel; misroutes at most 70% of today; and every affected employee trained and assessed for redeployment before rollout. The pilot also tests whether capacity rises by 20% at peak times, which is still an assumption.

### 2.3 How: solutions, capabilities, resources

Today only about 60% of critical parts can be swapped, by our own estimate. Our technology search field points to plug-in motors, sensors and load-controlled drives, which are mature, and to standard control interfaces, which are still developing. Hardware follows stage-gate with a safe prototype and a four-week pilot; software improves in short agile cycles.

Since we do not develop robots ourselves, we work with three partners of different maturity. We buy Interroll's modules for the pilot line. We sign a joint development agreement with the start-up Omnimod for the plug-in standard. We fund research at KIT on sorters that keep running when one module fails, to build our own know-how. We dropped the US supplier ATR because its maturity was too close to the other candidates. We keep sort plans and settings secret and publish the connector specification, so nobody else can patent it. Our patent search is a first check, not a legal opinion.

### 2.4 Strategic goals

Commercially, the first converted line sorts at a lower cost per correctly sorted parcel by 2029. For the offering, our own technicians repair the line with parts from two suppliers in one centre by about 2031. For technology, we decide on adaptive picking in 2032 from our own measurements, and on building or buying the control system around 2036.

## 3 Technology roadmap 2026–2036

### 3.1 How it hangs together

The roadmap strengthens Swiss Post’s existing parcel-delivery service. Rising parcel demand and peak loads create a need for reliable sorting capacity. Manual exceptions, misroutes and downtime increase operating costs. The robotic line addresses these needs within the existing market, by reducing the cost per correctly sorted parcel and progressively bringing maintenance skills in-house.

The 2026 baseline combines automated sorting with staff intervention for exceptions and approximately 60% component interchangeability. Swiss Post contributes operating experience and its parcel-management system, while suppliers provide robotic hardware. The remaining research uncertainties concern resilience under decentralised control and the ability of picking models to learn difficult parcels from staff demonstrations.

Three projects (P1, P2 and P3) deliver successive releases. P1 delivers Release 1 in 2029: a modular sorting line using established AI singulation, vision and load-controlled drives. Its pilot targets include 20% higher peak throughput, 30% fewer misroutes and electricity per correctly sorted parcel of at most 90% of the validated baseline. P2 delivers Release 2 around 2031: an open plug-in standard that supports module replacement, supplier interchangeability and maintenance by Swiss Post technicians. At ●7, this standard operates in one sorting centre together with the pilot picking cell of P3. This enables integrated testing of adaptive picking. P3 delivers Release 3 in 2032 only if key decision ◆8 is approved.

Research precedes the technology commitments it supports. KIT’s planned 2029 result tests whether a simulated sorter continues operating with one module down, informing later control development. A planned ETH collaboration investigates learning from staff demonstrations. Both require subsequent operational validation. Before each release, staff training, safe module-swap procedures and supplier take-back arrangements must be ready. Each release therefore connects a market need with enabling technology and an intended business benefit. Hub-to-hub trucks remain a parked option, reviewed when driverless regulation and a viable partner pilot justify reconsideration.

### 3.2 Milestones and key decisions

Milestones (●) demonstrate capabilities required for further development; key decisions (◆) determine investment, partnership continuation or implementation direction. Both follow one chronological numbering sequence. Parcel-centre engineering and maintenance owns ●2, ◆4, ●5, ●6 and ●7; the Executive Board takes ◆1, ◆3, ◆8 and ◆9. The following criteria and responses govern progression:

![](figure_3-1_roadmap.png)

*Figure 3.1 Technology roadmap 2026–2036.*

◆1 — 2027: investment and partnership approval. Agreed scope, funding, responsibilities and acceptance criteria permit approval of the P1 pilot, the Omnimod and KIT agreements, and P3’s test set and bench test. This starts coordinated development; unresolved conditions require revision before commitment.

●2 — 2028: P1 pilot passed. Testing demonstrates the throughput, misroute and energy targets, availability at least as high as today, safe operation and replaceability of critical units. This provides evidence for ◆3; failure requires correction and re-testing.

◆3 — 2028: rollout investment and go/no-go. A successful pilot, viable life-cycle business case and operational readiness support staged rollout towards Release 1 in 2029. The Board approves rollout, requires re-testing or stops.

◆4 — 2028: Omnimod partnership continuation. A successful prototype module swap at the year-one gate supports continued joint development. Failure triggers exit from the collaboration and reassessment of alternatives.

●5 — 2029: P3 bench test passed. At least one of two suppliers meets the agreed criteria on Swiss Post’s representative parcel test set. This enables pilot-cell selection; failure requires revision or stopping progression to the pilot.

●6 — 2029: KIT resilience demonstrated in simulation. Continued sorting with one module down supports further decentralised-control development. Failure requires redesign or retention of established control.

●7 — around 2031: P2–P3 integration demonstrated. The plug-in standard operates in one centre with P3’s pilot cell and meets agreed interface and module-swap criteria. This validates Release 2 and enables integrated picking trials; failure delays acceptance and subsequent scaling.

◆8 — 2032: adaptive-picking investment and go/no-go. Demonstrated picking performance, machinery certification and a viable business case determine whether to scale Release 3, extend the pilot or stop and retain AI singulation. Adaptive picking becomes a Key technology only when the evidence supports scaling.

◆9 — around 2036: make-or-buy control decision. Proven performance, internal capability, life-cycle cost and supplier dependence determine whether to build or buy the control system. Insufficient evidence defers the decision.

## 4 R&D projects

Three R&D projects build the open modular robotic sorting line in steps (Figure 4.1). P1 makes the line modular, P2 opens it to any supplier's modules through a plug-in standard, and P3 adds AI picking cells for the parcels that still need a person. The P1 pilot (2028) and P3's bench test (2029) report before Härkingen is renovated from 2030 [4][5].

### 4.1 P1 Modular sorting line (2027–29)

The operating profit of Logistics Services has fallen about 40% since 2021 [6], so it is more important to minimise downtime by speeding up repairs. Today's lines have many components that need constant maintenance; in one study, maintenance and downtime made up 74% of a material handling system's life-cycle cost [7]. In a modular line, single components are replaced, so repairs are shorter, and our own technicians can do more of them instead of calling in the supplier. Over the line's life of up to 15 years [6], we can upgrade it part by part with more efficient technology.

We buy technology at TRL 9 that is already widely sold, so we get both modularity and better components. Interroll's plug-in conveyor modules, on sale since 2014 [8], only run the sections that carry a parcel and use up to 50% less energy than central drives, according to Interroll [9]. The line also takes AI singulation, robot arms that place parcels on the sorter one at a time, and AI vision identification (TRL 7), cameras that read damaged labels to cut misroutes, which the pilot tests.

Our targets for the 4-week pilot (●2, 2028), compared with the same line measured before conversion:

- at least 10% less energy and 30% fewer misroutes per correctly sorted parcel;

- 20% more parcels per hour in a peak run;

- every critical part swapped by our technicians within 15 minutes;

- machine availability at least as high as today, and safe operation.

![](figure_4-1_rd_projects.png)

*Figure 4.1 The three R&D projects. A release is a result running in our centres. ◆1 (2027) is the decision we ask for now and funds the solid bars; dashed bars follow only if the gate before them is passed. Numbers as in the roadmap (section 3).*

At ◆3 (2028), the Executive Board decides on these results: roll out to other lines, re-test, or stop. Before rollout, everyone whose work changes is offered a redeployment assessment and training.

For scale: converting a building into a regional parcel centre cost about CHF 15 million in 2022 [10]. If a new line costs the same (assumption), paying it off over 15 years costs about CHF 1.6 million a year, roughly the cost of 15 full-time staff (own calculation, note a). The line has to save at least that much in staff hours, misroutes, energy and repairs. Release 1 (from 2029) is the first converted line, repaired by our own technicians.

### 4.2 P2 Open plug-in standard (2027–36)

Interroll's plug-and-play swaps work only on its own platform [9], and we found no open standard for conveyor modules. P2 builds one, so our technicians swap a motor, sensor or control unit from any supplier within 15 minutes. We develop the connector with the Norwegian start-up Omnimod, whose first installation went live in 2024 (TRL 8) [11], under a joint development agreement of about three years. KIT researches self-controlling modules (TRL about 4) under a research contract; in its simulation, a sorter of 49 modules loses only 3.5% of its throughput when one module fails [12]. ◆4 (2028): if a prototype swap fails after one year, we exit and fall back on Interroll. ◆9 (about 2036): the Executive Board decides whether to build or buy the control system. P2 needs one of our engineers alongside KIT, about CHF 107,000 a year (own calculation, note a), and clear rights: Omnimod licenses its connector patents to every supplier that uses the standard, a patent attorney checks the specification, and we publish it once Omnimod agrees, so nobody else can patent it. Release 2 (about 2031): suppliers compete on every module, and repairs move in-house.

### 4.3 P3 Adaptive AI picking (2027–36)

Staff still "sort consignments by hand whenever they can't be processed by machine" [13], and about 500 temporary staff were hired for the 2023 peak [14]. An AI picking cell, a robot arm with a learned model, takes over one task: placing irregular parcels on the sorter. At TRL 6–7 it is still slower than AI singulation, about 1,400 against 1,800 parcels per hour (own estimates). Our robotics know-how is weak, so we buy: we bench-test cells from two suppliers, one of them Beumer, in a test setup with our own set of irregular parcels, pilot one cell and scale up only after ◆8. Research with an ETH lab is planned so that we can judge the suppliers. ●5 (2029): at least one cell places 90% of irregular parcels without a person at 1,800 parcels per hour (own targets). ●7 (about 2031): the pilot cell runs on P2's standard. ◆8 (2032): the Executive Board scales up, extends the pilot, or stops and keeps AI singulation. P3 needs a manual lane and remote help, because the models are not yet reliable alone [15]; a third-party safety assessment, which the EU Machinery Regulation requires from 20 January 2027 where safety functions rely on self-learning software [16]; a patent attorney's check of the second supplier's cell against Beumer's granted patent on learned picking, with a licence or indemnity in the contract [17]; and the same training offer as in P1. Release 3 (from 2032, if ◆8 approves): peaks with fewer temporary staff and fewer heavy lifts (to be tested).

## 5 Conclusion and recommendations

### 5.1 Conclusion

Swiss Post will renovate its three national parcel centres over the next 10 to 15 years, starting with Härkingen from 2030, yet today only about 60% of critical parts can be replaced without replacing major parts of the installation. Our roadmap adds technology in order of maturity: we buy a proven modular line (P1), develop an open plug-in standard with Omnimod (P2) and test AI picking before we invest in it (P3). Each step ends at a milestone or key decision, so the Executive Board can continue, change or stop based on our own measurements. Along the way, our technicians learn to repair the line themselves, and employees affected by automation are offered a redeployment assessment and training before rollout.

### 5.2 Recommendations

We recommend that the Executive Board:

- approves ◆1 in 2027: the P1 pilot, the initial agreements with Omnimod and KIT, and the plan and funding for P3's robotic testing;

- rolls out the modular line at ◆3 (2028) only if the pilot meets its targets and affected employees have been offered a redeployment assessment and training;

- uses the pilot results in the renovation tenders, starting with Härkingen from 2030;

- publishes the connector specification once Omnimod agrees, so that suppliers compete on every module;

- decides on adaptive picking at ◆8 (2032) and on building or buying the control system at ◆9 (around 2036) from our own measurements.

## Sources

1. Swiss Post Ltd (2023). *Annual Report 2022.* Bern. Page used: 11.

2. DHL Group (2025). *DHL Group signs MoU with Boston Dynamics and accelerates cross-business automation strategy* [press release].

3. Swiss Post Ltd (2022). *Annual Report 2021.* Bern. Page used: 27.

4. Swiss Post (29.12.2025). *Mehr Pakete zu Weihnachten als letztes Jahr: Post dankt Pöstlerinnen und Pöstlern für riesigen Einsatz* [press release].

5. Gömleksiz, A., Post CH AG (21.09.2026). *Warum ein leistungsfähiges Paketnetz keine Selbstverständlichkeit ist.* Handelsverband.swiss.

6. Swiss Post Ltd (2026). *Annual Report 2025.* Bern. Pages used: 26, 120, 122, 142, 147.

7. Öner, K. B., Franssen, R., Kiesmüller, G. P., & van Houtum, G. J. (2007). *Life cycle costs measurement of complex systems manufactured by an engineer-to-order company.* BETA working paper 209, Eindhoven University of Technology.

8. Interroll (11.03.2025). *Interroll enters a new era in material handling with MCP PLAY* [press release].

9. Interroll. *MultiControl BI* [catalogue sheet, 10/2026] and *RollerDrive EC5000 for Unit Handling* [product page].

10. Swiss Post (26.08.2022). *Nur 15 Monate Bauphase: Die Post präsentiert ihr neues regionales Paketzentrum in Buchs (AG)* [press release].

11. Element Logic (31.10.2024). *Pilot Project with New Technology Exceeds Expectations.*

12. Fuß, B., Seibold, Z., & Furmans, K. (2016). Bestimmung der Leistungsverfügbarkeit eines modularen Sorters. *Logistics Journal: Proceedings.*

13. Swiss Post Ltd (2024). *Annual Report 2023.* Bern. Page used: 34.

14. Swiss Post (26.12.2023). *21,6 Millionen: So viele Pakete verteilte die Post zwischen Black Friday und Weihnachten* [press release].

15. Kahn, J. (08.07.2026). Nomagic's new AI lab headed by former Google DeepMind researcher claims success in early deployment of 'AI brain' for warehouse robots. *Fortune.*

16. Regulation (EU) 2023/1230 of 14 June 2023 on machinery. *Official Journal of the European Union,* L 165.

17. Beumer Group A/S (granted 17.12.2025). *Pick and place robot system, method, use and sorter system.* European patent EP 4126398 B1.

#### Notes

a. CHF 15 million [10] paid off over 15 years [6, p. 142] at 6.4%, Swiss Post's cost of capital for Logistics Services [6, p. 147]: annuity factor 0.106, so about CHF 1.6 million a year. The Group's average personnel cost per full-time post in 2025 was about CHF 107,000 (CHF 3,786 million ÷ 35,385 full-time equivalents [6, pp. 120, 122]), so CHF 1.6 million a year is roughly 15 full-time posts.
