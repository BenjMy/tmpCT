# Q&A prep: likely questions from the tribunal

Selection body no. 47, "Sistemas de producción, agronomía y agua". President: J. Álvaro-Fuentes (EEAD-CSIC). Members: M.T. Domínguez (Sevilla), M. Benito (UPM), C. Rocamora (UMH), J.L. Gabriel (INIA-CSIC), H. Gómez Macpherson (IAS-CSIC).
Answers are written to be said in 30–45 seconds, in short sentences, and they only use facts that are in the deck, the CV notes or the checked sources. For the Spain-specific numbers and policy, see `QA_SOM_landscape_Spain.md`. For the panel's own papers, see `tribunal_strategies_by_line.md`.

## How to answer (reminders)
1. Repeat the key word of the question; it gives you two seconds.
2. Answer first, then one example, then stop. Do not fill the silence.
3. Say "hypothesis", "ongoing" or "not yet validated" when it is true. The committee trusts this.
4. If the question comes in Spanish, answer in Spanish; if you do not know: "I do not have that number here; what I can say is…" and give the principle.
5. Link back to the thread: choose, place, check the strategies.

## A. The project and the position
**Q1. In one minute: what is your project and why is it new?**
Ten strategies can conserve soil organic matter, but we cannot easily see where each works or whether it works. I use soil signals, mainly electrical conductivity, with classic sampling and models, to choose, place and check these strategies. New: depth and between-points coverage, with uncertainty, on real farms.

**Q2. Why this position, "production systems, agronomy and water"?**
SOM sits exactly there. Management changes carbon through plants and water. My four lines connect them: biochar and roots, soil health and tillage, mapping of soil controls, and coupled models of energy, water and carbon.

**Q3. What is your main scientific contribution so far?**
Three things. Studies from pore to catchment scale that show what electrical methods can see about water and roots. Open tools: pyCATHY, where I am the main developer, plus contributions to pyTSEB and a community catalogue with more than one hundred contributions. And a low-cost open instrument, OhmPi, for long time series.

**Q4. What will you do in your first year at CSIC?**
Set up: the biochar trial and the gas flux tool, a baseline at La Poveda, the laboratory calibration of complex conductivity against microbial activity, the first fabricated-ecosystem experiments, and the FAIR data structure. Years two to four are the core; year five is transfer: guidelines, indicators and open protocols.

**Q5. What are the deliverables at five years?**
Line one: monitoring guidelines for biochar, roots and deep carbon. Line two: soil health indicators. Line three: open protocols and SOC maps with uncertainty. Line four: a coupled model of the three balances with data assimilation, and open code.

**Q6. Why are there four lines? Is it not too much?**
They share one toolbox and one question. Line three feeds lines one and two with maps; line four uses everything in a model. I do not run them in parallel at full speed: the plan is staged (set-up, core, transfer) and supervised students and partners share the work.

**Q7. How do you decide which strategies to study?**
By where sensing gives something sampling cannot: depth (biochar, deep roots, agroforestry), compaction and microbes (tillage, amendments), soil controls (all, especially matching practice to soil), and water and carbon input (irrigation, grazing). Cover crops and rotation come through line three and the compaction question of line two.

## B. Science and methods
**Q8. Geophysics does not measure carbon. How can you claim anything about SOM?**
I do not claim it. Electrical conductivity responds to water, pores, clay, salts and microbial surfaces. We use it to map the controls, to follow processes in time, and to place cores. Carbon values always come from calibration with samples. The imaginary part correlates with organic carbon in the laboratory; in the field it is a hypothesis.

**Q9. How do you separate SOM from clay, water and salinity?**
Multi-frequency measurements, time-lapse (water changes, clay does not), petrophysical models, and co-located samples. Complex conductivity helps: real part for water and salts, imaginary part for surfaces. And we report the uncertainty of the separation.

**Q10. What is the uncertainty? How will you report it?**
Inversion gives parameter uncertainty; calibration gives prediction error with cross-validation; data assimilation carries the uncertainty through time. Every map has an uncertainty map. This matters also for the new EU carbon farming rules, which deduct at least eight per cent for uncertainty.

**Q11. Does it work in all Spanish soils?**
Not equally. It works best where the contrast is large and the soil is not too dry or too saline. Dry sandy soils give contact problems; clay soils give strong signals. This is why line three studies the controls first, and why I use several methods.

**Q12. How deep can you go, and with what resolution?**
Depth depends on the instrument: roughly one metre for small coils, about six metres for large-coil induction, and several metres for resistivity with wide electrode spacing. Resolution falls with depth. For subsoil carbon, we calibrate with a few deep cores.

**Q13. What is data assimilation here, and is it realistic?**
It corrects a model with data, weighted by uncertainty. It exists in weather forecasting and hydrology. Updating water and the decay modifier is realistic now. Updating the carbon pools is my hypothesis, and I present it as the objective, with a staged plan: calibrate, couple, then assimilate.

**Q14. Why couple energy, water and carbon models?**
A carbon model alone is weak on water and plants. pyTSEB gives evaporation and transpiration from satellites, pyCATHY gives soil water, and the SOM model uses both. Geophysics constrains water, satellites constrain plants, samples constrain carbon.

**Q15. How will you validate?**
In three ways: against cores and fractions (POM, MAOM), against independent sites, and against flux data at the ICOS site. Long-term observatories (La Poveda, Fuenlabrada, Majadas) give the time series. I keep part of the data blind for validation.

**Q16. Is your biochar work not already covered by classic methods?**
The classic route (sampling, fractionation, incubations, microbial analysis) stays. Geophysics adds where to sample, scale-up between points, and time-lapse monitoring. For gas flux, electric potentials are a continuous complement to chambers, calibrated against them.

## C. Feasibility, risks, funding
**Q17. What are the main risks, and what is plan B?**
Risk one: the field signal for microbes is weaker than in the laboratory. Plan B: use conductivity for water, pores and compaction, which is established, and microbes at the plot scale. Risk two: the carbon pools do not update well in the assimilation. Plan B: update water and the decay modifier, which still improves predictions. Risk three: time: staged plan and student support.

**Q18. How will you fund it?**
Existing projects: PRIMA as PI, GRWATER as co-PI, and the CRADLE-ROOTS project that I coordinate. Targeted calls: AgData (the first call was not funded; a second co-funded call is expected in January 2027), regional and national calls, operational groups, and the Ministry. I show the unfunded ones honestly.

**Q19. Some of your funded items were withdrawn or not funded. Why?**
The Talento Madrid grant was withdrawn when I took the Ramón y Cajal contract; EUROSPONGE and the first AgData call were not funded. Applying widely and learning from reviews is part of the work. What counts is the portfolio that is running.

**Q20. Do you have leadership and supervision experience?**
Yes. I was PI of a Marie Curie fellowship at Padua, PI of PRIMA and of the Sat4Carbon industrial predoctoral project, and I coordinate CRADLE-ROOTS, which includes a predoctoral contract. I have also supervised and co-directed doctoral work (for example the carbon balance study with Olalla) and I habilitated to teach.

**Q21. How do you work in a team? Who are your partners?**
The slides name them for each line: Spanish and European institutes and universities, Berkeley Lab, Liège, Bremen, Padua, Sorbonne and others. In my own institute I would work with agronomists and soil scientists for samples and with modellers for coupling.

## D. Transfer and impact
**Q22. Who will use your results? Farmers? The Ministry?**
Three users. The administration, for monitoring under the Soil Monitoring Directive and the CAP eco-regimes. Advisers and cooperatives, through operational groups and low-cost tools. And certification schemes, which need measured evidence with uncertainty. I include guidelines, open protocols and open code as deliverables.

**Q23. How does your work relate to the national soil carbon monitoring?**
It is complementary. The national network gives accurate paired points to thirty centimetres every two years. I add depth, between-point maps and process understanding. And I would use its plots and archive for calibration. *(See the Spain Q&A.)*

**Q24. Is it affordable for a farmer?**
Not every method. That is why I develop low-cost, open-hardware tools like OhmPi, and why the sensor is used to place a few samples better, not to replace them. Cheaper evidence makes both monitoring and carbon farming more feasible.

**Q25. What about ethics and data?**
Open data, FAIR metadata, open code, and clear licences. For farm data: agreements with owners, aggregation for publication. No personal data in the datasets.

## E. Teaching, outreach, CSIC integration
**Q26. What can you teach or transfer?**
Courses and schools on geophysics for soil and agronomy, shown by my teaching and the community seminars I helped organise (the 2026 agrogeophysics seminar), and the habilitation to teach. For students: workshops with open software (ResIPy, EMagPy, pyCATHY).

**Q27. How does your project fit CSIC?**
The long-term observatories, the CSIC strategy on artificial intelligence (physically consistent models, not generic AI), programmes such as Activa-T and ICEX, and the CSIC Scientific Challenges 2030. And the European critical zone networks, where my iLink project is a first step.

**Q28. Why not work in a university?**
CSIC gives long time horizons, observatories and the mission to connect research with public policy. My topic needs both: ten-year field sites and a link with the administration.

## F. Questions by member (with a link to their work)
**Dr Álvaro-Fuentes.** *Your carbon values come from sensors: how do you handle carbon fractions and depth?*
Fractions come from fractionation of cores (POM, MAOM), and sensing maps where each fraction is likely. Depth is the point of Line one. I would use your national stock as a reference for the order of magnitude.

**Dr Álvaro-Fuentes.** *Is no-till not enough for Spain?*
It works, mostly in the first ten centimetres, and gains level off after about ten years. That is why I ask what comes next: depth, persistence, and matching practice to soil.

**Dr Gabriel.** *The national eco-regime network already measures carbon in 16,000 plots. What is new?*
Depth and space between plots, mechanisms, and uncertainty maps. It is the reference I would calibrate on. *(Offer a joint test on some network plots.)*

**Dr Gabriel.** *You use conductivity: it is also a salinity measure. How do you avoid confusion?*
Time-lapse and multi-frequency, plus co-located samples. Your own salt-leaching work under cover crops shows that conductivity is already used as an agronomic variable.

**Dr Gómez Macpherson.** *In irrigated no-till, carbon rose but compaction too. How would you handle it?*
Line two maps compaction and water retention together with carbon, to see gain and cost in the same field.

**Dr Gómez Macpherson.** *Is irrigation a strategy to conserve SOM?*
It increases inputs but also decomposition; the net effect depends on the method. Line four models both through the water balance.

**Dr Benito.** *Does biochar prime the native carbon?*
It can. A stable compost avoided the priming in your incubation. In the long-term trial we follow stability and gas exchange, and sensing tells us where to compare.

**Dr Benito.** *No-till and liming change nitrogen too. Do you include nutrients?*
The trial includes fertiliser as a factor. Nutrients enter the models later; first we need good carbon and water.

**Dr Domínguez.** *Microbes under drought: what exactly will you measure?*
Respiration and microbial biomass in the laboratory, and complex conductivity as an indirect proxy. The laboratory link is clear; the field link is my objective, and I report it as a hypothesis.

**Dr Domínguez.** *Fire and post-fire?*
The GRWATER catchment study looks at soil loss after fire with sediment surveys. It is ongoing and not yet published.

**Dr Rocamora.** *Open source and AI: what is yours and what is borrowed?*
My open tools are pyCATHY (main developer), contributions to pyTSEB and the catalogue, and OhmPi hardware. For AI, I use physics-informed models and data assimilation, not black boxes, so that predictions respect mass and energy balances.

**Dr Rocamora.** *Is OhmPi reliable for continuous field use?*
It is a low-cost instrument with known limits: noise and contact. We validate against commercial instruments and report errors. The goal is daily time series on a farm.

**Dr Villar.** *(plant traits and roots)* *Do roots matter in your approach?*
Yes. Roots are the carbon source and the water sink. We follow root water uptake with resistivity, and in Line one, deep roots. Trait data would help me interpret differences between species and strategies.

## G. Difficult or hostile questions
**Q29. "Your slides promise a lot. What if it only works in the laboratory?"**
Then the first result is also useful: we know the limits. The plan has gates: laboratory calibration in year one and two, field validation in years two and three. If the microbe signal fails in the field, the water and compaction results still stand.

**Q30. "Isn't this just geophysics looking for an application?"**
The question came first: ten strategies and no cheap way to check them. Geophysics is one of three tools with sampling and modelling. I am happy to drop a method that does not help the strategy.

**Q31. "Why should we believe your maps if soil is so variable?"**
You should not believe maps without uncertainty. Our maps come with uncertainty, are calibrated on samples, and tell where to sample next. That is how variability becomes an information, not a problem.

**Q32. "Your independence: are you not working for others?"**
My PI roles show independence: PRIMA, Sat4Carbon, CRADLE-ROOTS, a Marie Curie fellowship, and my open tools. Collaboration is a strength of the field, not a dependency.

**Q33. "What is the single most important result in five years?"**
A validated, open workflow that gives SOM evidence below thirty centimetres and between points, with uncertainty, ready for monitoring and certification.

## H. If you are stuck
- "That is a good point. I have not tested that, but my expectation would be… and I would test it by…"
- "I will not give a number I cannot defend. What I can say is…"
- "That belongs to a colleague's field; in my project I use it as…"
