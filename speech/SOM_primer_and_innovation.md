# SOM in plain words, and how to show the jury an innovative profile

Position: *Estrategias de conservación de la materia orgánica del suelo* (area: production systems, agronomy and water).
Items marked **[check]** must be verified by Ben before the talk. Nothing here is a new scientific claim: references are the ones already used in the deck.

## 1. SOM in ten sentences (say it like this)

1. Soil organic matter (SOM) is the part of the soil that comes from living things: dead plant roots and leaves, microbes, and their residues. Its carbon content is called soil organic carbon (SOC).
2. Soil holds more carbon than the atmosphere and all vegetation together (Lal 2004). A small change in SOC is a large change in CO2.
3. SOM keeps soil open and stable, holds water and feeds crops. So it is a climate issue and a farming issue at the same time.
4. Old view: SOM turns into a dark, very stable "humus". New view: SOM is a continuum of fragments being eaten by microbes. It lasts only when something protects it (Lehmann and Kleber 2015).
5. Two simple pools: POM (particulate organic matter, fresh fragments, lost quickly) and MAOM (mineral-associated organic matter, stuck to clay and minerals, lasts long).
6. Protection comes from three things: being stuck on minerals, being locked inside aggregates (soil crumbs) and being too deep or too dry for microbes to work.
7. Every soil has a ceiling: a finite capacity to store stable carbon (the saturation threshold, slide 37).
8. Today we measure SOM by digging: sampling, sieving, lab analysis, incubations. It is accurate for one point, but slow, destructive and sparse. It cannot be repeated on the same spot.
9. Models (CENTURY, RothC) predict SOM change, but they lack data where nobody sampled, and they poorly represent plants, water and microbes.
10. My answer: use geophysics (sensing the soil from the surface, without digging) as a third way of measuring, and feed it into models. Sampling tells us what, geophysics tells us where and when, models tell us what next.

## 2. Mini glossary (one line each)

| Term | Plain meaning |
|---|---|
| SOC / SOM | Carbon in the soil organic matter / the organic matter itself |
| POM, MAOM | Fresh fragments (fast loss) / carbon bound to minerals (slow loss) |
| Aggregate | A soil crumb; it can physically lock organic matter away |
| Priming | Fresh plant input wakes up microbes, which also burn old carbon |
| Biochar | Charred biomass added to soil; very stable, changes soil structure and water |
| Q10 | How much faster microbes respire when it is 10 °C warmer |
| ERT, EMI, GPR | Three ways to look into soil from the surface: electrical resistivity tomography, electromagnetic induction, ground-penetrating radar |
| σ (conductivity) | How easily soil carries electric current: depends on water, clay, salts and pores |
| Complex conductivity | A finer measurement of how the soil stores charge; linked to surfaces, organic matter and microbes |
| Self-potential | Natural voltage in soil, caused by water flow and chemical reactions such as respiration |
| Petrophysical model | The rule that turns a geophysical signal into a soil property (moisture, texture, SOC) |
| Inversion | Turning measured signals into a map of soil properties |
| Data assimilation | Correcting a model with observations, weighted by their uncertainty |
| SPAC | Soil-plant-atmosphere continuum: the water and energy path from soil to air |
| FAIR, STAC | Data that can be found, accessed, reused / the catalogue standard for Earth Observation data |

## 3. Why the approach is innovative (claim, proof, one-liner)

| # | Claim | Proof in the deck | Say |
|---|---|---|---|
| 1 | Non-invasive, repeatable SOM-related measurements instead of one-off digging | Conventional vs geophysics routes (slides 34-35, 45) | "I do not replace sampling. I place it where it matters and repeat it in time." |
| 2 | Geophysics as a sensor of biological processes, not only of structure | Complex conductivity and microbes (Delarue 2025, slide 45); self-potential as gas exchange proxy (Dumont 2026, slide 35) | "We can follow microbial activity without opening the soil." |
| 3 | Control experiments at ecosystem scale to separate mechanisms | Fabricated ecosystems with Berkeley Lab (Peruzzo 2024, slide 52) | "Field is confounded, lab is reductionist: the mesoscale is the missing link." |
| 4 | From pore to landscape: low-cost, UAV and tractor-mounted sensing | Open-hardware tools (slide 28), Tech4Agro (slide 53) | "Sensors that a farm, not only a lab, can afford." |
| 5 | Geophysics inside process models, with uncertainty | Data assimilation and SPAC + SOM (slides 59-61): pyCATHY, pyTSEB, ensemble methods | "Maps with uncertainty, and predictions that update when new data arrive." |
| 6 | Open and FAIR by design | Reusable datasets and codes (section 2), STAC and APIs (slide 60) | "Everything I produce can be reused by the next group." |
| 7 | A bridge between disciplines and countries | Collaborator slides (38, 46, 54, 62); roadmap France, Italy, USA, Belgium, Spain (slide 15) | "Geophysics, soil science and hydrology rarely sit at the same table. I have worked at all three." |
| 8 | Early independence | PI of an MSCA fellowship in Padua, RyC, Talento Madrid, PI of national projects (slides 15-16) **[check amounts and roles]** | "I already lead projects, I do not only join them." |

Thread to repeat at the end of each section: **sampling says what, sensing says where and when, models say what next.**

## 4. Time budget (hard limit: 60 minutes)

| Part | Minutes | Slides (target) |
|---|---|---|
| Opening and outline | 2 | 2 |
| 1. State of the art | 9 | 8 |
| 2. Contribution | 12 | 10 |
| 3. Future directions (4 lines, about 5 min each) | 22 | 20 |
| 4. CSIC integration, timeline, conclusion | 9 | 6 |
| Margin | 6 | |

The current deck has 68 slides and would need about 80 once section 1 is added. At roughly 45 to 60 seconds per slide, it must be cut to about 46 to 50 content slides (see suggestions below).

## 5. Improvement suggestions

1. **Cut to one rhythm per line.** Each line now has about 8 slides. Suggested: intro, question and objectives, one or two method slides, one combined "partners and funding" slide. That gives 5 slides per line (20 in total).
2. **Merge duplicates.** The "problem, methods, quote" slide of each line repeats the objectives and method slides. Keep one.
3. **Make the novelty explicit once.** One slide comparing the "conventional route" and the "geophysics route" for SOM, then reuse its visual language in each line.
4. **Add a 5-year plan.** Juries expect a timeline with deliverables and indicators per line, plus main risks and fallback options. It is missing today.
5. **Say why CSIC and why this position.** Synergies with existing CSIC groups, large infrastructures, transfer (Tech4Agro) and training (PhD supervision), in the last section.
6. **Soften the look.** More pastel and grey, fewer solid blue blocks and red tags (already in the to-do).
7. **Keep the quotes in the template format**, one per line, and cut any slide that has no clear message.
8. **Prepare backup slides** for likely questions (limits of geophysics for SOC, depth of detection, cost, scalability, why not only remote sensing, how to validate).
9. **Rehearse with a timer** and note the real minutes per section; adjust the cuts accordingly.
10. **Check the facts that differ between your sources**: SPAC-CRADLE is "submitted" on one old page and "Funded" on four others; ICA-CSIC start date; Padua and Berkeley dates.
