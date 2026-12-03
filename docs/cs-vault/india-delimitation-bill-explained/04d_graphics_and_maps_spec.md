# Graphics, maps and seat-count specification

Every number, map and word on screen is built in the edit as a vector graphic, never by an image generator.

## Design system (CS Vault, delimitation edition)
| Token | Value | Use |
|---|---|---|
| Background | `#0E1A2B` deep navy (paper-grain texture at 6%) | all graphic plates |
| Ink | `#F2EDE4` warm off-white | text, outlines |
| Accent | `#E8A33D` saffron-amber | highlights, the women's-reservation third, "Bill" values |
| Secondary | `#2F8F83` teal-green | comparison values, second group |
| Decrease | `#C2553F` muted brick | falls / defeat only |
| Neutral | `#8A94A6` slate grey | inactive, disputed |
| Type | **Inter** (or Noto Sans) — Bold for numbers, Regular for labels; min 42 px at 1080p; max 8 words per line | |
| Motion | ease-in-out 12–18 frames; counters 1.0–1.5 s; nothing faster than 8 frames | |
| Source line | 22 px, 70% opacity, bottom-left, e.g. "Source: PRS Legislative Research" | every data graphic |

**Neutrality rules:** no party colours (saffron is used as a brand accent only, never paired with party symbols), no party symbols, no photos or drawings of politicians, no names in the cross-voting graphic. Projections are always tagged "projection"; schematics are tagged "illustration".

## Map rules (mandatory)
1. **Base map:** the official *Political Map of India* from the Survey of India (onlinemaps.surveyofindia.gov.in), traced to vector. It must show India's external boundaries exactly as the Survey of India depicts them, including the whole of Jammu & Kashmir and Ladakh. Publishing an incorrect external boundary of India is an offence under Indian law; never use a generic world-map outline.
2. **State boundaries:** from the same SoI map (28 states, 8 UTs as of 2026).
3. **Constituency layer:** Election Commission of India parliamentary-constituency maps (2008 delimitation); community shapefiles (e.g. DataMeet) are acceptable only after checking alignment to the SoI outline. Inside-state "redraw" animations that do not use real future boundaries must be tagged **illustration**.
4. Simplify lines for screen (keep shape), but never move a border. Keep islands (Andaman & Nicobar, Lakshadweep) visible.
5. Before export, check every map against the SoI reference at 200% zoom.

## Seat table (use for every seat counter)

"Now" = current Lok Sabha seats (1971 basis, 543 total). "Bill" = now × 1.5, odd counts rounded up (PRS rule) → **824 total**. Verify against the PRS annexure before locking graphics.

| State / UT | Now | Bill |
|---|---:|---:|
| Andhra Pradesh | 25 | 38 |
| Arunachal Pradesh | 2 | 3 |
| Assam | 14 | 21 |
| Bihar | 40 | 60 |
| Chhattisgarh | 11 | 17 |
| Goa | 2 | 3 |
| Gujarat | 26 | 39 |
| Haryana | 10 | 15 |
| Himachal Pradesh | 4 | 6 |
| Jharkhand | 14 | 21 |
| Karnataka | 28 | 42 |
| Kerala | 20 | 30 |
| Madhya Pradesh | 29 | 44 |
| Maharashtra | 48 | 72 |
| Manipur | 2 | 3 |
| Meghalaya | 2 | 3 |
| Mizoram | 1 | 2 |
| Nagaland | 1 | 2 |
| Odisha | 21 | 32 |
| Punjab | 13 | 20 |
| Rajasthan | 25 | 38 |
| Sikkim | 1 | 2 |
| Tamil Nadu | 39 | 59 |
| Telangana | 17 | 26 |
| Tripura | 2 | 3 |
| Uttar Pradesh | 80 | 120 |
| Uttarakhand | 5 | 8 |
| West Bengal | 42 | 63 |
| Andaman and Nicobar Islands (UT) | 1 | 2 |
| Chandigarh (UT) | 1 | 2 |
| Dadra and Nagar Haveli and Daman and Diu (UT) | 2 | 3 |
| Delhi (UT) | 7 | 11 |
| Jammu and Kashmir (UT) | 5 | 8 |
| Ladakh (UT) | 1 | 2 |
| Lakshadweep (UT) | 1 | 2 |
| Puducherry (UT) | 1 | 2 |
| **States total** | 524 | 792 (ceiling 815) |
| **UTs total** | 19 | 32 (ceiling 35) |
| **India** | **543** | **824** (ceiling 850) |
| Five southern states | 129 (23.8%) | 195 (23.7%) |

**Projection (PRS, projected 2027 population, 543 seats, no freeze; used only in Chapter 3):** Tamil Nadu 29, Kerala 14, Uttar Pradesh 92, Bihar 50.  
**People per MP vs national average (PRS, projected 2027, under the Bill):** Tamil Nadu ≈ 32% below, Bihar ≈ 22% above.  
**Votes:** April 2026: 298–230 (528 voting, 352 needed). Lok Sabha 1 Dec 2026: 363–166 (353 needed if 529 voted). Rajya Sabha 3 Dec 2026: 177–65.

## Graphic list (built in the edit)

| Scene | Time | Type | What to build | Data / notes |
|---|---|---|---|---|
| S004 | 0:10 | Vector | Split screen. Left: one MP icon above a block of person icons labelled 'Tamil Nadu MP'. Right: one MP icon above a visibly larger block labelled 'Bihar MP'. The right block keeps growing until it is about 1.8x the left. | Ratio from PRS: a TN seat represents ~32% fewer people than the national average, a Bihar seat ~22% more (projected 2027 population). On-screen: 'People per MP (projected 2027)'. Small source line: 'Source: PRS Legislative Research'. |
| S005 | 0:17 | Overlay on image | — | Overlay: a date stamp 'CENSUS 1971' in the corner (vector, typewriter font). |
| S008 | 0:31 | Map | Dark screen. The India outline fades in as a fine light line; state boundaries glow faintly. A single bright dashed line starts drawing across the country and stops halfway, blinking. | Base: official Survey of India political map outline (see 04d, Map rules). |
| S010 | 0:49 | Map | India map. 543 parliamentary constituency boundaries fade in as thin amber lines, rippling outward from the centre. | Base: official Survey of India political map outline (see 04d, Map rules). Constituency layer: ECI parliamentary constituencies (2008 delimitation), aligned to the SoI outline. Chapter card 'Chapter 1 - Drawing the Map' over the first 2 s. |
| S011 | 0:55 | Map | Constituency lines dim; each state fills with a flat tone and its current Lok Sabha seat count counts up in its centre. | Base: official Survey of India political map outline (see 04d, Map rules). Numbers: current seats per state (04d table, column 'Now'). Label '1: Seats per state'. |
| S012 | 0:59 | Map | Camera dives into Maharashtra; its 48 constituency boundaries draw themselves one by one. | Base: official Survey of India political map outline (see 04d, Map rules). Label '2: Boundaries inside each state'. |
| S014 | 1:06 | Vector | Two clean text cards slide in side by side over a dark navy paper texture. | Card 1: 'Article 82 - Lok Sabha seats readjusted after each census'. Card 2: 'Article 170 - the same for state assemblies'. Max 8 words per line. |
| S016 | 1:15 | Vector | A horizontal timeline draws left to right; four amber nodes pop in with years. | Nodes: 1952, 1963, 1973, 2002. Label 'Delimitation Commissions'. |
| S018 | 1:24 | Vector | A balance scale; equal-sized blocks of person icons appear under several MP icons; the scale settles level. | No numbers. Label: 'Roughly equal people per MP'. |
| S021 | 1:38 | Vector | Two abstract regions labelled 'Slower growth' and 'Faster growth'. Seat dots slide from the first to the second as their population bars change. | Generic diagram, no real states. Dots move left to right. |
| S022 | 1:45 | Vector | A row of state seat blocks; a padlock drops and locks them. Stamp '1971'. | Text: '42nd Amendment - 1976'. Lock icon. '1971 Census'. |
| S023 | 1:51 | Vector | Timeline: a bar runs from 1976 to 2001 under the lock. | Labels 1976 -> 2001. |
| S024 | 1:54 | Vector | The timeline bar extends from 2001 to 2026; label appears. | '84th Amendment - 2001'. Bar to '2026'. Note under: 'until the first census after 2026'. |
| S025 | 1:59 | Map | Inside one state (Karnataka), old constituency lines morph into new ones; the state's outer border stays still. | Base: official Survey of India political map outline (see 04d, Map rules). Show 'before/after 2008' constituency layers for one state (ECI). If pre-2008 layer unavailable, use a clearly labelled schematic instead of a real map. |
| S026 | 2:02 | Vector | State seat counts shown with an unchanged 'tick' beside each. | Label: 'Seats per state: unchanged'. |
| S027 | 2:06 | Overlay on footage | — | Overlay counter '543'. |
| S029 | 2:16 | Map | India map; Tamil Nadu and Kerala glow amber, the other southern states softly. | Base: official Survey of India political map outline (see 04d, Map rules). Label 'Birth rates fell earlier'. No numbers. Chapter card 'Chapter 3 - The Southern Question' over first 2 s. |
| S030 | 2:23 | Map | Camera pans north; Uttar Pradesh and Bihar glow teal. | Base: official Survey of India political map outline (see 04d, Map rules). Label 'Population grew faster'. |
| S031 | 2:26 | Map | 'What if' layer: dotted outlines; southern states' seat counters tick down, northern counters tick up. | Base: official Survey of India political map outline (see 04d, Map rules). Banner: 'What if seats followed population? (projection)'. Use only the PRS figures in the next two scenes. |
| S032 | 2:30 | Vector | A bar-chart frame builds with a source card. | Title: 'If seats followed projected 2027 population (543 seats)'. Source card: 'PRS Legislative Research'. Tag: 'Projection - not part of either Bill'. |
| S033 | 2:34 | Vector | Tamil Nadu bar shrinks from 39 to 29. | Tamil Nadu: 39 -> 29. |
| S034 | 2:38 | Vector | Kerala bar 20 -> 14; Uttar Pradesh 80 -> 92; Bihar 40 -> 50. | Kerala 20 -> 14; Uttar Pradesh 80 -> 92; Bihar 40 -> 50 (PRS). |
| S036 | 2:50 | Overlay on footage | — | Lower third: 'Joint Action Committee - Chennai, March 2025'. |
| S039 | 3:02 | Vector | People-per-MP bars: national average line; Bihar bar above the line, Tamil Nadu below. | Bihar ~22% above average; Tamil Nadu ~32% below (PRS, projected 2027). |
| S040 | 3:05 | Vector | A year counter runs 1971 -> 2026 while a bracket between the two bars widens. | No invented numbers: bracket only, tag 'illustrative'. |
| S041 | 3:08 | Overlay on footage | — | Chapter card 'Chapter 4 - April to November' over first 2 s. |
| S042 | 3:13 | Vector | A document card slides in. | Card: 'Constitution (131st Amendment) Bill - April 2026'. |
| S043 | 3:17 | Vector | '1971' card flips to '2011'. | Label: 'Seats between states: 1971 -> 2011'. |
| S044 | 3:22 | Vector | Two vote counters race up: 298 for, 230 against. | Date: '17 April 2026 - Lok Sabha'. |
| S045 | 3:25 | Vector | A horizontal threshold line slides in above the 298 bar. | — |
| S046 | 3:28 | Vector | Two condition boxes with icons appear under the line. | '1. Majority of total membership'  '2. Two-thirds of members present and voting'. Label 'Article 368'. |
| S047 | 3:35 | Vector | Threshold line labelled 352; the 298 bar stops short and turns muted red. | 'Needed: 352 (528 voting)'. 'Result: defeated'. |
| S049 | 3:42 | Vector | Three document cards slide in from the right. | Date: '30 November 2026'. |
| S050 | 3:45 | Vector | Each card highlights as it is named. | 1 'Constitution (132nd Amendment) Bill, 2026'  2 'Delimitation (Second) Bill, 2026'  3 'Union Territories Laws (Amendment) Second Bill, 2026'. |
| S051 | 3:51 | Vector | Small animation of seats moving between states (the April approach) is struck through. | Label 'April: reshuffle between states' with a strike-through. |
| S052 | 3:54 | Map | Every state pulses once and its seat counter rises by half. | Base: official Survey of India political map outline (see 04d, Map rules). Label 'Every state +50%'. Counters: 'Now' -> 'Bill' column of 04d table. |
| S053 | 3:58 | Vector | A share ring (donut) of states stays identical while it grows in size; lock icon '2051'. | Label: 'Shares between states frozen until 2051'. |
| S054 | 4:03 | Vector | Split screen: left panel '1971 Census', right panel 'Latest published Census'. | Key explainer frame - keep on screen long enough to read. |
| S055 | 4:07 | Map | Left panel active: India map with seat counts per state. | Base: official Survey of India political map outline (see 04d, Map rules). Label: '1971 -> seats per state'. |
| S056 | 4:11 | Map | Right panel active: zoom into one state, constituency boundaries redraw. | Base: official Survey of India political map outline (see 04d, Map rules). Label: 'Latest published census (now 2011) -> boundaries inside each state'. Boundaries shown as an illustrative redraw, tag 'illustration'. |
| S057 | 4:16 | Vector | A huge '850' fills the frame in amber. | Chapter card 'Chapter 5 - 850 or 824?' over first 2 s. |
| S058 | 4:21 | Vector | '850' slides up and becomes a dashed ceiling line over an empty hemicycle seat chart. | Label on line: 'Maximum allowed: 850'. |
| S059 | 4:24 | Vector | The ceiling line rises from a '550' mark to '850'. | 'Maximum: 550 -> 850'. |
| S060 | 4:29 | Vector | The ceiling splits into two labelled segments. | 'States: up to 815'  'Union Territories: up to 35'. |
| S062 | 4:37 | Vector | Hemicycle shows 543 dots; equation builds beside it. | '543 + 50% = 814.5'. |
| S063 | 4:42 | Vector | Example tile: Tamil Nadu 39 x 1.5 = 58.5 -> 59. | 'Tamil Nadu: 39 x 1.5 = 58.5 -> 59'. Note: '19 states/UTs have odd counts'. |
| S064 | 4:46 | Vector | The hemicycle fills to 824 dots; a visible gap remains below the 850 ceiling. | 'About 824 seats (PRS estimate)'  gap label '850 = ceiling'. |
| S065 | 4:51 | Map | Uttar Pradesh highlighted, counter 80 -> 120. | Base: official Survey of India political map outline (see 04d, Map rules). |
| S066 | 4:54 | Map | Tamil Nadu then Kerala highlighted with counters. | Base: official Survey of India political map outline (see 04d, Map rules). TN 39 -> 59; Kerala 20 -> 30. |
| S067 | 4:59 | Map | Andhra Pradesh, Karnataka, Kerala, Tamil Nadu and Telangana glow as one group; a group counter 129 -> 195. | Base: official Survey of India political map outline (see 04d, Map rules). |
| S068 | 5:03 | Vector | Two share rings side by side: 23.8% (now) and 23.7% (Bill). | 'Share now 23.8% (129/543)'  'Under the Bill 23.7% (195/824)'. |
| S069 | 5:06 | Overlay on image | — | Overlay: 'State assemblies +50%  |  Maximum 500 -> 650'. |
| S071 | 5:19 | Vector | A document card. | '106th Amendment, 2023 (Nari Shakti Vandan Adhiniyam)'. |
| S072 | 5:22 | Vector | Hemicycle: one-third of the dots glow amber, distributed across the chart. | 'One-third of seats reserved for women - Lok Sabha and state assemblies'. Small note: 'Not Rajya Sabha or legislative councils'. |
| S073 | 5:27 | Vector | A chain link joins two cards: 'Women's reservation' and 'Delimitation'. | — |
| S074 | 5:31 | Vector | The amber third stays lit as the hemicycle grows to about 824. | — |
| S075 | 5:34 | Vector | Timeline: 'First delimitation under the new law' -> a 15-year bar. | Bar label: '15 years'. |
| S077 | 5:45 | Vector | Card: '2011 Census - for boundaries'. | — |
| S079 | 5:55 | Vector | '2029' with a question mark that holds. | '2029?' |
| S080 | 5:58 | Vector | A vertical checklist builds, every box unticked. | Steps: 'States ratify' / 'Commission appointed' / 'Draft proposals' / 'Objections & hearings' / 'Final orders'. |
| S081 | 6:06 | Vector | Final step 'Reserved seats fixed' appears, greyed out. | — |
| S084 | 6:18 | Vector | A fictional town map ('Fictional town - illustration') made of a grid of 25 house icons in two colours. | Colours: amber vs teal (no party colours). Tag 'Fictional example'. |
| S085 | 6:23 | Vector | Boundaries draw so that teal houses are concentrated into one district. | District winners shown with small amber/teal flags (no text). |
| S086 | 6:27 | Vector | Boundaries redraw so teal houses are split across all districts; every district now goes amber. | — |
| S087 | 6:32 | Vector | Houses stay frozen while the boundaries morph back and forth; winners flip. | — |
| S088 | 6:35 | Vector | Two numbered warning cards. | '1 Old data'  '2 Who draws the lines'. |
| S090 | 6:44 | Vector | Simple flow: 'Central government' -> 'Delimitation Commission'. | — |
| S091 | 6:47 | Overlay on image | — | Overlay quote: orders 'shall not be called in question in any court' (Delimitation (Second) Bill, s.11(2)). |
| S093 | 6:57 | Vector | Heading card. | 'Safeguards in the Bill'. |
| S094 | 7:00 | Vector | Three icons appear in a row. | 'Chair: serving/former SC judge'  'Chief Election Commissioner (or nominated EC)'  'State Election Commissioner'. |
| S096 | 7:11 | Overlay on footage | — | Chapter card 'Chapter 8 - The Vote' over first 2 s. Date tag '1 December 2026'. |
| S097 | 7:17 | Vector | Vote counters: 363 for / 166 against. | 'Lok Sabha - Constitution (132nd Amendment) Bill'. |
| S098 | 7:20 | Vector | Threshold line at 353; the 363 bar clears it by a small gap. | 'Two-thirds of 529 voting = 353'. Gap label '+10'. |
| S099 | 7:23 | Overlay on footage | — | Overlay counters '177 for / 65 against'  date '3 December 2026'. |
| S100 | 7:27 | Vector | Two house icons, each gets its own tick; a 'joint sitting' icon is crossed out. | 'No joint sitting for amendments'. |
| S102 | 7:36 | Vector | Nine anonymous grey silhouettes appear under a tag 'REPORTED'. | No names, no faces, no party symbols. |
| S103 | 7:42 | Vector | The tag changes from 'REPORTED' to 'DISPUTED'; silhouettes fade to half opacity. | — |
| S104 | 7:45 | Vector | A document icon with a status line. | 'Official division list: not published (as of 2 Dec 2026)'. Re-check before release. |
| S105 | 7:51 | Vector | Card. | 'Tenth Schedule - anti-defection law'. |
| S106 | 7:54 | Vector | Flowchart starts: 'Votes against whip' -> 'Possible disqualification' with a sign 'Not automatic'. | — |
| S107 | 8:01 | Vector | A December calendar: 1 Dec circled, days 2-16 fill one by one. | 'Party may condone within 15 days' -> '16 December'. Footnote: 'Tenth Schedule, para 2(1)(b)'. |
| S109 | 8:10 | Overlay on image | — | Flowchart completes: 'Petition' -> 'Speaker decides (para 6)' -> 'Courts can review'. |
| S111 | 8:19 | Vector | A balance with 'Union' on one side and 'States' on the other. | — |
| S112 | 8:24 | Vector | Two icons light up beneath. | 'Representation of states in Parliament'  'Election of the President (Articles 54-55)'. |
| S113 | 8:26 | Vector | Card with a half-filled circle. | 'Article 368(2) proviso - ratification by at least half the states'. |
| S114 | 8:31 | Map | India map with the 28 states outlined; counter '0 of 14 needed'. | Base: official Survey of India political map outline (see 04d, Map rules). Do NOT fill any state until its ratification is confirmed; update before release. |
| S115 | 8:38 | Vector | Small assembly icon with a 'simple majority' tag. | — |
| S117 | 8:43 | Vector | Quote card. | 'Article 368(2): the President shall give his assent'. Note: 'No veto over a duly passed amendment'. |
| S118 | 8:49 | Vector | A 'road to law' graphic: Lok Sabha ✓ - Rajya Sabha ✓ - 14 states - Assent - Commission - New map. | Completed steps ticked; later steps outlined. |
| S119 | 8:54 | Vector | The road ends at 'New seats' (outlined, not filled). | — |
| S120 | 8:56 | Vector | Three question cards; first highlights. | 'Pace of state ratification'. |
| S121 | 9:00 | Vector | Second and third cards highlight. | '2011 or 2027 Census?'  'Ready before 2029?'. |
| S122 | 9:06 | Overlay on footage | — | Card 'What Is Fair?' over first 2 s. |
| S123 | 9:10 | Map | Every state glows gently as it grows; an amber third of the hemicycle appears in a corner inset. | Base: official Survey of India political map outline (see 04d, Map rules). |
| S124 | 9:17 | Map | Constituency lines flicker and shift faintly across the map. | Base: official Survey of India political map outline (see 04d, Map rules). Shifting lines tagged 'illustration'. |
| S125 | 9:23 | Vector | Callback: the cold-open split screen of people-per-MP blocks, still unequal. | — |
| S128 | 9:36 | Map | The full India map draws itself in fine light lines, holds, then fades to black. | Base: official Survey of India political map outline (see 04d, Map rules). |

**Chapter cards:** title in Inter Bold 72 px, chapter number above in amber small caps, centred, over the first 2 s of each chapter's first scene with a soft 12-frame fade. Lower-thirds: 48 px label on a 60%-opacity navy bar.
