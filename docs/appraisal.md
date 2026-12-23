# Feasibility and cost-benefit appraisal

The `appraisal` stage (`src/mobilidados/appraisal.py`, configured by `[appraisal]` in a case) answers the question a
municipality must answer before it acts: **is giving one parking strip back to the carriageway worth what it costs,
and is it feasible?** It writes a study, `results/appraisal.md`, in the case's language, its tables
(`results/tables/appraisal_*.csv`), a figure (`figures/appraisal_npv.png`) and one ledger finding per option.

It needs `[delay]`: the benefit it starts from is the time buses lose at the evening peak, measured from archived
vehicle positions (docs/methodology.md, *Time on a stretch*).

## Standard and practice

Portugal has no national appraisal manual for municipal transport schemes; the reference for public investment in
Portugal is the European Commission's *Economic Appraisal Vademecum 2021-2027* (EAV), and the most complete public
practice on the points the EAV leaves open is the UK Department for Transport's (TAG, and its *Value for Money
Framework*, May 2025). The appraisal takes:

* from the EAV: the incremental analysis at constant prices, the discount rate for cohesion countries, the values of
  time and their real growth with income (p. 59: elasticity 1 for values of time set from Eurostat labour costs, 0.8
  for externalities), the weights of delay and lateness (Table 7), safety treated qualitatively for small projects,
  and **proportionality**: the effort matches what is at stake;
* from the DfT: two benefit-cost ratios (below), the value-for-money categories, a table of the effects without a
  price beside the money (its *Appraisal Summary Table*), distributional analysis (who gains and who loses), switching
  values, and the rule that the category is adjusted for what has no price. The UK Treasury's *Green Book Review
  2025* also warns against reading benefit-cost ratios against fixed thresholds: the NPV and the effects without a
  price decide together.

What a larger scheme would add and this one does not: a traffic model, local stated-preference surveys for the
values of time and of a parking place, and an optimism-bias uplift on costs (the works here are a small share of the
costs). Each is listed among the study's limits.

## Method

An incremental economic analysis of each option against doing nothing, following the EAV: constant prices of
`price_year`, `horizon_years` years, a social discount rate of `discount_rate` (5% for cohesion countries such as
Portugal, EAV p. 20; `discount_rates_tested` as a test). Each option removes the parking on one side in the sections
with parking on both sides of the `blocks` it names, always or only on some days and hours. Fees, fares and permits
are transfers between parties and stay out.

Unit values grow in real terms with income per head (`income_growth`): the values of time, the operator's cost and the
value of a place at elasticity 1, the external costs at 0.8 (`GROWTH` in the code); damage, works and enforcement stay
at their prices. Both sides of the account grow alike, so growth does not favour removing parking or keeping it.

## Value for money

Two conventions divide the same account differently:

* **the EAV's ratio**: all the benefits over all the costs, with the value of the places lost among the costs;
* **the DfT's ratio**: the places lost are a disbenefit to those who use them, netted from the benefits, over what the
  public budget pays (works, calming, enforcement). Its categories (Value for Money Framework, box 5.1): very high from
  4, high from 2 to 4, medium from 1.5 to 2, low from 1 to 1.5, poor from 0 to 1, very poor below 0.

The NPV is the same in both, and it is what decides. The DfT's ratio rises steeply when the works are cheap and the
users' losses are large, so the study never reports it alone.

## Two layers

Better buses are worth more than the minutes they save at one hour of the day, but not everything they are worth can
be measured yet. The appraisal keeps the two apart:

* **the core** counts the measured delay at the evening peak against the places removed, the works and the
  enforcement. The delay is measured; the unit values that turn it into money are not: each is documented (D),
  inferred (I) or assumed (P), and the study counts them by grade wherever it describes the core. The core counts
  the price of parking elsewhere in full, as if the car parks nearby were full (their occupancy is not known); the
  scenarios also give the core with room in them (`core_car_parks_with_room`). The core also has no displaced car
  find a free place nearby; the scenarios give the core with every one finding one (`core_room_nearby`), each then
  losing only the time to find it and walk (`walk_cost`);
* **the extended layer** adds the mechanisms the measurement cannot see yet, each with a central value and a range,
  from a published source where there is one and assumed (`P`) where there is not.

The core is the extended layer with those mechanisms switched off (`MECHANISMS` in the code), so the two differ only
by them. A case that does not configure a mechanism leaves it out of both layers.

### Benefits

| mechanism | layer | inputs | how it is counted |
| --- | --- | --- | --- |
| Time at the evening peak | core | measured excess, attribution, `load_peak`, `vot`, `time_weight`, `bus_cost_h` | bus-hours = excess × attribution × peak passages ÷ 3600 × compliance; valued for the passengers on board and for the operator |
| Time at every other hour and day | extended | `offpeak_s`, `load_offpeak` | the same, for an excess of `offpeak_s` per passage, removed in the same share, for the passages the timetable schedules while the option is in force |
| Reliability | extended | `unexpected_share`, `lateness_weight` | the unpredictable part of the delay (a bus held by an oncoming one) is weighted as public-transport lateness (EAV Table 7: 2.5–4) instead of congestion |
| Connections to rail and metro | extended | `transfer_share` | the delay of those who change to a train or the metro further on is weighted as lateness too: a missed train costs the wait for the next |
| Passengers boarding after the street | extended | `downstream_boarders`, `downstream_timed`, `wait_weight`, measured: km after the street, gaps between buses, share of passages that meet | they lose no time on board in the street, but at the stop. Those who board on the `km_after` the buses still run (boardings = load × km ÷ `trip_km`, × `downstream_boarders`) and time their arrival to the timetable (`downstream_timed`) wait for the late bus: the unforeseen share of the delay, weighted as lateness. Those who arrive at random wait the gaps' variance ÷ twice the gap beyond half the gap: the delay comes in meetings (a share q of passages), so its variance is (1 − q)/q × excess², and removing a share s of it lowers the gaps' variance by twice (2s − s²) times that; weighted as waiting (reported apart as `pv_downstream_bunching`). Reroutes get the same, for the meetings they remove |
| Cars held behind a bus | extended | `cars_behind`, `car_occupancy` | their occupants' time, at the same value of time |
| Buses held by oncoming cars, vans and trucks | extended | `other_vehicle_share` | with design clearances (`passing_practice.csv`) a bus cannot pass an oncoming car or van where it cannot pass a bus; the measurement attributes to the widening only the excess where oncoming buses are more frequent than chance. This share of the rest (the gap between the attribution's central value and its high bound, the junctions next to the widened sections) is credited too, moving the attribution toward its high bound. Rerouting a line does not remove these meetings, so reroutes keep the bus-on-bus attribution |
| New passengers | extended | `elasticity_ivt`, `journey_min` | new trips = elasticity × time saved ÷ trip time × trips; their gain by the rule of a half. The stress of driving they leave behind is part of that gain, so it is not counted again |
| Car trips left | extended | `diversion_car`, `trip_km`, `external_cost_pkm` | the external costs those trips no longer cause (congestion, accidents, air pollution, climate, noise, upstream emissions), from the EC *Handbook on the external costs of transport* |
| Damage | extended | `damage_year` | scrapes to buses and parked cars, in the share of the stretch widened and the part of the passages the option is in force |

The passages come from the timetable: the passages at the reference stops in each clock hour of a working day (the
service day), the first Saturday and the first Sunday after it that are not holidays (`appraisal_passages.csv`), times
the days of each kind in the reference year (holidays run the Sunday timetable). The evening peak is `[delay]`'s peak
hours on working days.

### Costs

| cost | layer | inputs | how it is counted |
| --- | --- | --- | --- |
| The places removed | core | `car_value`, `occupancy`, `stall_m`, the option's `parking_share` | places × occupancy × what parking elsewhere costs, for the share of the day the restriction applies |
| Room nearby | extended | `room_nearby`, `walk_cost` | the displaced cars that find a free place within 150 m lose only a walk; the others what parking elsewhere costs |
| Walk from a car park | extended | `carpark_walk` | those who park in a car park instead also walk further, every day |
| Cruising for a space | extended | `cruise_km_day`, `external_cost_pkm`, `car_occupancy` | those who find a space nearby drive round for it: the external costs of those kilometres (per passenger-km × people per car), counted against the external benefits |
| Room in the car park | extended | `spare_capacity` | where the car park has room to spare, the pass the displaced driver pays is a transfer to its operator, netted out of the economic case; the distribution shows the driver's loss and the operator's revenue |
| Works | core | `signs`, `sign_cost`, `marking_cost_m` | signs and markings; half the marking repainted every `repaint_every_years` |
| Traffic calming | extended | `calming_cost` | a wider carriageway invites higher speeds; measures if the speed rises |
| Enforcement | core | `enforcement_year` | for a restriction by hours |

Both the benefits and the parking cost scale with `compliance`: a car that stays blocks the bus and keeps its place.

## Attribution: how much of the excess an option removes

The `delay` stage also measures the excess on each part of the stretch (`delay_by_part.csv`): each section with
parking on both sides, and each piece between them (usually a junction), every part against the whole stretch's own
control stretches and passages, so the parts' excesses add up to the stretch's and no part is compared with a
control that overlaps it. The parts cover the stretch without a hole (a piece shorter than 5 m joins its
neighbour). Each part also gives the excess of the buses heading each way along the street, with its 90% interval,
and the share of the peak passages that run each way. `tests/test_delay.py` simulates buses both ways with a known
delay at a junction for one direction only, and checks the estimator gives it to that direction and not the other. And it counts, for buses on each part
at peak, how often a bus in the other direction is on the street at the same snapshot, against how often one is
there at any snapshot (`delay_copresence.csv`). Positions of the same bus held in the same standoff are not independent,
so the exact binomial p-value overstates the evidence; the table also resamples whole working days (`p_value_by_day`,
with the 90% interval of the excess over chance), and that is the p-value the attribution uses. A part where buses have an oncoming bus
present far more often than chance is where they **lose time to oncoming buses**. Snapshots minutes apart cannot show
what the buses do there (wait, stand face to face, reverse), only that the time is lost there when another bus is
coming; the attribution needs no more than that.
For an option widening the sections of some blocks:

* **low**: the excess inside those sections;
* **central**: plus the excess at the junctions next to them where buses lose time to oncoming buses (p below `significance`);
* **high**: plus the excess at every junction next to them.

A bus held at a junction is held for the section it is about to enter, so a junction counts for an option only for
the buses heading into a section the option widens: all of the junction's excess where the sections on both sides
are widened, else the share of the peak passages that head that way times their excess. Shares are of the sum of the
parts' excesses. In Rua Ricardo Jorge, more than half the excess sits at the two junctions between the narrow
sections; at the first one (R. Cor. Marques Leitão), buses have an oncoming bus present 26% of the time against 16% by
chance in the same hour (p ≈ 0.0015 resampling whole days; 11% against the period's average chance, which congestion
inflates), and at the second, no more than chance: the central attribution counts the first junction and not the
second. At that junction, the excess is that of the buses heading south-west, into B1;
those heading north-east, into B2, lose nothing there. So an option that widens B2 alone does not remove it.
The same share applies off-peak: where the time is lost along the stretch does not depend on the hour. With `offpeak_scales_with_service`, an off-peak passage on a Saturday or a Sunday counts at that day's buses ÷ a
working day's (`appraisal.offpeak_scale`): the off-peak excess is inferred from working days, and with fewer buses
coming the other way there are fewer meetings per passage. The shares are
of the parts' sum (14.6 s there), and they are applied to the excess measured on the whole stretch between stops
(14.5 s): measured against the same controls, the two differ only by the estimator's ratio of sums.

**The off-peak excess.** The method measures the peak against the rest of the day, so it cannot measure the rest of
the day. With `offpeak_from_copresence`, the central off-peak excess is the peak excess scaled by how often buses meet
off-peak relative to the peak, at the junctions where they demonstrably meet (`appraisal.offpeak_ratio`: the off-peak
excess of co-presence over chance ÷ the peak's), which assumes the same time lost per meeting. In Rua Ricardo Jorge:
(8.9% − 6.3%) ÷ (25.8% − 10.9%) ≈ 0.17, so about 2.5 s. The range keeps 0 at its low end: off-peak, the time on the
stretch is the controls' time at the same length (`delay_by_hour.csv`), and the off-peak excess of meetings is not
significant (p ≈ 0.10). Any off-peak delay also makes the measured peak excess an underestimate (the baseline would
carry it): by about 1.24 × the off-peak excess there, which the appraisal does not claim.

## Uncertainty

Every input has a low, central and high value, a grade (docs/evidence-standard.md) and a source
(`appraisal_inputs.csv`, with its layer; measured ones in `appraisal_measured.csv`).

* **Switching values** (`appraisal_switching.csv`, both layers): the value of each input, the others central, at which
  the NPV is zero, and whether it lies within the range tested. What an input means decides where its switching
  value is looked for, not the range a case gives it: a share (`appraisal.SHARES`, each option's parking share and
  compliance, the attribution) within [0, 1], even beyond its measured high bound; a yearly rate between −99% and
  +100%; any other quantity from near zero to 20 times its high value.
* **The off-peak break-even under conditions** (`appraisal_offpeak_thresholds.csv`): the off-peak excess at which each
  option's extended NPV is zero, and the bus time saved per passage at that point (what a before-and-after evaluation
  would have to find), with the other inputs central; with no other mechanism; with no displaced driver
  finding room nearby; with the car parks full; and with both, since the two parking conditions can coincide and one
  at a time hides it. Where an option is worth it with no off-peak delay at all, the break-even is 0 and the table
  gives instead the evening-peak excess at which it breaks even (`peak_excess_s`) and the saving per passage there.
* **Crash equivalents** (`appraisal_safety.csv`, `[appraisal.safety_references]`): the scheme's effect on road crashes
  is not known and can go either way, so it is not counted. For each crash cost given (e.g. a crash with slight
  injuries only, from the national study of crash costs), the table gives how many such crashes, spread evenly over
  the appraisal period, are worth each option's NPV, and so one every how many years: how large a safety effect
  would decide the case.
* **Tornado** (`appraisal_tornado.csv`, extended layer): the NPV at each input's low and high value.
* **Monte Carlo** (`appraisal_montecarlo.csv`, both layers): `draws` draws of every typed-in input from a PERT
  distribution on its low, central and high value (fixed `seed`, so every run gives the same numbers). The measured
  excess and the options' shares of it come, together, from the `delay` stage's resamples of whole days
  (`delay_replicates.csv`: the stretch, every part and each direction resampled on the very same days): each draw
  takes one resample, so their sampling uncertainty and the way they move together carry through. Within a
  resample, which junctions count is one structural uncertainty, the same for every option: a position t, PERT on
  [−1, 1] with its mode at 0, puts each share at its central value at 0, toward its low bound below and its high
  bound above; with the same resample and the same t, an option that widens more removes more. A correlation with
  the measured excess (the off-peak excess, in Lisbon) reorders its partner to follow the resampled draws. Without
  resamples, the excess is drawn from its 90% interval as the 5th and 95th percentiles of a two-piece normal. For the assumed inputs, the ranges are judgements,
  so the share of positive draws is the spread of the result over those judgements, not an observed frequency. PERT, the usual
  distribution for three-point estimates, keeps most of its weight near the central value: a long range on one side
  (a place worth up to a garage's rent) does not drag the mean far from the value the evidence points to, as a
  triangular distribution would. The same draws serve every option and both layers. The probability that an option
  is the best counts doing nothing as a choice: an option is best in a draw only if it beats every other and pays.
* **Correlated inputs** (`correlations`): two inputs that move together, such as the peak and the off-peak excess (the
  same encounters in the same sections), or room nearby and room in the car parks (the same parking pressure), are paired by Iman-Conover rank reordering: each keeps its own distribution,
  and their ranks follow a correlated normal pair with correlation `rho`.
* **Scenarios** (`appraisal_scenarios.csv`): the core; the core with room in the car parks nearby, where the price
  of parking there is a transfer (`core_car_parks_with_room`, when the case gives `spare_capacity`); the core with a
  free place nearby for every displaced car (`core_room_nearby`, when the case gives `room_nearby`); the extended
  layer with every mechanism not yet measured, its companions and income growth at the end of its range least
  favourable to the option (*cautious*), central, and most favourable (*favourable*), the core's values central (all
  the inputs at their ends at once is a corner no plausible world reaches; the simulation and the tornado move the
  core's values); and the central NPV over each of `horizons_tested` years. The cautious scenario is a bound, the worst
  combination of those ends, not a probability.
* **Value of information** (`appraisal_voi.csv`): what knowing each input before deciding is worth, in present value:
  the expected value of partial perfect information, estimated from the extended layer's draws by grouping them by
  the input; the options' shares, one uncertainty, are valued once, by their common position. The decision is to do
  the best option or nothing, so an input is worth measuring only if knowing it could
  change that decision. The expected value of perfect information (all inputs known) bounds them all. It ranks the
  field counts and the data requests by what they can change.

## From the core to the extended layer

`appraisal_bridge.csv` switches the mechanisms on one at a time, at central values, from the core's NPV to the
extended layer's, and records what each adds. It is the most direct answer to "what does this result rest on?": a
positive extended result that depends on one assumed mechanism is only as good as that assumption, and the bridge says
which.

## Who gains and who loses

`appraisal_distribution.csv` splits each option's yearly flows (extended layer, central values) by who receives
them: the bus passengers, the operator, the people driving behind buses, the new passengers, everyone (external
costs), the owners of damaged vehicles, those who park in the street, the municipality and its parking company. The
study adds the passenger trips while the option is in force, the seconds saved per trip and the places removed: the
gains are spread thin over many people, the loss is concentrated on a few, and the weight between them is the
municipality's to set.

## What has no price

`[[appraisal.criteria]]` lists the effects the accounts do not price, or price only in part: the reliability of the
trip and the stress of not knowing when one arrives, access to rail and metro, the quality of life of those who park
in the street, noise and air in the street, safety (which can go either way: fewer scrapes and better sight lines,
but higher speeds on a wider carriageway), emergency access, the municipal design references, equity, reversibility.
For each, the case says how each option moves it (`++`, `+`, `0`, `−`, `−−` or `?`), with the indicator that would
measure it, the grade of the evidence and why (`appraisal_criteria.csv`). No weights are given: they are the
decision-maker's.

## Reroutes: taking buses off the street instead of parking

`[[appraisal.reroutes]]` names lines and directions moved to another way round the street (`moves`, as
`"route direction_id"`). No parking is removed. For each moved line and direction (`appraisal_detours.csv`):

* **The detour.** The line's busiest shape is followed from a lead-in before it reaches the street to the same
  distance after it leaves; on the area's street axes (an undirected network: one-way rules and turns are not in the
  data), the shortest path between those points without the street, less the path through it as the bus runs today
  (to the junction where the shape meets the street, along the street, and on from where it leaves), is the detour.
  It can be negative: a line that turns into the street to serve its stops runs a shorter way without it
  (`shorter_without_street`), and then the value of the reroute comes mostly from that shortcut, not from the
  meetings it removes, and the shortcut must be checked on site.
  It depends on the lead-in (200 to 500 m are tried; the range is reported), so the smallest detour among the paths
  that use only streets with buses today is kept, or, if none does, the smallest of all, with its other streets
  listed to be checked on site. Detours within 10 m of each other keep the shorter lead-in.
* **The stops left behind.** The stops the line serves between the two points that lie more than 50 m from the new
  path.

The value (`appraisal_reroutes.csv`, both layers, central values): the buses that move stop meeting those coming the
other way. The meetings removed are the share of the product of the two directions' buses on a working day that
goes (`appraisal_route_passages.csv`); they remove that share of the excess where buses meet (the attribution of the
narrow sections and of the junction where buses meet), at peak and (extended) off-peak, valued as delay exactly as in
the options. The buses that move run the detour at `detour_speed_kmh`, valued as ordinary time on board (weight 1)
for the passengers and as the operator's time. Who boards or alights at the stops left behind is not known, so the
table gives the **boardings a day** at which their extra walk (`walk_extra_min`, weighted `access_weight`: EAV,
Table 7, walk time 1.5–2) cancels the gain. A reroute is worth more than an option only where the stops it leaves
behind are used by fewer people than that, after the option's own NPV is taken off.

## Alternatives whose effect cannot be estimated

`[[appraisal.alternatives]]` lists measures the data cannot value, such as a passing place: the parking on one side
removed over a short length where one bus can pull aside while the other passes. A junction between two narrow
sections is a natural test of one: if buses lose the most time there, a passing place no longer than the junction is
unlikely to work. For each, the study gives its cost (the
places it removes, `parking_m`, valued as an option's places, and its works) and the bus-hours a year (and seconds per
peak passage, and per passage at any hour) it must save to pay for itself (`appraisal_alternatives.csv`), not an NPV
the data could not support; and the most it could save at peak, the measured excess its sections hold at the central
share (`removable_peak_s`, its `blocks`, or every section if it names none). Only where the saving it needs is below
that (`can_pay`) does the study say it deserves a geometric study.

## Feasibility

`appraisal_feasibility.csv` and the study's *Feasibility* section:

* **technical**: the median free width without one side's parking against two buses (bodies, mirrors) and the design
  references the case compares;
* **social**: the places removed against the parking mapped within 150 m and 300 m (from the cartography; its
  occupancy is not published, which the study says);
* **legal, operational, social and evidence notes** from `[[appraisal.notes]]`: who decides, how it is signed, what the
  operator and the municipal parking company say, and what is not known. Each note has its grade and source.

## Field counts

docs/field/ has three templates anyone can fill in the street (a night count of free places, a deadlock log, a traffic
count), each replacing an assumed input with a measured one.

## What it does not do

* It has no traffic model: options that change circulation (one-way streets, rerouting) are screened out in the study
  with the reason, not appraised, and the cars held behind a bus are an input, not a simulation.
* Its inputs are independent in the simulation unless `correlations` pairs them (and the options' shares, always
  drawn together); inputs that move together and are not paired (more passengers when buses are later) would widen
  the spread.
* The extended layer's values are assumptions until measured. They are there so the study shows what each mechanism
  would be worth and what it would take, not to replace the measurement. The core is the answer closest to the
  measurement, not a measured answer: its unit values are documented, inferred or assumed.
* It is a study to inform a decision, not the decision: the weights between residents who park and passengers who ride
  are the municipality's to set, and the switching values say where the answer turns.
