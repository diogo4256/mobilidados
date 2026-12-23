"""Feasibility and cost-benefit appraisal of giving one parking strip back to the carriageway (``[appraisal]``).

The method follows the European Commission's *Economic Appraisal Vademecum 2021-2027*: an incremental economic
analysis of each option against doing nothing, at constant prices, over ``horizon_years``, discounted at the social
discount rate. Docs: docs/appraisal.md.

**Two layers.** The *core* counts the measured delay at the evening peak against the places removed, the works and
the enforcement, turned into money with unit values that are documented, inferred or assumed (each input's grade is
in ``appraisal_inputs``); it counts the price of parking elsewhere in full, as if the car parks nearby were full. The
*extended* layer adds the mechanisms the measurement cannot see yet, each with a central value, a stated range and a
grade (``P`` where no source gives it). The core is the extended layer with those mechanisms switched off (``MECHANISMS``), so the two
differ only by them, and each mechanism can be read off on its own.

**Benefits.** Time the buses no longer lose, valued for the passengers on board and for the operator:

* at the evening peak on working days: the ``delay`` stage's measured excess, times the share an option can remove
  (*attribution*, read from where the excess sits along the stretch and where buses give way to oncoming ones);
* (extended) at the junctions next to the widened sections where oncoming buses are no more frequent than chance,
  the share ``other_vehicle_share`` of their excess: buses held by oncoming cars, vans and trucks, which, with design
  clearances, they cannot pass either (``envelope.practical_passing``); it moves the attribution toward its high bound;
* (extended) at every other hour and day the option is in force: an excess of ``offpeak_s`` seconds per passage,
  removed in the same share, for the passages the timetable schedules then (``passages``: the reference week's hours,
  times the days of each kind in the reference year).

The passengers' time is weighted as congestion (``time_weight``), except (extended) the part that is unpredictable
(``unexpected_share``: buses held by an oncoming bus) and the time of those who change to a train or the metro
further on (``transfer_share``), weighted as lateness (``lateness_weight``). Also (extended): the occupants of the
cars held behind a bus (``cars_behind``), the new passengers a faster trip brings (``elasticity_ivt``: half their
gain, and the external costs of the car trips they leave, ``diversion_car`` × ``trip_km`` × ``external_cost_pkm``) and
the damage to buses and parked cars the narrowness causes (``damage_year``, in the same share and for the part of
the passages the option is in force).

**Costs.** The places removed, valued for whoever loses them: (extended) those who find a free place nearby
(``room_nearby``) lose a walk (``walk_cost``), the others what parking elsewhere costs (``car_value``) and (extended)
the walk from it (``carpark_walk``); for the part of the day the restriction applies, times how many places are
occupied. Where the car park has room to spare (extended, ``spare_capacity``), what the driver pays for it is a
transfer to its operator, not a cost to society: the economic case nets it out, the distribution shows both sides. The works (signs, markings, repainted
periodically, and (extended) traffic calming, ``calming_cost``) and, for a restriction by hours, its enforcement.
Benefits and the parking cost scale with compliance: a car that stays blocks the bus and keeps its place. Fees and
fares are transfers and stay out.

**Uncertainty.** Every input has a low, central and high value. For each layer: the central result, switching values,
a Monte Carlo simulation with PERT distributions (fixed seed, the same draws for every option); for the extended
layer, each input's swing (tornado) and the value of information: how much knowing each input before deciding is
worth (expected value of partial perfect information, from the simulation).

**Not priced** (``[[appraisal.criteria]]``, a multi-criteria table): quality of life, the street's noise and air,
access to the rail network, safety, emergency access, the municipal design references, equity. The weights between
them are the decision-maker's.
"""

from __future__ import annotations

import dataclasses
import datetime as dt
import math
from collections.abc import Callable
from dataclasses import dataclass
from typing import Any

import numpy as np
import pandas as pd

from .config import Appraisal, Option

DAY_KINDS = ("working", "saturday", "sunday")

#: The mechanisms the measurement does not cover, and the value at which each is absent (the core layer).
MECHANISMS = {
    "offpeak_s": 0.0,
    "unexpected_share": 0.0,
    "transfer_share": 0.0,
    "cars_behind": 0.0,
    "other_vehicle_share": 0.0,
    "downstream_boarders": 0.0,
    "elasticity_ivt": 0.0,
    "damage_year": 0.0,
    "room_nearby": 0.0,
    "carpark_walk": 0.0,
    "cruise_km_day": 0.0,
    "spare_capacity": 0.0,
    "calming_cost": 0.0,
}
#: Inputs that only matter through a mechanism; a case that leaves the mechanism out need not give them.
COMPANIONS = {
    "load_offpeak": "load_peak",
    "downstream_timed": 0.0,
    "wait_weight": 1.0,
    "lateness_weight": "time_weight",
    "car_occupancy": 0.0,
    "journey_min": 1.0,
    "diversion_car": 0.0,
    "trip_km": 0.0,
    "external_cost_pkm": 0.0,
    "walk_cost": 0.0,
}
#: Core inputs a case may leave out, and their neutral value: no real growth of unit values.
OPTIONAL = {"income_growth": 0.0}
LAYERS = ("core", "extended")
#: Inputs the model reads as a share of a whole (besides each option's parking share and compliance, and the
#: attribution): their switching value is looked for in [0, 1]. ``RATES`` are yearly rates, which may be negative.
SHARES = frozenset({"occupancy", "unexpected_share", "transfer_share", "other_vehicle_share", "diversion_car", "room_nearby",
                    "spare_capacity", "downstream_timed"})  # fmt: skip
RATES = frozenset({"income_growth"})
#: The draw of which junctions count, common to every option's share (``draws``).
POSITION = "attribution_position"
#: Inputs measured with a 90% interval (low, high) around an estimate, not a range: drawn by ``interval_draws``.
MEASURED_INTERVALS = ("excess_s",)
Z90 = 1.6448536269514722  # the standard normal's 95th percentile
#: Elasticity of each stream's unit value to real income (GDP per capita), for its real growth over the years (EAV
#: 2021-2027, p. 59: 1 for values of time set from Eurostat labour costs; 0.8 for externalities other than CO2).
#: The operator's cost (mostly wages) and the value of a place to whoever parks are given 1 too, so that both sides of
#: the account grow alike; damage, works and enforcement are held at their prices.
GROWTH = {"time": 1.0, "operator": 1.0, "external": 0.8, "parking": 1.0}
#: DfT Value for Money Framework (May 2025), box 5.1: lower bound of each category's benefit-cost ratio.
VFM_CATEGORIES = (("very_high", 4.0), ("high", 2.0), ("medium", 1.5), ("low", 1.0), ("poor", 0.0))


@dataclass(frozen=True)
class Measured:
    """What the appraisal takes from the run's tables (all measured or inferred from data, none typed in)."""

    excess_s: tuple[float, float, float]  # the peak excess per passage: 90% low, estimate, 90% high
    peak_passages_per_day: float  # buses the timetable schedules through the street at peak on a working day
    working_days: int  # in the reference year, without the city's holidays
    attribution: dict[str, tuple[float, float, float]]  # option id -> low, central, high
    metres: dict[str, float]  # option id -> metres of parking strip removed (one side, in its sections)
    passages: dict[str, tuple[float, float]]  # option id -> passages a year while it is in force: (at peak, other)
    passages_year: float  # every passage of the year
    offpeak_ratio: float | None = None  # off-peak excess co-presence ÷ peak, where buses meet (``offpeak_ratio``)
    offpeak_scale: dict[str, float] = dataclasses.field(default_factory=dict)  # option id -> ``offpeak_scale`` (absent: 1)
    passages_all: tuple[float, float] = (0.0, 0.0)  # every passage of the year: (at peak, other)
    offpeak_scale_all: float = 1.0  # ``offpeak_scale`` for every passage
    days: dict[str, int] = dataclasses.field(default_factory=dict)  # days of each timetable kind in the reference year
    alternative_attribution: dict[str, tuple[float, float, float]] = dataclasses.field(
        default_factory=dict
    )  # alternative id -> its sections' share
    km_after: float = 0.0  # km the buses run after the street, passage-weighted (``downstream_km``): where others board
    inv_headway: tuple[float, float] = (
        0.0,
        0.0,
    )  # 1 / the gap to the next bus of the same route, passage-weighted: (at peak, other), per s
    meet_share: float | None = None  # passages at peak that meet an oncoming bus beyond chance, where they demonstrably meet
    # the delay stage's day resamples (``delay_replicates``): the peak excess on the whole stretch, and each option's
    # shares (low, central, high) computed from the same resampled days, so the simulation keeps their joint uncertainty
    excess_replicates: np.ndarray | None = None
    attribution_replicates: dict[str, np.ndarray] = dataclasses.field(default_factory=dict)  # option id -> (3, resamples)


def working_days(year: int, holidays: list[dt.date]) -> int:
    """Monday to Friday in ``year``, without the holidays that fall on them."""
    first, off = dt.date(year, 1, 1), set(holidays)
    days = (first + dt.timedelta(days=i) for i in range((dt.date(year + 1, 1, 1) - first).days))
    return sum(1 for d in days if d.weekday() < 5 and d not in off)


def day_counts(year: int, holidays: list[dt.date]) -> dict[str, int]:
    """Days of ``year`` by the timetable they run: working days, Saturdays, and Sundays with the holidays (a holiday
    runs the Sunday timetable)."""
    first, off = dt.date(year, 1, 1), set(holidays)
    out = dict.fromkeys(DAY_KINDS, 0)
    for i in range((dt.date(year + 1, 1, 1) - first).days):
        d = first + dt.timedelta(days=i)
        out["sunday" if d in off or d.weekday() == 6 else "saturday" if d.weekday() == 5 else "working"] += 1
    return out


def passages(hourly: pd.DataFrame, days: dict[str, int], option: Option | None, peak_hours: list[int]) -> tuple[float, float]:
    """Passages a year (at peak, at other times) in the hours and days ``option`` is in force (None: always).

    ``hourly`` has a row per day kind and clock hour with the passages the timetable schedules on a representative day
    of that kind (columns ``day_kind``, ``hour``, ``passages``). The peak is ``peak_hours`` on working days."""
    a, b = option.hours if option else (0, 24)
    kinds = ("working",) if option and option.days == "working" else DAY_KINDS
    peak = other = 0.0
    for r in hourly.itertuples():
        if r.day_kind not in kinds or not a <= r.hour < b:
            continue
        n = r.passages * days[r.day_kind]
        if r.day_kind == "working" and r.hour in peak_hours:
            peak += n
        else:
            other += n
    return peak, other


def offpeak_scale(hourly: pd.DataFrame, days: dict[str, int], option: Option | None, peak_hours: list[int]) -> float:
    """How much of an option's off-peak passages to count at the full off-peak excess, when buses meet less often on
    days with fewer of them: each passage on a Saturday or a Sunday counts at that day's passages ÷ a working day's
    (meetings per passage scale with the buses coming the other way). 1 where there is no off-peak passage."""
    daily = hourly.groupby("day_kind").passages.sum()
    work = float(daily.get("working", 0))
    if work <= 0:
        return 1.0
    a, b = option.hours if option else (0, 24)
    kinds = ("working",) if option and option.days == "working" else DAY_KINDS
    other = weighted = 0.0
    for r in hourly.itertuples():
        if r.day_kind not in kinds or not a <= r.hour < b or (r.day_kind == "working" and r.hour in peak_hours):
            continue
        n = r.passages * days[r.day_kind]
        other += n
        weighted += n * min(float(daily.get(r.day_kind, 0)) / work, 1.0)
    return weighted / other if other else 1.0


def attribution_coefficients(by_part: pd.DataFrame, copresence: pd.DataFrame, blocks: list[str], significance: float) -> np.ndarray:
    """What an option widening the narrow sections of ``blocks`` removes, as weights on each part's excesses: an array
    (bound: low, central, high) × (excess: all, of the buses heading towards increasing s, of the others) × part.

    Low: the excess inside the widened sections. Central: also the junctions next to them where buses demonstrably
    give way to oncoming ones. High: also the other junctions next to them. A bus held at a junction is held for the
    section it is about to enter, so a junction counts only for the buses heading into a widened section: all of it
    when the sections on both sides are widened, else the share of the passages that head that way times their excess
    (``delay.by_part``). Which parts count is read from the point estimates; the weights then apply to any resample."""
    parts = by_part.reset_index(drop=True)
    peak = copresence[copresence.period == "peak"].set_index("part")
    narrow = parts.narrow.astype(bool)
    widened = {i for i in parts.index if narrow[i] and parts.block[i] in blocks}
    gaps = [i for i in parts.index if not narrow[i] and ((i - 1) in widened or (i + 1) in widened)]
    giving_way = {i for i in gaps if parts.part[i] in peak.index and p_value(peak.loc[parts.part[i]]) < significance}
    w = np.zeros((3, 3, len(parts)))
    for i in widened:
        w[:, 0, i] = 1.0
    for i in gaps:
        before, after = (i - 1) in widened, (i + 1) in widened
        up = float(parts.peak_share_ascending[i]) if "peak_share_ascending" in parts and pd.notna(parts.peak_share_ascending[i]) else 0.0
        col, weight = (0, 1.0) if before and after else (1, up) if after else (2, 1 - up)  # after: heading towards increasing s
        for bound in (1, 2) if i in giving_way else (2,):
            w[bound, col, i] = weight
    return w


def apply_attribution(w: np.ndarray, x: np.ndarray, up: np.ndarray, down: np.ndarray) -> np.ndarray:
    """The shares (low, central, high) the weights ``w`` give for part excesses ``x``, ``up`` and ``down`` (each a part
    vector, or one row per resample): of the sum of the parts' excesses, each cut to [0, 1] and kept in order. A
    direction with no bus (NaN) removes nothing."""
    x, up, down = (np.nan_to_num(np.atleast_2d(np.asarray(v, dtype=float))) for v in (x, up, down))
    total = x.sum(axis=1)
    with np.errstate(divide="ignore", invalid="ignore"):
        shares = np.stack([(x @ w[b, 0] + up @ w[b, 1] + down @ w[b, 2]) / total for b in range(3)])
    shares = np.where(total > 0, np.clip(shares, 0.0, 1.0), 0.0)
    return np.sort(shares, axis=0)


def attribution(by_part: pd.DataFrame, copresence: pd.DataFrame, blocks: list[str], significance: float) -> tuple[float, float, float]:
    """The share of the measured excess an option widening the narrow sections of ``blocks`` can remove, at the point
    estimates (low, central, high; ``attribution_coefficients``)."""
    parts = by_part.reset_index(drop=True)
    cols = [parts.get(c, pd.Series(np.nan, index=parts.index)) for c in ("excess_s", "excess_ascending_s", "excess_descending_s")]
    lo, ce, hi = apply_attribution(attribution_coefficients(parts, copresence, blocks, significance), *cols)[:, 0]
    return (float(lo), float(ce), float(hi))


def attribution_replicates(replicates: pd.DataFrame, by_part: pd.DataFrame, copresence: pd.DataFrame, blocks: list[str],
                           significance: float) -> np.ndarray:  # fmt: skip
    """The same shares on each of the delay stage's day resamples (``delay_replicates``): (low, central, high) × resample."""
    parts = list(by_part.part)
    r = replicates[replicates.part.isin(parts)]
    mats = [r.pivot(index="replicate", columns="part", values=c).reindex(columns=parts).to_numpy(float)
            for c in ("excess_s", "excess_ascending_s", "excess_descending_s")]  # fmt: skip
    return apply_attribution(attribution_coefficients(by_part, copresence, blocks, significance), *mats)


def p_value(row: pd.Series) -> float:
    """A part's co-presence p-value: resampling whole days where the table has it (positions of one standoff are not
    independent), else the binomial one."""
    return float(row["p_value_by_day"]) if "p_value_by_day" in row.index and pd.notna(row["p_value_by_day"]) else float(row["p_value"])


def meet_share(copresence: pd.DataFrame, by_part: pd.DataFrame, significance: float) -> float | None:
    """The share of passages at peak that meet an oncoming bus beyond chance: at the gaps between narrow sections where
    the peak co-presence is significant, the positions with an oncoming bus less those chance explains, pooled. The
    delay comes in those meetings, so the excess per passage is concentrated in this share of them. None where no gap
    qualifies or the excess is not positive."""
    gaps = set(by_part.part[~by_part.narrow.astype(bool)])
    c = copresence[(copresence.part.isin(gaps)) & (copresence.period == "peak")].set_index("part")
    met = [q for q in c.index if p_value(c.loc[q]) < significance]
    n = float(sum(c.positions[q] for q in met))
    if not met or n <= 0:
        return None
    e = float(sum(c.with_oncoming_bus[q] - c.chance[q] * c.positions[q] for q in met)) / n
    return e if e > 0 else None


def headways(passings: pd.DataFrame, peak_hours: list[int]) -> tuple[float, float]:
    """1 / the scheduled gap to the next bus of the same route and direction, averaged over passages (a passenger who
    arrives at random waits, beyond half the gap, the gaps' variance ÷ twice the gap): (at peak, other hours), per s."""
    if passings.empty:
        return (0.0, 0.0)
    n = passings.assign(hour=passings.t // 3600).groupby(["route_short_name", "direction_id", "hour"]).size().rename("n").reset_index()
    out = []
    for at_peak in (True, False):
        k = n[n.hour.isin(peak_hours) == at_peak]
        out.append(float((k.n**2).sum() / (3600 * k.n.sum())) if k.n.sum() else 0.0)
    return (out[0], out[1])


def offpeak_ratio(copresence: pd.DataFrame, by_part: pd.DataFrame, significance: float) -> float | None:
    """How often oncoming buses meet off-peak relative to the peak, where they demonstrably meet: at the gaps between
    narrow sections where the peak co-presence is significant, the off-peak excess over chance ÷ the peak excess
    (pooled, cut to [0, 1]). None where no gap qualifies or the peak excess is not positive.

    The method measures the peak against the off-peak, so it cannot measure off-peak delay itself; scaling the peak
    excess by this ratio assumes the time lost per meeting is the same at both periods."""
    gaps = set(by_part.part[~by_part.narrow.astype(bool)])
    c = copresence[copresence.part.isin(gaps)]
    peak, off = c[c.period == "peak"].set_index("part"), c[c.period == "off_peak"].set_index("part")
    met = [p for p in peak.index if p in off.index and p_value(peak.loc[p]) < significance]
    if not met:
        return None

    def excess(t: pd.DataFrame) -> float | None:
        n = float(sum(t.positions[p] for p in met))
        return float(sum(t.with_oncoming_bus[p] - t.chance[p] * t.positions[p] for p in met)) / n if n > 0 else None

    e_peak, e_off = excess(peak), excess(off)
    if e_peak is None or e_off is None or not (math.isfinite(e_peak) and math.isfinite(e_off)) or e_peak <= 0:
        return None  # no positions off-peak where they meet at peak: nothing to scale by
    return min(max(e_off / e_peak, 0.0), 1.0)


def measured(tables: dict[str, pd.DataFrame], cfg: Appraisal, block_metres: dict[str, float], peak_hours: list[int], year: int,
             holidays: list[dt.date]) -> Measured:  # fmt: skip
    """The appraisal's measured inputs, from the run's tables: ``delay_summary``, ``delay_by_part``,
    ``delay_copresence``, ``passings`` (the service day), ``appraisal_passages`` (the reference week, by hour) and the
    metres of each block's sections with parking on both sides."""
    whole = tables["delay_summary"].astype({"scope": str}).set_index("scope").loc["all"]
    passings = tables["passings"]
    peak = passings[(passings.t // 3600).isin(peak_hours)]
    days = day_counts(year, holidays)
    hourly = tables["appraisal_passages"]
    parts = tables["delay_by_part"]
    narrow_blocks = sorted(set(parts.block[parts.narrow.astype(bool)]))
    reps = tables.get("delay_replicates")
    stretch: np.ndarray | None = None
    if reps is not None and len(reps) > 0:
        stretch = reps[reps.part.fillna("") == ""].sort_values("replicate").excess_s.to_numpy(float)
    joint = reps is not None and stretch is not None
    return Measured(
        excess_s=(float(whole.excess_ci90_low_s), float(whole.excess_s), float(whole.excess_ci90_high_s)),
        peak_passages_per_day=float(len(peak)),
        working_days=days["working"],
        attribution={
            o.id: attribution(tables["delay_by_part"], tables["delay_copresence"], o.blocks, cfg.significance) for o in cfg.options
        },
        metres={o.id: round(sum(block_metres.get(b, 0.0) for b in o.blocks), 1) for o in cfg.options},
        passages={o.id: passages(hourly, days, o, peak_hours) for o in cfg.options},
        passages_year=sum(passages(hourly, days, None, peak_hours)),
        offpeak_ratio=offpeak_ratio(tables["delay_copresence"], tables["delay_by_part"], cfg.significance),
        offpeak_scale={o.id: offpeak_scale(hourly, days, o, peak_hours) for o in cfg.options} if cfg.offpeak_scales_with_service else {},
        passages_all=passages(hourly, days, None, peak_hours),
        offpeak_scale_all=offpeak_scale(hourly, days, None, peak_hours) if cfg.offpeak_scales_with_service else 1.0,
        days=days,
        excess_replicates=stretch,
        attribution_replicates={
            o.id: attribution_replicates(reps, parts, tables["delay_copresence"], o.blocks, cfg.significance) for o in cfg.options
        }
        if reps is not None and joint
        else {},
        alternative_attribution={
            alt.id: attribution(tables["delay_by_part"], tables["delay_copresence"], alt.blocks or narrow_blocks, cfg.significance)
            for alt in cfg.alternatives
        },
        km_after=float(tables["downstream_km"].km_after.mean()) if len(tables.get("downstream_km", [])) else 0.0,
        inv_headway=headways(passings, peak_hours),
        meet_share=meet_share(tables["delay_copresence"], tables["delay_by_part"], cfg.significance),
    )


# --- the model ---------------------------------------------------------------------------------------------------------
def central(cfg: Appraisal, m: Measured) -> dict[str, float]:
    """Every input at its central value, keyed as ``evaluate`` reads them."""
    return {k: v[1] for k, v in ranges(cfg, m).items()}


def ranges(cfg: Appraisal, m: Measured) -> dict[str, tuple[float, float, float]]:
    """Every input's low, central and high value."""
    r = {k: (v.low, v.central, v.high) for k, v in cfg.parameters.items()}
    r["excess_s"] = m.excess_s
    if cfg.offpeak_from_copresence and "offpeak_s" in r and m.offpeak_ratio is not None:
        lo, _, hi = r["offpeak_s"]
        r["offpeak_s"] = (lo, round(min(max(m.excess_s[1] * m.offpeak_ratio, lo), hi), 1), hi)
    r |= {f"attribution_{o}": a for o, a in m.attribution.items()}
    return r


def layer(p: dict[str, Any], name: str) -> dict[str, Any]:
    """The inputs ``evaluate`` reads for a layer: the core switches every mechanism off; a mechanism the case does not
    configure is off in both; an input that only serves a mechanism the case leaves out takes a neutral value."""
    q = dict(p)
    for k, off in MECHANISMS.items():
        if name == "core" or k not in q:
            q[k] = off
    for k, default in (COMPANIONS | OPTIONAL).items():
        if k not in q:  # only where the case leaves the mechanism out (``config.MECHANISM_NEEDS``)
            q[k] = q[default] if isinstance(default, str) else default
    return q


def _num(x: Any) -> Any:
    """A scalar stays a float; an array of draws stays an array."""
    return float(x) if np.ndim(x) == 0 else x


def _ratio(a: Any, b: Any) -> Any:
    """a / b, and 0 where b is 0 (no passenger, no saving per passenger)."""
    b = np.asarray(b, dtype=float)
    return np.where(b > 0, np.asarray(a, dtype=float) / np.where(b > 0, b, 1.0), 0.0)


def _div(a: Any, b: Any) -> Any:
    """a / b, with ±inf (or NaN for 0/0) where b is 0 instead of an error: an option that costs nothing still has a
    net present value."""
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.asarray(a, dtype=float) / np.asarray(b, dtype=float)


def rate_pct(r: float) -> float:
    """A discount rate as a percentage, to a tenth (0.035 → 3.5)."""
    return round(100 * r, 1)


def rate_column(r: float) -> str:
    """The results column of the net present value at the tested rate ``r`` (``npv_at_3pct``, ``npv_at_3p5pct``): a
    name ``check-doc`` references can quote, so the decimal point is written ``p``."""
    return f"npv_at_{rate_pct(r):g}pct".replace(".", "p")


def downstream(
    p: dict[str, Any], m: Measured, share: Any, peak_y: float, other_y: float, scale: float, comply: Any
) -> tuple[Any, Any, Any]:
    """(extended) The passengers who board after the street, on ``m.km_after`` km of route: ``downstream_boarders`` ×
    the passengers on board × those km ÷ the average trip (``trip_km``) a passage. They are not on the bus in the
    street, so they lose none of its time on board; they lose at the stop. Returns (passenger-hours a year, value, the part of
    the value that comes from uneven gaps).

    * Those who time their arrival to the timetable (``downstream_timed``; most, at gaps of a quarter of an hour or
      more) wait for a late bus: the share of the delay they could not foresee (``unexpected_share``), weighted as
      lateness. The delay they can foresee they plan around.
    * Those who arrive at random wait half the gap plus the gaps' variance ÷ twice the gap. A delay that hits some
      passages and not others makes the gaps uneven (buses bunch): two consecutive buses delayed independently add
      twice the delay's variance to the gaps' variance, so each such passenger waits the variance ÷ the gap longer,
      weighted as waiting (``wait_weight``). The delay comes in meetings, a share ``m.meet_share`` of passages at peak,
      so its variance is (1 − q) ÷ q × the excess²; removing a share s of it removes that × (2s − s²)."""
    zero = 0.0 * share
    on = p.get("downstream_boarders", 0.0)
    if not m.km_after or (np.isscalar(on) and on == 0):  # switched off (the core) or not measured
        return zero, zero, zero
    per_rider = p["downstream_boarders"] * m.km_after / p["trip_km"]
    timed = p["downstream_timed"]
    hours, value, bunching = zero, zero, zero
    q_peak = m.meet_share
    q_off = m.meet_share * m.offpeak_ratio if m.meet_share and m.offpeak_ratio else None
    for passages, load, excess, q, inv_h, k in ((peak_y, p["load_peak"], p["excess_s"], q_peak, m.inv_headway[0], 1.0),
                                                (other_y, p["load_offpeak"], p["offpeak_s"], q_off, m.inv_headway[1], scale)):  # fmt: skip
        boarders = passages * load * per_rider * comply
        late_s = excess * k * share * p["unexpected_share"]  # the delay a timed passenger could not plan for
        variance = (1 - q) / q * (excess * k) ** 2 * (2 * share - share**2) if q else zero  # removed from the delays
        extra_wait_s = variance * inv_h
        h_timed = boarders * timed * late_s / 3600
        h_random = boarders * (1 - timed) * extra_wait_s / 3600
        hours = hours + h_timed + h_random
        value = value + (h_timed * p["lateness_weight"] + h_random * p["wait_weight"]) * p["vot"]
        bunching = bunching + h_random * p["wait_weight"] * p["vot"]
    return hours, value, bunching


def evaluate(o: Option, p: dict[str, Any], m: Measured, cfg: Appraisal, rate: float | None = None) -> dict[str, Any]:
    """One option's yearly flows, present values, net present value and benefit-cost ratio for inputs ``p`` (pass them
    through ``layer``). Every input may be a number or an array of draws: the arithmetic is the same."""
    r = cfg.discount_rate if rate is None else rate
    years = np.arange(1, cfg.horizon_years + 1)
    annuity = float(np.sum((1 + r) ** -years.astype(float)))
    g = p["income_growth"]

    def growing(kind: str) -> Any:
        """The present value of 1 a year whose unit value grows with income at the elasticity of ``kind``."""
        return sum((1 + g) ** (GROWTH[kind] * t) / (1 + r) ** t for t in range(1, cfg.horizon_years + 1))

    comply = p[o.compliance]
    peak_y, other_y = m.passages[o.id]
    share_removed = p[f"attribution_{o.id}"]  # where the time is lost along the stretch: the same at every hour
    # (extended) part of the excess at the junctions next to the widened sections where buses are not held by oncoming
    # buses: buses held by oncoming cars, vans and trucks, which the widening also lets pass (``other_vehicle_share``)
    _, ce, hi = m.attribution.get(o.id, (0.0, 0.0, 0.0))
    # (the increment stops at the high bound; a share already above it, as a switching-value search tries, stays as it is)
    share_removed = share_removed + np.minimum(p.get("other_vehicle_share", 0.0) * max(hi - ce, 0.0), np.maximum(hi - share_removed, 0.0))
    peak_bh = p["excess_s"] * share_removed * peak_y / 3600 * comply
    other_bh = p["offpeak_s"] * share_removed * other_y * m.offpeak_scale.get(o.id, 1.0) / 3600 * comply
    bus_hours = peak_bh + other_bh
    on_board_h = peak_bh * p["load_peak"] + other_bh * p["load_offpeak"]
    passenger_hours = on_board_h * p.get("downstream", 1.0)
    late = 1 - (1 - p["unexpected_share"]) * (1 - p["transfer_share"])  # the share of their time weighted as lateness
    weight = p["time_weight"] + (p["lateness_weight"] - p["time_weight"]) * late
    time_value = passenger_hours * p["vot"] * weight
    operator_value = bus_hours * p["bus_cost_h"]
    car_hours = bus_hours * p["cars_behind"] * p["car_occupancy"]
    traffic_value = car_hours * p["vot"] * p["time_weight"]
    riders = peak_y * p["load_peak"] + other_y * p["load_offpeak"]
    saved_s = _ratio(3600 * on_board_h, riders)  # seconds saved per passenger on these buses
    new_riders = p["elasticity_ivt"] * saved_s / (p["journey_min"] * 60) * riders
    new_rider_value = 0.5 * new_riders * saved_s / 3600 * p["vot"] * p["time_weight"]  # the rule of a half
    external_value = new_riders * p["diversion_car"] * p["trip_km"] * p["external_cost_pkm"]
    in_force = (peak_y + other_y) / m.passages_year if m.passages_year else 0.0
    damage_value = p["damage_year"] * share_removed * in_force * comply
    downstream_h, downstream_value, bunching_value = downstream(
        p, m, share_removed, peak_y, other_y, m.offpeak_scale.get(o.id, 1.0), comply
    )
    benefit = time_value + operator_value + traffic_value + new_rider_value + external_value + damage_value + downstream_value
    places = m.metres[o.id] / p["stall_m"]
    share = p[o.parking_share] if o.parking_share else 1.0
    # those who find no place nearby pay for one elsewhere and walk from it; where that car park has room to spare,
    # what they pay is a transfer to its operator, not a cost to society
    elsewhere = p["car_value"] + p["carpark_walk"]
    displaced = places * p["occupancy"] * share * comply
    parking_private = displaced * (p["room_nearby"] * p["walk_cost"] + (1 - p["room_nearby"]) * elsewhere)
    carpark_revenue = displaced * (1 - p["room_nearby"]) * p["spare_capacity"] * p["car_value"]
    parking = parking_private - carpark_revenue
    # (extended) those who find a space nearby drive round for it: the external costs of those kilometres, per vehicle-km
    # taken as per passenger-km × people per car
    cruising = displaced * p["room_nearby"] * p.get("cruise_km_day", 0.0) * 365 * p["external_cost_pkm"] * p["car_occupancy"]
    external_value -= cruising
    benefit -= cruising
    enforcement = p["enforcement_year"] if (o.days != "all" or o.hours != (0, 24)) else 0.0 * comply
    marking = m.metres[o.id] * p["marking_cost_m"]
    works = o.signs * p["sign_cost"] + marking + p["calming_cost"]
    repaints = range(cfg.repaint_every_years, cfg.horizon_years + 1, cfg.repaint_every_years)
    repaint_pv = sum(0.5 * marking * (1 + r) ** -t for t in repaints)  # half the marking, every few years
    pv_time, pv_traffic, pv_new, pv_downstream = (
        x * growing("time") for x in (time_value, traffic_value, new_rider_value, downstream_value)
    )
    pv_operator, pv_external, pv_damage = operator_value * growing("operator"), external_value * growing("external"), damage_value * annuity
    pv_benefit = pv_time + pv_operator + pv_traffic + pv_new + pv_external + pv_damage + pv_downstream
    pv_parking = parking * growing("parking")
    pv_works, pv_enforcement = works + repaint_pv, enforcement * annuity
    pv_public = pv_works + pv_enforcement
    pv_cost = pv_parking + pv_public
    flows = {
        "bus_hours": bus_hours,
        "passenger_hours": passenger_hours,
        "riders": riders,
        "saved_s_per_passenger": saved_s,
        "new_riders": new_riders,
        "car_hours": car_hours,
        "time_value": time_value,
        "downstream_hours": downstream_h,
        "downstream_value": downstream_value,
        "downstream_bunching_value": bunching_value,
        "operator_value": operator_value,
        "traffic_value": traffic_value,
        "new_rider_value": new_rider_value,
        "external_value": external_value,
        "cruising_year": cruising,
        "damage_value": damage_value,
        "benefit_year": benefit,
        "places": places,
        "parking_year": parking,
        "parking_private_year": parking_private,
        "carpark_revenue_year": carpark_revenue,
        "enforcement_year": enforcement,
        "works": works,
        "pv_benefit": pv_benefit,
        "pv_cost": pv_cost,
        "pv_time": pv_time,
        "pv_downstream": pv_downstream,
        "pv_downstream_bunching": bunching_value * growing("time"),
        "pv_operator": pv_operator,
        "pv_traffic": pv_traffic,
        "pv_new_riders": pv_new,
        "pv_external": pv_external,
        "pv_damage": pv_damage,
        "pv_parking": pv_parking,
        "pv_parking_private": parking_private * growing("parking"),  # what those who lose a place bear
        "pv_carpark_revenue": carpark_revenue * growing("parking"),  # the part of it that is a transfer to car parks
        "calming": p["calming_cost"],
        "pv_works": pv_works,
        "pv_enforcement": pv_enforcement,
        "pv_public": pv_public,
        "npv": pv_benefit - pv_cost,
        "bcr": _div(pv_benefit, pv_cost),
        # the DfT's ratio: the parking lost is a disbenefit to its users, the cost is what the public budget pays
        "bcr_budget": _div(pv_benefit - pv_parking, pv_public),
    }
    return {k: _num(v) for k, v in flows.items()}


def switching_value(f: Callable[[float], float], lo: float, hi: float) -> float | None:
    """The input value in [lo, hi] at which ``f`` (the net present value) changes sign, by bisection; None if it does
    not change sign there."""
    a, b, fa, fb = lo, hi, f(lo), f(hi)
    if fa == 0:
        return lo
    if fa * fb > 0:
        return None
    for _ in range(80):
        mid = (a + b) / 2
        fm = f(mid)
        if fa * fm <= 0:
            b = mid
        else:
            a, fa = mid, fm
    return (a + b) / 2


def search_domain(key: str, lo: float, hi: float, cfg: Appraisal) -> tuple[float, float]:
    """Where to look for input ``key``'s switching value: a share (``is_share``) within [0, 1], whatever its range; a
    yearly rate (``RATES``) within (−99%, +100%) a year, below which a unit value would turn negative; any other
    quantity, which is never negative, from a hundredth of its low value (never 0: a length divides) to 20 times its
    high value."""
    if is_share(key, cfg):
        return 0.0, 1.0
    if key in RATES:
        return -0.99, 1.0
    span = max(abs(lo), abs(hi), 1.0) * 20
    if lo < 0:
        return -span, span
    return (lo / 100 if lo > 0 else 0.0), span


def is_share(key: str, cfg: Appraisal) -> bool:
    """Whether the model reads ``key`` as a share of a whole (0 to 1): what it means, not the range a case gives it."""
    named = {ref for o in cfg.options for ref in (o.parking_share, o.compliance) if ref}
    return key in SHARES or key in named or key.startswith("attribution_")


def option_inputs(o: Option, cfg: Appraisal, name: str = "extended") -> list[str]:
    """The inputs an option's value depends on in a layer: the parking share and compliance it names, the shared ones
    and, in the extended layer, the configured mechanisms and their companions."""
    shared = ["excess_s", f"attribution_{o.id}", "load_peak", *(["downstream"] if "downstream" in cfg.parameters else []), "vot", "time_weight", "bus_cost_h", "stall_m", "occupancy",
              "car_value", "sign_cost", "marking_cost_m"]  # fmt: skip
    timed = o.days != "all" or o.hours != (0, 24)
    own = ([o.parking_share] if o.parking_share else []) + [o.compliance] + (["enforcement_year"] if timed else [])
    extra = [k for k in [*MECHANISMS, *COMPANIONS] if k in cfg.parameters] if name == "extended" else []
    growth = ["income_growth"] if "income_growth" in cfg.parameters and name == "core" else []
    return shared + own + growth + extra


def pert(rng: np.random.Generator, lo: float, mode: float, hi: float, size: int) -> np.ndarray:
    """Draws from the PERT distribution on [lo, hi] with its mode at ``mode``: a beta distribution with
    α = 1 + 4 (mode − lo)/(hi − lo) and β = 1 + 4 (hi − mode)/(hi − lo), so the mean is (lo + 4 mode + hi)/6.

    The usual distribution for a three-point estimate in project risk analysis: unlike the triangular one, it keeps
    most of its weight near the central value, so a long range on one side (a place worth up to a garage's rent) does
    not drag the mean far from the value the evidence points to."""
    if hi == lo:
        return np.full(size, mode)
    a = 1 + 4 * (mode - lo) / (hi - lo)
    b = 1 + 4 * (hi - mode) / (hi - lo)
    return lo + (hi - lo) * rng.beta(a, b, size)


def interval_draws(rng: np.random.Generator, lo: float, mode: float, hi: float, size: int) -> np.ndarray:
    """Draws of a measured quantity whose 90% interval is [lo, hi] around its estimate: a two-piece normal with the
    interval's ends at its 5th and 95th percentiles, cut at 0 (removing parking cannot make the buses slower).

    A 90% interval is not a range the quantity stays inside: drawing it as PERT bounds would leave out the 10% of
    the resamples outside it and understate the spread of the one input that is measured."""
    z = rng.standard_normal(size)
    x = mode + np.where(z < 0, (mode - lo) / Z90, (hi - mode) / Z90) * z
    return np.maximum(x, 0.0)


def draws(cfg: Appraisal, m: Measured) -> dict[str, np.ndarray]:
    """``cfg.draws`` draws of every input (fixed seed).

    * The measured excess and the options' shares of it (``attribution_<id>``) come, together, from the delay stage's
      day resamples (``m.excess_replicates``, ``m.attribution_replicates``): each draw takes one resample, so the
      sampling uncertainty of the stretch, of its parts and of each direction is carried jointly. Within a resample,
      which junctions count is one uncertainty about the street, the same for every option: a position t, PERT on
      [−1, 1] with its mode at 0, puts each option's share at its central value at 0, toward its low bound below 0 and
      toward its high bound above. With the same resample and the same t, an option that widens more sections removes
      more. Without resamples, the excess is drawn from its 90% interval (``interval_draws``) and the shares from their
      bounds, with a common rank.
    * Every other input is drawn from its PERT distribution. Inputs that ``cfg.correlations`` pairs are then reordered
      so their ranks follow a correlated normal pair (Iman-Conover): each keeps its own distribution, and the two move
      together; an input drawn from the resamples stays as drawn, and its partner follows its ranks."""
    rng = np.random.default_rng(cfg.seed)
    rg = ranges(cfg, m)
    joint = (
        m.excess_replicates is not None and len(m.excess_replicates) > 0 and set(m.attribution_replicates) == {o.id for o in cfg.options}
    )
    d: dict[str, np.ndarray] = {}
    for k, (lo, c, hi) in sorted(rg.items()):
        if joint and (k == "excess_s" or k.startswith("attribution_")):
            continue
        d[k] = (interval_draws if k in MEASURED_INTERVALS else pert)(rng, lo, c, hi, cfg.draws)
    anchored: set[str] = set()
    if joint:
        assert m.excess_replicates is not None
        pick = rng.integers(0, len(m.excess_replicates), cfg.draws)
        d["excess_s"] = np.maximum(m.excess_replicates[pick], 0.0)
        t = pert(rng, -1.0, 0.0, 1.0, cfg.draws)
        d[POSITION] = t  # which junctions count: one uncertainty for every option, valued once (``value_of_information``)
        for o in cfg.options:
            lo, ce, hi = m.attribution_replicates[o.id][:, pick]
            d[f"attribution_{o.id}"] = np.where(t < 0, ce + t * (ce - lo), ce + t * (hi - ce))
        anchored = {"excess_s"} | {f"attribution_{o.id}" for o in cfg.options}
    for pair in cfg.correlations:
        z1 = rng.standard_normal(cfg.draws)
        z2 = pair.rho * z1 + np.sqrt(1 - pair.rho**2) * rng.standard_normal(cfg.draws)
        a, b = (pair.a, pair.b) if pair.b not in anchored else (pair.b, pair.a)
        if a in anchored:  # keep the resampled draws as they are; the partner follows their ranks
            z1 = np.sort(z1)[np.argsort(np.argsort(d[a]))]
            z2 = pair.rho * z1 + np.sqrt(1 - pair.rho**2) * rng.standard_normal(cfg.draws)
            d[b] = np.sort(d[b])[np.argsort(np.argsort(z2))]
            continue
        for key, z in ((a, z1), (b, z2)):
            d[key] = np.sort(d[key])[np.argsort(np.argsort(z))]
    if not joint:
        shares = sorted(k for k in d if k.startswith("attribution_"))
        if shares:
            rank = np.argsort(np.argsort(rng.standard_normal(cfg.draws)))
            for k in shares:
                d[k] = np.sort(d[k])[rank]
    return d


def simulate(cfg: Appraisal, m: Measured, d: dict[str, np.ndarray], name: str) -> pd.DataFrame:
    """Net present value of every option in each draw of ``d``, in a layer. The same draws serve every option, so the
    options are compared on the same uncertain world."""
    q = layer(d, name)
    return pd.DataFrame({o.id: np.broadcast_to(evaluate(o, q, m, cfg)["npv"], (cfg.draws,)) for o in cfg.options})


def value_of_information(sims: pd.DataFrame, d: dict[str, np.ndarray], bins: int = 20) -> pd.DataFrame:
    """How much knowing each input before deciding is worth: the expected value of partial perfect information.

    The decision is to do the best option or nothing. Without more information it is worth max(0, best mean NPV);
    knowing input k exactly, the decision is taken for each value of k, worth the mean of max(0, best mean NPV given
    k). The difference, never negative, is estimated by cutting the draws into ``bins`` groups of equal size by k. The
    expected value of perfect information (all inputs known) bounds them all."""
    base = max(0.0, float(sims.mean().max()))
    evpi = float(np.maximum(sims.max(axis=1), 0).mean()) - base
    rows = [{"input": "(all)", "evppi": evpi}]
    for k, x in sorted(d.items()):
        if np.ptp(x) == 0 or (POSITION in d and k.startswith("attribution_") and k != POSITION):
            continue  # the options' shares are one uncertainty: valued once, by its common position
        group = pd.Series(pd.qcut(pd.Series(x).rank(method="first"), bins, labels=False), index=sims.index)
        informed = float(np.maximum(sims.groupby(group).mean().max(axis=1), 0).mean())
        rows.append({"input": k, "evppi": max(informed - base, 0.0)})
    out = pd.DataFrame(rows)
    return out.sort_values("evppi", ascending=False, kind="stable").reset_index(drop=True)


def distribution(cfg: Appraisal, m: Measured, c: dict[str, float]) -> pd.DataFrame:
    """Who gains and who loses a year, per option, at the central values of the extended layer."""
    q = layer(c, "extended")
    annuity = float(np.sum((1 + cfg.discount_rate) ** -np.arange(1, cfg.horizon_years + 1, dtype=float)))
    rows = []
    for o in cfg.options:
        e = evaluate(o, q, m, cfg)
        works_year = e["pv_works"] / annuity  # the works and their repainting, as a yearly equivalent
        rows += [
            {"option": o.id, "group": "passengers", "people": e["riders"], "quantity": e["passenger_hours"], "unit": "h", "value": e["time_value"]},
            {"option": o.id, "group": "operator", "people": None, "quantity": e["bus_hours"], "unit": "bus-h", "value": e["operator_value"]},
            {"option": o.id, "group": "downstream_passengers", "people": None, "quantity": e["downstream_hours"], "unit": "h", "value": e["downstream_value"]},
            {"option": o.id, "group": "drivers_behind", "people": None, "quantity": e["car_hours"], "unit": "h", "value": e["traffic_value"]},
            {"option": o.id, "group": "new_passengers", "people": e["new_riders"], "quantity": None, "unit": "", "value": e["new_rider_value"]},
            {"option": o.id, "group": "society", "people": None, "quantity": None, "unit": "", "value": e["external_value"] + e["cruising_year"]},
            {"option": o.id, "group": "cruising", "people": None, "quantity": None, "unit": "", "value": -e["cruising_year"]},
            {"option": o.id, "group": "vehicle_owners", "people": None, "quantity": None, "unit": "", "value": e["damage_value"]},
            {"option": o.id, "group": "parkers", "people": e["places"], "quantity": e["places"], "unit": "places", "value": -e["parking_private_year"]},
            {"option": o.id, "group": "car_parks", "people": None, "quantity": None, "unit": "", "value": e["carpark_revenue_year"]},
            {"option": o.id, "group": "public_bodies", "people": None, "quantity": None, "unit": "", "value": -(e["enforcement_year"] + works_year)},
        ]  # fmt: skip
    return pd.DataFrame(rows)


def vfm_category(bcr_budget: float, npv: float) -> str:
    """The DfT value-for-money category of a benefit-cost ratio to the public budget (``very_poor`` below 0)."""
    if npv < 0 and bcr_budget < 0:
        return "very_poor"
    return next((name for name, low in VFM_CATEGORIES if bcr_budget >= low), "very_poor")


def bridge(cfg: Appraisal, m: Measured, c: dict[str, float]) -> pd.DataFrame:
    """From the core's NPV to the extended layer's, one mechanism at a time (in the order of ``MECHANISMS``), at central
    values: how much of the difference each mechanism makes. With the interactions between them, a step depends on the
    ones before it; the order is fixed so the table is the same in every run."""
    rows = []
    for o in cfg.options:
        q = layer(c, "core")
        npv = float(evaluate(o, q, m, cfg)["npv"])
        rows.append({"option": o.id, "step": "core", "npv": npv, "change": npv})
        for k in MECHANISMS:
            if k not in cfg.parameters:
                continue
            q = q | {k: c[k]}
            after = float(evaluate(o, q, m, cfg)["npv"])
            rows.append({"option": o.id, "step": k, "npv": after, "change": after - npv})
            npv = after
    return pd.DataFrame(rows)


def criteria_table(cfg: Appraisal) -> pd.DataFrame:
    """The effects not priced: one row per criterion, one column per option."""
    rows = []
    for c in cfg.criteria:
        row: dict[str, Any] = {"criterion": c.id, "dimension": c.dimension, "label": c.label, "indicator": c.indicator}
        row |= {o.id: c.effects.get(o.id, c.effects.get("*", "?")) for o in cfg.options}
        rows.append(row | {"grade": c.grade, "note": c.note, "source": c.source})
    return pd.DataFrame(
        rows, columns=["criterion", "dimension", "label", "indicator", *[o.id for o in cfg.options], "grade", "note", "source"]
    )


def scenarios(cfg: Appraisal, m: Measured, c: dict[str, float]) -> pd.DataFrame:
    """Each option's NPV in named scenarios: the core; the extended layer with every mechanism not yet measured (and its
    companions, and income growth) at the end of its range that is least favourable to the option (*cautious*), at its
    central value, and at the most favourable end (*favourable*), the core's values central; the central extended layer over each of ``cfg.horizons_tested`` years; and,
    where the case gives ``spare_capacity``, the core with the car parks nearby having room to spare
    (*core_car_parks_with_room*: what a displaced driver pays there is a transfer), since the core otherwise counts
    that price in full, as if they were full; and, where it gives ``room_nearby``, the core with every displaced driver
    finding a place nearby (*core_room_nearby*: each loses only the time to find it and walk, ``walk_cost``), since the
    core otherwise has none find one.
    Which end is least favourable is read input by input, first with the others central, then again at the
    combination found until none changes, so the cautious scenario is the worst combination of those ends (a local
    one: each input at the end that is worse given the others), not a probability."""
    rg = ranges(cfg, m)
    # the extended layer's mechanisms not yet measured, their companions and income growth (a projection, not a unit
    # value); the core's unit values stay central: all thirty-odd inputs at their ends at once is a corner no plausible
    # world reaches, and the simulation and the tornado already move them
    unmeasured = [k for k in [*MECHANISMS, *COMPANIONS, *OPTIONAL] if k in cfg.parameters]
    rows = []
    for o in cfg.options:
        central_q = layer(c, "extended")

        def npv(q: dict[str, Any], conf: Appraisal = cfg, opt: Option = o) -> float:
            return float(evaluate(opt, q, m, conf)["npv"])

        worst, best = dict(central_q), dict(central_q)
        for k in unmeasured:
            lo, _, hi = rg[k]
            at_lo, at_hi = npv(central_q | {k: lo}), npv(central_q | {k: hi})
            worst[k], best[k] = (lo, hi) if at_lo <= at_hi else (hi, lo)
        # an input's worse end can depend on where the others are (income growth raises a positive NPV and lowers a
        # negative one), so each end is read again at the combination found, until none changes
        for _ in range(len(unmeasured)):
            changed = False
            for k in unmeasured:
                lo, _, hi = rg[k]
                w = lo if npv(worst | {k: lo}) <= npv(worst | {k: hi}) else hi
                b = hi if npv(best | {k: hi}) >= npv(best | {k: lo}) else lo
                changed |= w != worst[k] or b != best[k]
                worst[k], best[k] = w, b
            if not changed:
                break
        rows += [
            {"option": o.id, "scenario": "core", "years": cfg.horizon_years, "npv": npv(layer(c, "core"))},
            {"option": o.id, "scenario": "cautious", "years": cfg.horizon_years, "npv": npv(worst)},
            {"option": o.id, "scenario": "central", "years": cfg.horizon_years, "npv": npv(central_q)},
            {"option": o.id, "scenario": "favourable", "years": cfg.horizon_years, "npv": npv(best)},
        ]
        if "spare_capacity" in cfg.parameters:
            # the core counts what parking elsewhere costs in full, as if the car parks were full; with room to spare
            # it is a transfer, and only the walk from them is a cost (the same assumption, at its other end)
            room = layer(c, "core") | {"spare_capacity": 1.0, "carpark_walk": c.get("carpark_walk", 0.0)}
            rows.append({"option": o.id, "scenario": "core_car_parks_with_room", "years": cfg.horizon_years, "npv": npv(room)})
        if "room_nearby" in cfg.parameters:
            # the core also counts every displaced car as paying for a place elsewhere, as if no place were free nearby;
            # with room nearby (the same assumption, at its other end) each loses only the time to find one and walk
            near = layer(c, "core") | {"room_nearby": 1.0, "walk_cost": c.get("walk_cost", 0.0)}
            rows.append({"option": o.id, "scenario": "core_room_nearby", "years": cfg.horizon_years, "npv": npv(near)})
        for h in cfg.horizons_tested:
            longer = cfg.model_copy(update={"horizon_years": h})
            rows += [
                {"option": o.id, "scenario": "core", "years": h, "npv": npv(layer(c, "core"), longer)},
                {"option": o.id, "scenario": "central", "years": h, "npv": npv(central_q, longer)},
            ]
    return pd.DataFrame(rows)


#: The conditions the off-peak break-even is shown under (``offpeak_thresholds``): name -> the extended inputs changed.
#: The parking ones are the least favourable ends of their ranges, alone and together, since they can coincide.
THRESHOLD_CONDITIONS: dict[str, dict[str, str]] = {
    "central": {},
    "no_other_mechanism": {"*": "off"},
    "no_room_nearby": {"room_nearby": "low"},
    "car_parks_full": {"spare_capacity": "low"},
    "no_room_and_car_parks_full": {"room_nearby": "low", "spare_capacity": "low"},
}


def offpeak_thresholds(cfg: Appraisal, m: Measured, c: dict[str, float]) -> pd.DataFrame:
    """For each option, the off-peak excess per passage at which its extended NPV is zero under each of
    ``THRESHOLD_CONDITIONS`` (the other inputs central; NaN where none within the search domain), and the bus time
    saved per passage, every hour of the year it is in force together, at that point: the criterion a before-and-after
    evaluation of the option can test directly. Where the option is worth it with no off-peak delay at all, the
    switching value is 0 and ``peak_excess_s`` is the evening-peak excess at which it breaks even, with none off-peak."""
    if "offpeak_s" not in cfg.parameters:
        return pd.DataFrame(columns=["option", "condition", "switching_value", "central", "npv_at_central", "peak_excess_s",
                                     "saved_s_per_passage"])  # fmt: skip
    rg, q = ranges(cfg, m), layer(c, "extended")
    lo, ce, hi = rg["offpeak_s"]
    rows = []
    for o in cfg.options:
        for name, change in THRESHOLD_CONDITIONS.items():
            base = dict(q)
            for k, end in change.items():
                if k == "*":
                    base |= {j: off for j, off in MECHANISMS.items() if j != "offpeak_s"}
                elif k in rg:
                    base[k] = rg[k][0] if end == "low" else rg[k][2]
            if any(k != "*" and k not in rg for k in change):
                continue

            def npv_at(x: float, opt: Option = o, b: dict[str, Any] = base) -> float:
                return float(evaluate(opt, b | {"offpeak_s": x}, m, cfg)["npv"])

            sv = switching_value(npv_at, *search_domain("offpeak_s", lo, hi, cfg))
            at = base | {"offpeak_s": sv}
            peak = None
            if sv is None and npv_at(0.0) > 0:
                # worth it with no off-peak delay at all: then the evening-peak excess at which it breaks even
                def npv_peak(x: float, opt: Option = o, b: dict[str, Any] = base) -> float:
                    return float(evaluate(opt, b | {"offpeak_s": 0.0, "excess_s": x}, m, cfg)["npv"])

                peak = switching_value(npv_peak, 0.0, base["excess_s"])
                if peak is not None:
                    sv, at = 0.0, base | {"offpeak_s": 0.0, "excess_s": peak}
            # what a before-and-after measurement would see at that point: bus time saved per passage, every hour together
            per = sum(m.passages[o.id])
            saved = float(evaluate(o, at, m, cfg)["bus_hours"]) * 3600 / per if sv is not None and per else None
            rows.append({"option": o.id, "condition": name, "switching_value": sv, "central": ce, "npv_at_central": npv_at(ce),
                         "peak_excess_s": peak, "saved_s_per_passage": saved})  # fmt: skip
    return pd.DataFrame(rows)


def moved(cfg: Appraisal, m: Measured, q: dict[str, Any], key: str, x: float) -> dict[str, Any]:
    """The inputs that change when ``key`` is set to ``x``, one at a time: ``key`` itself, and an input derived from it.
    Where the off-peak excess is derived from the peak excess (``offpeak_from_copresence``), it moves in proportion,
    so a switching value or a tornado bar for the peak excess does not hold a derived value fixed."""
    out: dict[str, Any] = {key: x}
    if key == "excess_s" and cfg.offpeak_from_copresence and m.offpeak_ratio is not None and q.get("offpeak_s") and m.excess_s[1]:
        out["offpeak_s"] = q["offpeak_s"] * x / m.excess_s[1]
    return out


def appraise(cfg: Appraisal, m: Measured) -> dict[str, pd.DataFrame]:
    """Every table of the appraisal (see ``docs/appraisal.md``)."""
    c, rg = central(cfg, m), ranges(cfg, m)
    results, switching, tornado, mc = [], [], [], []
    d = draws(cfg, m)
    sims = {name: simulate(cfg, m, d, name) for name in LAYERS}
    for name in LAYERS:
        q = layer(c, name)
        for o in cfg.options:
            e = evaluate(o, q, m, cfg)
            lo_a, ce_a, hi_a = m.attribution[o.id]
            results.append(
                {"layer": name, "option": o.id, "label": o.label, "metres": m.metres[o.id], "passages_peak": m.passages[o.id][0],
                 "passages_other": m.passages[o.id][1], "attribution_low": lo_a, "attribution": ce_a, "attribution_high": hi_a}
                | e
                | {"vfm": vfm_category(e["bcr_budget"], e["npv"])}
                | {rate_column(r): evaluate(o, q, m, cfg, rate=r)["npv"] for r in cfg.discount_rates_tested}
            )  # fmt: skip
            for k in option_inputs(o, cfg, name):
                lo, ce, hi = rg[k]

                def npv_at(x: float, key: str = k, opt: Option = o, base: dict[str, Any] = q) -> float:
                    return float(evaluate(opt, base | moved(cfg, m, base, key, x), m, cfg)["npv"])

                sv = switching_value(npv_at, *search_domain(k, lo, hi, cfg))
                switching.append({"layer": name, "option": o.id, "input": k, "central": ce, "switching_value": sv,
                                  "within_range": sv is not None and lo <= sv <= hi})  # fmt: skip
                if name == "extended":
                    tornado.append({"option": o.id, "input": k, "low": lo, "high": hi, "npv_at_low": npv_at(lo), "npv_at_high": npv_at(hi)})
        s = sims[name]
        # the choice includes doing nothing (NPV 0): an option is best only where it beats every other and pays
        best = s.idxmax(axis=1).where(s.max(axis=1) > 0, "")
        mc += [
            {"layer": name, "option": k, "mean": float(v.mean()), "p10": float(v.quantile(0.10)), "p50": float(v.median()),
             "p90": float(v.quantile(0.90)), "probability_positive": float((v > 0).mean()), "probability_best": float((best == k).mean())}
            for k, v in s.items()
        ]  # fmt: skip
    core = layer(c, "core")
    value_bus_hour = core["load_peak"] * core.get("downstream", 1.0) * core["vot"] * core["time_weight"] + core["bus_cost_h"]
    annuity = float(np.sum((1 + cfg.discount_rate) ** -np.arange(1, cfg.horizon_years + 1, dtype=float)))
    alternatives = []
    peak_year = m.peak_passages_per_day * m.working_days  # 0 where no bus is scheduled at peak: no time to save per passage
    for alt in cfg.alternatives:
        parking = alt.parking_m / core["stall_m"] * core["occupancy"] * core["car_value"]
        pv_cost = alt.signs * core["sign_cost"] + alt.works + (alt.yearly + parking) * annuity
        hours = pv_cost / annuity / value_bus_hour
        alternatives.append(
            {"alternative": alt.id, "label": alt.label, "parking_m": alt.parking_m, "places": alt.parking_m / core["stall_m"], "pv_cost": pv_cost,
             "value_per_bus_hour": value_bus_hour, "breakeven_bus_hours_per_year": hours,
             "breakeven_seconds_per_peak_passage": hours * 3600 / peak_year if peak_year else np.nan,
             "breakeven_seconds_per_passage": hours * 3600 / m.passages_year if m.passages_year else np.nan}
        )  # fmt: skip
        # the most it could save at peak: the measured excess its sections hold, at the central share
        removable = m.excess_s[1] * m.alternative_attribution.get(alt.id, (0.0, 0.0, 0.0))[1]
        need = alternatives[-1]["breakeven_seconds_per_peak_passage"]
        alternatives[-1] |= {"removable_peak_s": removable, "can_pay": bool(np.isfinite(need) and need <= removable)}
    tor = pd.DataFrame(tornado, columns=["option", "input", "low", "high", "npv_at_low", "npv_at_high"])
    tor["swing"] = (tor.npv_at_high - tor.npv_at_low).abs()
    inputs = [
        {"input": k, "low": lo, "central": ce, "high": hi, "grade": cfg.parameters[k].grade, "unit": cfg.parameters[k].unit,
         "label": cfg.parameters[k].label, "source": cfg.parameters[k].source, "layer": "extended" if k in MECHANISMS or k in COMPANIONS else "core"}
        for k, (lo, ce, hi) in rg.items()
        if k in cfg.parameters
    ]  # fmt: skip
    alt_columns = ["alternative", "label", "parking_m", "places", "pv_cost", "value_per_bus_hour", "breakeven_bus_hours_per_year",
                   "breakeven_seconds_per_peak_passage", "breakeven_seconds_per_passage", "removable_peak_s", "can_pay"]  # fmt: skip
    return {
        "appraisal_inputs": pd.DataFrame(inputs),
        "appraisal_results": pd.DataFrame(results),
        "appraisal_switching": pd.DataFrame(switching),
        "appraisal_tornado": tor.sort_values(["option", "swing"], ascending=[True, False]).reset_index(drop=True),
        "appraisal_montecarlo": pd.DataFrame(mc),
        "appraisal_voi": value_of_information(sims["extended"], d),
        "appraisal_distribution": distribution(cfg, m, c),
        "appraisal_bridge": bridge(cfg, m, c),
        "appraisal_scenarios": scenarios(cfg, m, c),
        "appraisal_criteria": criteria_table(cfg),
        "appraisal_alternatives": pd.DataFrame(alternatives, columns=alt_columns),
        "appraisal_offpeak_thresholds": offpeak_thresholds(cfg, m, c),
        "appraisal_safety": safety_equivalents(cfg, m, c),
    }


def safety_equivalents(cfg: Appraisal, m: Measured, c: dict[str, float]) -> pd.DataFrame:
    """For each option, layer and crash in ``cfg.safety_references``: how many such crashes, spread evenly over the
    appraisal period, are worth the option's central NPV. The scheme's effect on crashes is not known and can go either
    way (fewer scrapes and reversing; a wider street invites higher speeds), so it is not counted; this says how large
    an effect would matter. A crash's cost grows with income like the values of time."""
    if not cfg.safety_references:
        return pd.DataFrame(columns=["option", "layer", "crash", "label", "crash_cost", "npv", "crashes_over_period", "years_per_crash"])
    per_year = present_value(cfg, c.get("income_growth", 0.0), 1.0) / cfg.horizon_years  # PV of one crash spread over the period, per crash
    rows = []
    for name in LAYERS:
        q = layer(c, name)
        for o in cfg.options:
            npv = float(evaluate(o, q, m, cfg)["npv"])
            for k, ref in cfg.safety_references.items():
                n = abs(npv) / (ref.central * per_year)
                rows.append({"option": o.id, "layer": name, "crash": k, "label": ref.label, "crash_cost": ref.central, "npv": npv,
                             "crashes_over_period": n, "years_per_crash": cfg.horizon_years / n if n else None})  # fmt: skip
    return pd.DataFrame(rows)


def present_value(cfg: Appraisal, growth: float, elasticity: float, rate: float | None = None) -> float:
    """The present value of 1 a year over the appraisal period, its unit value growing with income at ``elasticity``."""
    r = cfg.discount_rate if rate is None else rate
    return float(sum((1 + growth) ** (elasticity * t) / (1 + r) ** t for t in range(1, cfg.horizon_years + 1)))


def reroutes(cfg: Appraisal, m: Measured, c: dict[str, float], attribution_all: float, route_days: pd.DataFrame,
             detours: pd.DataFrame) -> pd.DataFrame:  # fmt: skip
    """Each reroute's value in each layer, before the cost to those who lose their stop (``mobilidados.reroute``).

    The buses that move stop meeting those coming the other way: the meetings removed are the share of the products of
    the two directions' buses a working day that goes (``route_days``). They remove that share of the excess where buses
    meet (``attribution_all``: the narrow sections and the junction where buses meet), at every hour, valued as delay
    as in ``evaluate``. The buses that move run the detour (``detours``) at ``detour_speed_kmh``, valued as ordinary time
    on board and the operator's time. Who boards or alights at the stops they no longer serve is not known: the table
    gives the boardings a day at which the extra walk (``walk_extra_min`` weighted ``access_weight``) cancels the gain."""
    rp = {k: v.central for k, v in cfg.reroute_parameters.items()}
    work = route_days[route_days.day_kind == "working"]
    up, down = float(work[work.heading > 0].passages.sum()), float(work[work.heading < 0].passages.sum())
    peak_all, other_all = m.passages_all
    rows = []
    for rr in cfg.reroutes:
        moved = route_days[route_days.key.isin(rr.moves)]
        mw = moved[moved.day_kind == "working"]
        mu, md = float(mw[mw.heading > 0].passages.sum()), float(mw[mw.heading < 0].passages.sum())
        removed = 1 - (up - mu) * (down - md) / (up * down) if up and down else 0.0
        moved_year = float(sum(r.passages * m.days.get(r.day_kind, 0) for r in moved.itertuples()))
        days_served = max((sum(m.days.get(k, 0) for k in set(g[g.passages > 0].day_kind)) for _, g in moved.groupby("key")), default=0)
        geo = detours[detours.key.isin(rr.moves)]
        detour_bh = 0.0
        for r in moved.itertuples():
            d = geo[geo.key == r.key]
            if len(d):
                detour_bh += r.passages * m.days.get(r.day_kind, 0) * float(d.detour_m.iloc[0]) / (rp["detour_speed_kmh"] / 3.6) / 3600
        for name in LAYERS:
            p = layer(c, name)
            peak_bh = p["excess_s"] * attribution_all * removed * peak_all / 3600
            other_bh = p["offpeak_s"] * attribution_all * removed * other_all * m.offpeak_scale_all / 3600
            late = 1 - (1 - p["unexpected_share"]) * (1 - p["transfer_share"])
            weight = p["time_weight"] + (p["lateness_weight"] - p["time_weight"]) * late
            on_board = (peak_bh * p["load_peak"] + other_bh * p["load_offpeak"]) * p.get("downstream", 1.0)
            _, after, _ = downstream(p, m, attribution_all * removed, peak_all, other_all, m.offpeak_scale_all, 1.0)
            saved_time = (
                on_board * p["vot"] * weight
                + (peak_bh + other_bh) * p["cars_behind"] * p["car_occupancy"] * p["vot"] * p["time_weight"]
                + after
            )
            saved_operator = (peak_bh + other_bh) * p["bus_cost_h"]
            saved_damage = p["damage_year"] * attribution_all * removed
            load = (peak_all * p["load_peak"] + other_all * p["load_offpeak"]) / (peak_all + other_all) if peak_all + other_all else 0.0
            detour_time = detour_bh * load * p.get("downstream", 1.0) * p["vot"]  # ordinary time on board: weight 1
            detour_operator = detour_bh * p["bus_cost_h"]
            g = p["income_growth"]
            time_pv, op_pv = present_value(cfg, g, GROWTH["time"]), present_value(cfg, g, GROWTH["operator"])
            pv_saved = saved_time * time_pv + saved_operator * op_pv + saved_damage * present_value(cfg, 0.0, 0.0)
            pv_detour = detour_time * time_pv + detour_operator * op_pv
            npv = pv_saved - pv_detour
            per_boarding = rp["walk_extra_min"] / 60 * rp["access_weight"] * p["vot"] * days_served * time_pv
            rows.append(
                {"reroute": rr.id, "label": rr.label, "layer": name, "moves": " + ".join(rr.moves), "moved_passages_year": moved_year,
                 "meetings_removed": removed, "delay_bus_hours_saved": peak_bh + other_bh, "detour_bus_hours": detour_bh,
                 "pv_delay_saved": pv_saved, "pv_detour": pv_detour, "npv_before_stop_access": npv,
                 "breakeven_boardings_per_day": npv / per_boarding if npv > 0 and per_boarding else 0.0}
            )  # fmt: skip
    return pd.DataFrame(rows)


def feasibility(cfg: Appraisal, without: pd.DataFrame, two_buses_m: float, two_buses_mirrors_m: float, references: list[tuple[str, float]],
                places: tuple[float, float], supply_places: dict[int, float], lang_text: Callable[..., str]) -> pd.DataFrame:  # fmt: skip
    """The feasibility checks: the width one side's parking leaves against the vehicles and the design references, the
    places removed against the parking mapped nearby, and the statements of ``cfg.notes`` (law, plans, gaps)."""
    one_side = float(without.set_index("without").loc[["L", "R"], "free_median"].min())
    rows: list[dict[str, Any]] = [
        {"dimension": "technical", "check": lang_text("width_two_buses"), "value_m": one_side, "reference_m": two_buses_m,
         "status": "ok" if one_side >= two_buses_m else "short", "grade": "I", "source": "without_parking.csv, width_budget.csv"},
        {"dimension": "technical", "check": lang_text("width_two_buses_mirrors"), "value_m": one_side, "reference_m": two_buses_mirrors_m,
         "status": "ok" if one_side >= two_buses_mirrors_m else "short", "grade": "I", "source": "without_parking.csv, width_budget.csv"},
    ]  # fmt: skip
    rows += [
        {"dimension": "technical", "check": lang_text("width_reference", ref=name), "value_m": one_side, "reference_m": value,
         "status": "ok" if one_side >= value else "short", "grade": "D", "source": "standards_comparison.csv"}
        for name, value in references
    ]  # fmt: skip
    for radius, supply in sorted(supply_places.items()):
        rows.append(
            {"dimension": "social", "check": lang_text("places_share", radius=radius), "value_m": None, "reference_m": None,
             "share_low": places[0] / supply if supply else None, "share_high": places[1] / supply if supply else None, "status": "share",
             "grade": "I", "source": lang_text("places_share_source", n=round(supply))}
        )  # fmt: skip
    rows += [
        {
            "dimension": n.dimension,
            "check": n.text,
            "value_m": None,
            "reference_m": None,
            "status": "note",
            "grade": n.grade,
            "source": n.source,
        }
        for n in cfg.notes
    ]
    columns = ["dimension", "check", "value_m", "reference_m", "share_low", "share_high", "status", "grade", "source"]
    return pd.DataFrame(rows, columns=columns)
