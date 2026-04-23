"""Generate charts.json (the full chart slate) in one place.

Run this once if you edit the inline specs below:
    python3 build_charts.py

It writes ./charts.json, which publish.py then reads.

All numbers are sourced from the draft at
https://www.peraspera.us/confessions-of-a-reformed-taiwan-theorycrafter/
unless otherwise noted in the `source-name` field of each chart.
"""

from __future__ import annotations

import json
from pathlib import Path
from textwrap import dedent

ARTICLE_URL = "https://www.peraspera.us/confessions-of-a-reformed-taiwan-theorycrafter/"
BYLINE = "Per Aspera"
DRAFT_SOURCE = {
    "source-name": "Per Aspera analysis; figures cited in article",
    "source-url": ARTICLE_URL,
    "byline": BYLINE,
}


def describe(intro: str, extra: dict | None = None) -> dict:
    out = {"intro": intro, **DRAFT_SOURCE}
    if extra:
        out.update(extra)
    return out


CHARTS: list[dict] = []


# 1. Taiwan's grip on advanced chipmaking -------------------------------------
CHARTS.append({
    "slug": "01-taiwan-chip-dominance",
    "title": "Taiwan's grip on advanced chipmaking",
    "type": "d3-bars",
    "csv": dedent("""\
        Category,Share
        Advanced logic — 3nm (TSMC),0.90
        Advanced logic — 5nm (TSMC),0.88
        Advanced packaging — CoWoS,0.82
        All Taiwanese foundries,0.70
        Global foundry revenue (TSMC),0.60
        OSAT (assembly & test),0.50
    """),
    "metadata": {
        "describe": describe(
            "Estimated share of global output or capacity sitting on one island."
        ),
        "axes": {"labels": "Category", "values": "Share"},
        "visualize": {
            "value-label-format": "0%",
            "value-label-visibility": "always",
            "base-color": "#1f4e79",
            "sort-bars": False,
            "show-value-labels": True,
        },
    },
})


# 2. US–Taiwan goods trade hit a record in 2024 --------------------------------
# 2023 values derived from stated 2024 figures and YoY growth rates in draft
# (imports 201.4 / 1.73 ≈ 116.4; exports 54.7 / 1.285 ≈ 42.6).
CHARTS.append({
    "slug": "02-us-taiwan-trade-record",
    "title": "US–Taiwan goods trade hit a record $256B in 2024",
    "type": "d3-bars-split",
    "csv": dedent("""\
        Flow,2023,2024
        US imports from Taiwan,116.4,201.4
        US exports to Taiwan,42.6,54.7
    """),
    "metadata": {
        "describe": describe(
            "US imports from Taiwan surged 73% YoY to $201.4B — the largest "
            "absolute increase of any US trading partner, driven by the AI "
            "supercycle. Exports rose 28.5% to $54.7B. Figures in $ billions."
        ),
        "axes": {"labels": "Flow"},
        "visualize": {
            "value-label-format": "$0.0'B'",
            "value-label-visibility": "always",
            "color-category": {
                "map": {"2023": "#cccccc", "2024": "#1f4e79"}
            },
            "show-value-labels": True,
        },
    },
})


# 3. US arms backlog to Taiwan -------------------------------------------------
CHARTS.append({
    "slug": "03-us-arms-backlog",
    "title": "A $32B US arms backlog — led by December 2024's record package",
    "type": "d3-bars-stacked",
    "csv": dedent("""\
        Component,Amount
        December 2024 package (largest ever),11
        Prior undelivered orders,21
    """),
    "metadata": {
        "describe": describe(
            "White House notified Congress of $11B in new Foreign Military Sales "
            "in December 2024 — HIMARS, ATACMs, self-propelled howitzers and "
            "drones — bringing the total US arms sale backlog to ~$32B. Values in $ billions."
        ),
        "axes": {"labels": "Component", "values": "Amount"},
        "visualize": {
            "value-label-format": "$0'B'",
            "value-label-visibility": "always",
            "color-category": {
                "map": {
                    "December 2024 package (largest ever)": "#b91c1c",
                    "Prior undelivered orders": "#9ca3af",
                }
            },
        },
    },
})


# 4. Fabless share of worldwide IC sales --------------------------------------
CHARTS.append({
    "slug": "04-fabless-ic-share",
    "title": "Fabless designers' share of global IC sales grew 2.5x in a decade",
    "type": "column-chart",
    "csv": dedent("""\
        Year,Fabless share of global IC sales
        2011,0.14
        2021,0.35
    """),
    "metadata": {
        "describe": describe(
            "The fabless paradigm Morris Chang predicted ate the world. Share of "
            "worldwide IC sales booked by fabless designers jumped ~2.5x between "
            "2011 and 2021."
        ),
        "axes": {"labels": "Year"},
        "visualize": {
            "value-label-format": "0%",
            "value-label-visibility": "always",
            "base-color": "#1f4e79",
        },
    },
})


# 5. Dueling defense supplementals --------------------------------------------
CHARTS.append({
    "slug": "05-defense-supplementals",
    "title": "Taiwan's dueling defense supplementals, in NT$ billions",
    "type": "d3-bars",
    "csv": dedent("""\
        Proposal,Amount (NT$B)
        Lai / DPP cabinet package,1250
        KMT + TPP counter-proposal,400
    """),
    "metadata": {
        "describe": describe(
            "President Lai's 8-year, NT$1.25T (~$40B) special defense package — "
            "intended to stand up a 'T-Dome' and nudge defense spending toward 3% "
            "of GDP — has been blocked in the Legislative Yuan by the opposition's "
            "NT$400B (~$12.5B) counter-proposal."
        ),
        "axes": {"labels": "Proposal", "values": "Amount (NT$B)"},
        "visualize": {
            "value-label-format": "0,0",
            "value-label-visibility": "always",
            "color-category": {
                "map": {
                    "Lai / DPP cabinet package": "#15803d",
                    "KMT + TPP counter-proposal": "#1d4ed8",
                }
            },
        },
    },
})


# 6. Defense spending as % of GDP ---------------------------------------------
# Current FY2025 figure widely reported around 2.45% of GDP; labeled as such.
CHARTS.append({
    "slug": "06-defense-gdp-targets",
    "title": "Taiwan's defense budget vs. the % of GDP targets being floated",
    "type": "d3-bars",
    "csv": dedent("""\
        Benchmark,Share of GDP
        Current (FY2025 budget proposal),0.0245
        Lai near-term target,0.03
        Ret. Adm. Montgomery (\"soon thereafter\"),0.035
        Trump advisors' target,0.05
    """),
    "metadata": {
        "describe": describe(
            "Senior US advisors are urging Taipei toward 5% of GDP. Retired Rear "
            "Adm. Mark Montgomery told Taiwanese lawmakers to move to 3.5% quickly "
            "and ~5% soon after. Lai's plan would move overall spending to roughly "
            "3%. Current budget proposal sits at ~2.45%."
        ),
        "axes": {"labels": "Benchmark", "values": "Share of GDP"},
        "visualize": {
            "value-label-format": "0.0%",
            "value-label-visibility": "always",
            "base-color": "#1f4e79",
            "sort-bars": False,
        },
    },
})


# 7. PLA pressure escalated 300% in 2024 --------------------------------------
CHARTS.append({
    "slug": "07-pla-pressure-index",
    "title": "PLA military pressure on Taiwan escalated ~300% in 2024",
    "type": "column-chart",
    "csv": dedent("""\
        Period,Pressure index
        Pre-2024 baseline,100
        2024,400
    """),
    "metadata": {
        "describe": describe(
            "INDOPACOM commander Adm. Sam Paparo told the Senate Armed Services "
            "Committee the PLA 'escalated military pressure against Taiwan by 300 "
            "percent in 2024,' driven by ADIZ entries and centerline crossings. "
            "Indexed here with pre-2024 baseline = 100."
        ),
        "axes": {"labels": "Period"},
        "visualize": {
            "value-label-format": "0,0",
            "value-label-visibility": "always",
            "base-color": "#b91c1c",
        },
    },
})


# 8. Road to TSMC's foundry crown ---------------------------------------------
CHARTS.append({
    "slug": "08-tsmc-road-to-crown",
    "title": "The road to TSMC's foundry crown, 1987–2024",
    "type": "tables",
    "csv": dedent("""\
        Year,Milestone
        1987,"TSMC spun out of ITRI with Philips as sole anchor investor — Intel, TI, Motorola, AMD, Panasonic and Sony had all declined."
        1990,"Dan Goldin tours the early TSMC line: 'We could not measure up in 1990 to Morris Chang.'"
        1994,"Goldin returns as NASA Administrator: 'They were pulling farther ahead.' Intel's Andy Grove wants to talk space, not survival."
        "Late 1990s","Nvidia moves GeForce production to TSMC and effectively never looks back."
        2008,"AMD spins out its fabs into what becomes GlobalFoundries — fabless goes mainstream."
        2014,"Apple moves A-series production (A8) to TSMC; by A11/A12, TSMC is the sole iPhone AP supplier."
        2018,"GlobalFoundries kills its 7nm program. Any leading-edge designer now has to take the Hsinchu road."
        2020,"Nvidia's Ampere debuts on TSMC; Hopper and Blackwell follow."
        2024,"Intel contracts Arrow Lake's compute tile to TSMC N3 — its own name, TSMC's silicon."
    """),
    "metadata": {
        "describe": describe(
            "A 37-year arc from an ITRI spin-out inside a repurposed government "
            "building to the sole maker of leading-edge compute for Nvidia, AMD, "
            "Apple, Google, Microsoft, AWS — and even Intel."
        ),
        "visualize": {
            "show-header": True,
            "striped": True,
            "header": {"bgColor": "#1f4e79", "color": "#ffffff"},
            "searchable": False,
            "sortable": False,
        },
    },
})


# 9. Gray-zone ladder ---------------------------------------------------------
CHARTS.append({
    "slug": "09-gray-zone-ladder",
    "title": "The gray-zone ladder: how pressure gets applied short of war",
    "type": "tables",
    "csv": dedent("""\
        Rung,Level,What it looks like
        1,Full invasion,"Triggers the Taiwan Relations Act and any mutual-defense language. Catastrophic and illegal."
        2,Blockade,"An act of war in its own right — cuts the island off from commerce and resupply."
        3,Quarantine,"Legally ambiguous but economically unmistakable — selective interdiction of shipping."
        4,Maritime coercion,"Coast guard boardings, AIS-spoofing 'fishing' vessels near sensor arrays, cutters rehearsing 'law enforcement' seizures."
        5,Air pressure,"PLA fighters, bombers and drones drift across old Strait centerlines daily; every ADIZ incursion must be met."
        6,Subsea interference,"PLA-linked dredgers and carriers 'accidentally' damaging subsea cables (e.g., the Hai Hong Gong 66 on the Matsu link)."
        7,"Large-scale drills","'Justice Mission'-style exercises ringing the island with live fire and rehearsing economic isolation."
        8,"Cyber & disinformation","Election-timed intrusion attempts and influence operations — plausibly deniable, persistent."
    """),
    "metadata": {
        "describe": describe(
            "From full invasion at the top to ambient, plausibly-deniable pressure "
            "at the bottom. Most of the action today lives below the threshold of war."
        ),
        "visualize": {
            "show-header": True,
            "striped": True,
            "header": {"bgColor": "#1f2937", "color": "#ffffff"},
            "searchable": False,
            "sortable": False,
        },
    },
})


# 10. The Taiwan stack, from wafers to servers --------------------------------
CHARTS.append({
    "slug": "10-taiwan-stack",
    "title": "Why the center of gravity runs through Taiwan",
    "type": "tables",
    "csv": dedent("""\
        Layer,Taiwan share,Anchor players
        Advanced logic — 3nm,~90%,TSMC
        Advanced logic — 5nm,~88%,TSMC
        Advanced packaging — CoWoS,~80–85%,TSMC (plus ASE)
        All foundry output,~70%,"TSMC, UMC, PSMC, Vanguard"
        OSAT (assembly & test),~50%,"ASE, SPIL"
        Smartphone SoC designs,~33%,MediaTek
        Display drivers,dominant,"Novatek, Himax, Raydium"
        Server ODMs,dominant,"Quanta, Inventec, Wistron, Foxconn"
        Laptop/notebook ODMs,dominant,"Quanta, Compal, Wistron, Inventec"
    """),
    "metadata": {
        "describe": describe(
            "Layer by layer: where Taiwan sits in the global digital-hardware stack. "
            "Shares are per the draft; 'dominant' = the draft's language where a "
            "precise global share is not stated."
        ),
        "visualize": {
            "show-header": True,
            "striped": True,
            "header": {"bgColor": "#1f4e79", "color": "#ffffff"},
            "searchable": False,
            "sortable": False,
        },
    },
})


def main() -> None:
    out = Path(__file__).resolve().parent / "charts.json"
    out.write_text(json.dumps(CHARTS, indent=2))
    print(f"Wrote {out} with {len(CHARTS)} chart specs.")


if __name__ == "__main__":
    main()
