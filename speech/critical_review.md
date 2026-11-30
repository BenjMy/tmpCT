# Critical scientific review (slide by slide, against the position)

Position: *Estrategias de conservación de la materia orgánica del suelo* (Científico Titular, CSIC; production systems, agronomy and water).
Verdicts: **KEEP**, **FIX** (content to correct), **MERGE/CUT** (suggestion only, nothing was removed), **CHECK** (Ben must verify a fact).
Written from the content of the slides and the references on them; I did not re-read the papers, so every number and attribution marked CHECK must be verified.

## 1. Overall assessment

**What the committee will see as strengths**
- A coherent chain: sampling (what), geophysics (where and when), models (what next). It is stated once in the outline and repeated.
- A real trajectory: PhD, MSCA PI in Padua, Berkeley, Belgium, then CSIC with PI/co-PI grants. Independence is credible (slides 26-29).
- Original angle for a "SOM conservation" position: geophysics and open sensing as a third measurement route, with a link to models (slides 13, 24, 71-73).
- Open science (catalogue, ResIPy/EMagPy, pyCATHY, pyTSEB, OhmPi, STAC).

**Weak points a jury will probe**
1. **The geophysics to SOC link is indirect.** Conductivity depends on water, clay, salinity, temperature and pore structure; SOC changes it little. The deck shows laboratory evidence (σ″ vs TOC in mixtures, kaolin-biochar) but no field demonstration of SOC quantification by geophysics. Say explicitly: geophysics constrains the *controls* of SOM (water, structure, activity, spatial variability) and guides sampling; it does not replace carbon analysis.
2. **Position fit.** The title is "conservation strategies". The deck is strong on *monitoring and measuring*; the *strategies* (management options that conserve SOM: biochar, tillage, irrigation, agroforestry) appear mainly in Line 1 and A3.1. Strengthen by naming the management levers and what decision each measurement supports.
3. **Timescale.** SOM changes slowly (years to decades). Time-lapse over hours to seasons (nutshell slide) does not by itself show SOM change. Link to long-term trials (La Poveda, >10 years) and observatories.
4. **Biology claims** (microbial activity from complex conductivity, self-potential as respiration proxy) rest on few lab/field studies; state them as hypotheses with a validation plan.
5. **Too many lines for five years.** Four lines plus two pillars looks broad. The plan slide helps; expect the question "what do you do first and what if funding fails?".
6. **Duplication and length.** 82 slides for 60 minutes. See cuts below.

## 2. Slide by slide

| # | Slide | Verdict | Comment and action |
|---|---|---|---|
| 1 | Title | KEEP | |
| 2 | Outline | KEEP | Good place to state the what/where-when/what-next chain. |
| 4 | Why SOM matters | FIX | The sentence is from the old deck, not a verbatim quote of Lal 2004 (now labelled so). Add one figure: global C pools (soil about 2500 Gt vs atmosphere about 800 Gt, CHECK values) from the paper you cite. |
| 5 | Three pillars | KEEP | |
| 6 | P1 traditional vs emergent | KEEP | Correct and standard (Lehmann and Kleber 2015). Avoid saying "humus does not exist"; say "is not a distinct stable pool". |
| 7 | P2 plants | KEEP | Priming is real but contested in magnitude; keep "can". |
| 8 | P3 deep carbon | CHECK | "About half of soil carbon is in the subsoil" depends on the depth definition (below 20 cm vs below 1 m). State the depth. |
| 9 | Three families | KEEP | |
| 10 | M1 | FIX | "Misses warming and stabilisation" is vague: say "cannot separate pools without fractionation". "No common protocol" is partly addressed by LUCAS and ISO methods: soften to "protocols differ between networks". |
| 11 | M2 | KEEP | Cite MIMICS (Wieder 2015) and Millennial (Abramoff 2018) on the slide, CHECK. |
| 12 | Timeline | KEEP | Fine as a story slide; keep to 20 s. |
| 13 | M3 overview | KEEP | |
| 14 | M3.1 workflow | KEEP | The clearest slide. Make explicit where *validation with samples* closes the loop. |
| 15-16 | M3.1 observations, structural model | MERGE | One slide is enough. |
| 17-18 | M3.2 equations | FIX | Check Archie parameters and the form of the equation printed (template equation images). Equations are the right level only if you explain each term aloud in 20 s; otherwise cut one. |
| 19 | Complex conductivity | KEEP | Key slide for the innovation claim. Add the frequency range (mHz to kHz) and say it is lab-proven, field-emerging. |
| 20 | Self-potential | CHECK | Dumont 2026: confirm reference and that "follows respiration" is what the paper shows (the figure shows several sources: electrokinetic, redox, diffusive). Avoid causal wording. |
| 21 | EDL and bacterial cells | CHECK | Kessouri 2019 is a review of IP in biogeophysics; the statement "outer layer mostly drives the signal" should be attributed to the right study. |
| 22 | σ″ vs TOC | FIX | Result is on laboratory mixtures (peat, biochar, sediments). Add "not yet field-validated" on the slide. |
| 23 | Kaolin-biochar | KEEP | Same caution. Say who is first author (Bore 2026, you as co-author). |
| 24 | Nutshell | KEEP | Strong synthesis. Check the claim "mesoscale" boundary is explained. |
| 26-27 | Roadmaps | KEEP / MERGE | Two roadmaps plus R1 and R2 repeat each other: keep 26-27, cut 28-29. |
| 28-29 | R1, R2 | MERGE/CUT | CHECK amounts: MSCA GROWING and PRIMA TWISTT both show €273,000 in the old deck; confirm. Padua and Berkeley dates still open. |
| 30 | Two pillars | KEEP | |
| 31 | Rise of Agrogeophysics | KEEP | Quantify community impact (attendees, citations of the catalogue). |
| 32 | A1 pore | FIX | Method line was written from titles only; state the sample type and the range of saturation. Indicate it is lab scale. |
| 33-34 | A2.1, A2.2 plants | CHECK | Confirm the PRZD result sentence and the maize field claims against Mary 2023 and Chou 2024; both concern water, not carbon: state the bridge to SOM (roots as carbon source). |
| 35 | A3.1 farm | FIX | Carrera 2022 is about tillage and water; the SOM link is indirect. Say so and name the SOM measurement used (if any). |
| 36 | A3.2 catchment | CHECK | Sedimentation and post-fire SOM loss: confirm these are your results or plans. If plans, label "planned". |
| 37 | A3.3 carbon balance | CHECK | Olalla et al. 2026: confirm status (published or in prep.) and your role. |
| 38 | D1 | KEEP | Make contributions precise: "contributor" vs "main developer" (pyCATHY). |
| 39 | D2 OhmPi | CHECK | Confirm your role (developer or user) and that it delivers daily series. Cost figure would help. |
| 41 | Four lines | KEEP | |
| 42, 52, 60, 68 | Line intros | KEEP | Policy anchor only here (done). Check names: "Soil Monitoring Law" (EU directive text) and CAP wording. |
| 43, 53, 61, 69 | Line problem and quote | CUT/MERGE | Duplicate the objectives; the quotes support one claim each. Keep the quote only if time allows. |
| 44 | L1.1 | KEEP | |
| 45-47 | L1.2 biochar | KEEP | Good "conventional vs geophysics route". Add the biochar stability claim and its reference, CHECK. |
| 48-49 | L1.2 pore domains, deep carbon | MERGE | One slide. |
| 50-51 | L1.3, L1.4 | MERGE | One "partners and funding" slide. |
| 54-57 | Line 2 | FIX | Weakest evidence base: complex conductivity as microbial sensor is mostly lab. State the validation experiment and the fallback (already on slide 81). |
| 58-59 | L2.3, L2.4 | MERGE | |
| 62-65 | Line 3 | KEEP | Fabricated ecosystems are your differentiator (Berkeley). Make explicit what is novel at CSIC (you need a facility or partner). |
| 66-67 | L3.3, L3.4 | MERGE | |
| 70-73 | Line 4 | KEEP | Data assimilation slide is strong; say which state variable is updated and with which observation operator. |
| 74-75 | L4.3, L4.4 | MERGE | |
| 77 | Observatories | CHECK | Confirm Majadas de Tiétar role ("Supervision Pilar" in old deck) and the ECZ/eLTER consortium status. |
| 78 | AI strategies | FIX | Say concretely: physics-informed ML to learn σ-SOM relations; not generic AI. |
| 79 | CSIC integration | KEEP | Name the CSIC institutes or groups you would work with (ICA, CEBAS, IRNAS, IDAEA, MNCN), CHECK. |
| 80-81 | Five-year plan | CHECK | My draft: years, deliverables, indicators and risks to be validated by you. |
| 82 | Thank you | KEEP | |

## 3. Cut list (suggestion only, in priority order)
1. 43, 53, 61, 69 (line problem and quote): saves 4.
2. 28-29 (R1, R2): saves 2.
3. 15 or 16; 17 or 18: saves 2.
4. Merge 48-49 into one; merge each line's network and funding slides (50+51, 58+59, 66+67, 74+75): saves 5.
Total about 13 slides, bringing the deck to 69; with the speech timing (45 min) this is comfortable.

## 4. Questions the jury is likely to ask (prepare a backup slide for each)
1. Can geophysics really give SOC? What is the detection limit and the depth?
2. How do you separate the SOC signal from water, clay, salinity and temperature?
3. How would you validate in the field, and with which sampling design?
4. What are the costs and the scalability of your methods for a farm?
5. Why geophysics and not remote sensing or spectroscopy (NIR, MIR)?
6. What exactly is *new* with respect to your previous groups (Padua, Berkeley, UCLouvain)?
7. Which part of your plan depends on infrastructure you do not yet have?

## 5. Update 2026-11-29: accuracy pass on the contribution slides (A1-D1)
Checked against the abstracts (Biogeosciences 20, 4625; GJI ggag038; VZJ vzj2.20290; Remote Sensing 14, 6243). Statements that overreached were corrected:
- **A1** (Iván 2026): the study is on four laboratory sand-montmorillonite mixtures (2-8 % clay, saturation 10-100 %, 0.05-0.7 S/m), aimed at arid soils. No organic matter. The SOM link is now stated as an argument (separate water, salt and clay first; clay surfaces stabilise mineral-associated SOM), not as a result.
- **A2.1** (Mary 2023): ERT follows irrigation and, less, root water uptake; current-source imaging did not locate uptake; no carbon or microbe measurement. "Rhizosphere water potential controls σ" removed.
- **A2.2** (Chou 2024): ERT-derived water content in an FAO-56 ET model, deficit versus full irrigation. No SOM.
- **A3.1** (Carrera 2022): ERT and EMI, conservation versus conventional; the earlier "RDI" and "compaction" wording was not in the abstract and was removed.
- **A3.2, A3.3**: shown as ongoing work or aim, not as results. CHECK with Ben: what is already published for GRWATER and for Olalla et al.
- **D1**: CAGS (Zenodo 2022) replaces "Mary et al. 2018"; pyCATHY is on PyPI (v0.1.3) so "not yet published" was removed. Still CHECK: Ben's role in OhmPi (D2).
New slides 73-74 (inputs/outputs; observation operator) use: Camporese et al. 2015 WRR (EnKF with ERT; H = forward ERT model; Archie), Viskari et al. 2020 GMD (EAKF state assimilation in Yasso15), Strobel et al. 2023 GRL and Delarue et al. 2025 GJI (σ″ and organic carbon). Hararuk et al. 2014 (Bayesian parameter optimisation of a land-model soil carbon module) is a candidate for parameter estimation; not yet cited on a slide.

## 6. Update 2026-11-30
- Slide numbers in sections 1-4 above refer to the 82-slide version. Current deck: 81 slides (novelty slide added; Line 1 intro+problem, L1.2 root/subsoil, L4 problem+objectives merged; three data-assimilation slides reduced to two; risks slide replaced by the "In five years" punchline). See `comments4Claude.md` batch 7.
- Funding amounts: MSCA GROWING and PRIMA TWISTT (both shown as 273,000 euro) could not be verified online (the Unipd and ERA-LEARN pages give no amounts). CHECK against the grant agreements before the talk.
- Integrity check of the pptx (no duplicate parts, valid XML, no dangling relationships) passed. Not yet opened in real PowerPoint.
