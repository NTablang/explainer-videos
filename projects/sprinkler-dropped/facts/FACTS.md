# FACTS — "How a fire sprinkler knows there's a fire"

Fact checker output, 2026-12-08. Confidence: **H** = primary or manufacturer source read directly, **M** = reputable
secondary source or several consistent secondaries, **L** = single or unsourced secondary. Use only **H** claims for narration
and stat cards unless the line says otherwise. Raw PDF text extracts were checked locally; the URLs below are the sources.

## 0. Script-safe one-liners (all H unless marked)
- A sprinkler head is a plug of brass held shut by a **thumbnail-sized glass bulb** of coloured liquid. Heat, not smoke, opens it.
- The liquid expands as it heats, **squeezes the bubble until it vanishes**, then the pressure shatters the glass.
- **Red bulb = 68 °C (155 °F)**, the most common rating. Orange 57, yellow 79, green 93, blue 141, mauve 182, black 260 °C.
- Every head is its own heat sensor. **Only the heads that get hot open.** In the U.S., just **one head** opened in **79%** of
  fires where sprinklers operated (NFPA, 2010–14).
- Death rate per 1,000 reported fires is **87% lower** with sprinklers (NFPA, 2010–14). Newer edition: ~90% (M).
- Proof beat: **One Meridian Plaza, Philadelphia, 23 Feb 1991**: burned for 19+ hours, gutted 8 floors, killed 3 firefighters,
  and was stopped at the fully sprinklered 30th floor by **ten sprinkler heads**.
- Vivid number: in Scottsdale, sprinklers used about **341 gallons (~1,300 L)** per fire vs an estimated **2,935 gallons
  (~11,100 L)** for fire-department hoses, about 9× less water.

---

## 1. Anatomy of a glass-bulb head
| # | Claim | Conf | Source |
|---|---|---|---|
| 1.1 | Parts (Viking VK570): sprinkler **frame** (brass), **deflector** (phosphor bronze), **glass bulb**, **pip cap** (brass), **compression screw** (brass), **Belleville spring sealing assembly** (nickel alloy coated both sides with PTFE tape). | H | https://cdn.shopify.com/s/files/1/2233/5109/files/VK570_Spec_Sheet.pdf |
| 1.2 | Tyco TY-B names: frame, **button**, sealing assembly, bulb, compression screw, deflector (beryllium nickel sealing assembly with Teflon). Viking's "pip cap" = Tyco's "button" = generic "cap/plug". | H | https://www.hedestoker.dk/files/TFP151-11-2021.pdf (copy of Tyco TFP151) |
| 1.3 | Reliable F1S5 parts: frame, button/cup, sealing assembly (brass + PTFE), **load screw**, deflector, 5 mm bulb. | H | https://reliablesprinkler.com/files/bulletins/024.pdf |
| 1.4 | Load path for the animation: the compression screw at the deflector end jams the bulb against the cap, which presses the spring seal over the ½-inch (15 mm) orifice. The bulb is in **compression**, holding back the pipe water. When it shatters, pip cap and seal are released, water hits the deflector and forms the spray. | H (operation text VK570 + TFP151); load-path wording is our synthesis | VK570 §5 "Operation"; TFP151 "Operation" |
| 1.5 | Nominal orifice ½" (15 mm), K-factor 5.6 US (80 metric) for the standard head. | H | https://www.reliablesprinkler.com/files/bulletins/026.pdf |

## 2. The bulb: liquid, bubble, bursting
| # | Claim | Conf | Source |
|---|---|---|---|
| 2.1 | "The glass bulb contains an accurately controlled amount of **special fluid** hermetically sealed inside." | H | Reliable bulletins 024 and 026 (URLs above) |
| 2.2 | "At normal temperatures, the glass bulb contains fluid in both the liquid and vapor phases. The vapor phase can be seen as a **small bubble**. As heat is applied, the liquid expands, forcing the bubble smaller and smaller as the liquid pressure increases. Continued heating forces the liquid to push out against the bulb, causing the glass to **shatter**, opening the waterway..." | H | Reliable 024/026 |
| 2.3 | Patent wording of the same mechanism: the bubble shrinks and its air is **forced into solution**. Once the bulb is full, "an almost irresistible internal force is brought to bear on the walls of the bulb and fracture soon occurs". Bulbs break "into small fragments". | H | https://patents.google.com/patent/US5967238 (Grinnell UK 1997); Job flyer below |
| 2.4 | **What the liquid is**: proprietary organic liquids, not water. Patents list toluene, xylene, trichloro-/tetrachloroethylene (Job, US 4,938,294) and 1,3-dichlorobenzene (Grinnell, US 5,967,238). Job calls them "G-type" and "F-type" liquids. | H (patents); actual commercial mix unknown | https://patents.google.com/patent/US4938294 ; US5967238 |
| 2.5 | ⚠ "Glycerin-based liquid" is repeated by QRFS, explainthatstuff and Wikipedia-derived sites. It is **not** supported by manufacturer data sheets, and the patents point to solvents. **Script: say "a special liquid" or "a liquid that expands with heat". Avoid "glycerin", "alcohol" and "water".** | flag | https://blog.qrfs.com/10-how-a-fire-sprinkler-works-thermal-sensitivity/ |
| 2.6 | **The colour is in the liquid** (dye), not the glass: "The different colors of the fluid in the JOB Thermo Bulbs signify different operating temperatures." Colour coding follows UL 199, FM, EN 12259-1 and ISO 6182-1. | H | https://www.job-group.com/wp-content/uploads/2023/12/Thermo-Bulbs-Flyer-EN.pdf |
| 2.7 | Job (Ahrensburg, Germany) bulbs have been in production since the 1970s, and **more than 2 billion** are installed worldwide. | H (maker claim) | Job flyer |

## 3. Colour code vs temperature (standard bulb chart)
| Colour | Rating | Class | Max ceiling ambient |
|---|---|---|---|
| Orange | 57 °C / 135 °F | Ordinary | 38 °C / 100 °F |
| **Red** | **68 °C / 155 °F** | Ordinary | 38 °C / 100 °F |
| Yellow | 79 °C / 175 °F | Intermediate | 65–66 °C / 150 °F |
| Green | 93 °C / 200 °F (also 100 °C / 212 °F) | Intermediate | 65 °C / 150 °F |
| Blue | 141 °C / 286 °F | High | 107 °C / 225 °F |
| Mauve | 182 °C / 360 °F | Extra high | 149 °C / 300 °F |
| Black | 260 °C / 500 °F | Ultra high | 240 °C / 465 °F |
Conf **H**. Sources: Viking chart https://www.vikinggroupinc.com/sites/default/files/migrated/SR-bulb_chart_new-branding.pdf
(full table) and the Job flyer (same colours and temperatures). The red 68 °C bulb is "the most common" (NFSA calls 155 °F the residential
activation temperature, https://nfsa.org/benefits-fire-sprinklers/), conf M.
⚠ **227 °C is not on either chart. Don't use it.** The top of the range is 260 °C black (some makers offer 343 °C on request, not checked).
Fusible-link heads code the temperature on the **frame arms** instead (NFPA 13: ordinary 135–170 °F uncoloured or black,
intermediate white, high blue). Conf **M**. Sources: https://blog.qrfs.com/10-how-a-fire-sprinkler-works-thermal-sensitivity/ and
https://open-exam-prep.com/study-guides/fire-inspector/c3/c3-s2

## 4. Bulb size and response speed
| # | Claim | Conf | Source |
|---|---|---|---|
| 4.1 | Standard response heads use a **5 mm** bulb (Tyco TY-B, Reliable F1S5 "5.0 mm"). Quick response heads use a **3 mm** bulb (Reliable F1FR56 "3.0mm"; Viking VK570 "nominal 3 mm"). | H | TFP151, Reliable 024/026, VK570 |
| 4.2 | Job's bulb type numbers (G5, F5, F3, F2.5…) track diameter in mm. RTI in (m·s)^½: G5 = 90 (standard), F5 = 68, F4 = 58, **F3 = 32** (fast), F3-F/F2.5 = 24, F2 = 19, F1.5 = 14. Lengths 16 or 20 mm. | H for RTI and lengths; M that the digit = mm (matches the 5 mm/3 mm usage in data sheets) | Job flyer |
| 4.3 | **Operating time in the UL test** (hot air at 135 °C blowing at 2.54 m/s): **G5 33.3 s**, F5 23.8 s, F4 20.6 s, **F3 11.4 s**, F2 7.3 s. | H | Job flyer |
| 4.4 | RTI is a calculated thermal-sensitivity index: the lower it is, the faster the bulb responds. Quick response means RTI ≤ 50 (m·s)^½ (NFPA 13). | H (Job); M (NFPA 13 via Wikipedia) | Job flyer; https://en.wikipedia.org/wiki/Fire_sprinkler |
| 4.5 | Reliable says quick response heads showed lab response times "**five to ten times faster** than standard response sprinklers". ⚠ This conflicts with Job's ~3× (33 s vs 11 s) because the test conditions differ. **Script: say "about three times faster", or give the seconds.** | H (as a maker claim) | Reliable 026 |
| 4.6 | In a real fire, how long a head takes depends on fire size, ceiling height and distance. **No single "X seconds" figure is valid.** Bulb in 135 °C moving air = ~11–33 s is the only measured, citable number. | flag | — |
| 4.7 | Job's newer "Smart Bulb" (3 and 5 mm) can be fired electrically too, with a typical activation time of 2–5 s. This is niche, so don't imply it's normal. | H | Job flyer |

## 5. Water: pressure, flow, spray
| # | Claim | Conf | Source |
|---|---|---|---|
| 5.1 | Flow equation Q = K√P. A K5.6 head at the NFPA 13 minimum of **7 psi (0.5 bar)** gives **~14.8 gpm (~56 L/min)**. A typical design case (K5.6, 15×15 ft spacing, 0.10 gpm/ft²) needs 22.5 gpm (~85 L/min) at 16.1 psi. In metric, K80 at 1 bar = 80 L/min. | M (engineering blog quoting NFPA 13; arithmetic H) | https://meyerfire.com/blog/the-two-drivers-for-minimum-sprinkler-flow |
| 5.2 | Max working pressure of a standard head is **175 psi (12.1 bar)**, with 250 or 300 psi models available. Heads are factory tested hydrostatically to 600 psi (41 bar) (Reliable high-pressure model). | H | TFP151; Reliable 026 |
| 5.3 | **Script-safe flow line: "roughly 60 to 100 litres a minute from one head"** (≈ 15–25 gpm). | M | 5.1 |
| 5.4 | Water reaches the deflector and is "diverted generally radially downward and outward, breaking into a spray pattern" (an umbrella or cone, set by the deflector teeth). Standard-coverage ordinary-hazard heads cover up to **130 ft² (~12 m²)** each. Extended-coverage heads cover 225–400 ft². | M (patents describing NFPA 13) | https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/5865256 ; https://patents.google.com/patent/US6854668 |
| 5.5 | In a common **wet-pipe** system, water is already sitting in the pipe behind every head, so water flows the instant the bulb breaks. Dry-pipe systems, used where pipes could freeze, hold air until a head opens. | H (dry vs wet is named in the NFPA report) | NFPA 2017 report (below) |

## 6. Fusible-link (solder) heads and history
| # | Claim | Conf | Source |
|---|---|---|---|
| 6.1 | Fusible-link heads replace the bulb with "two metal plates held together by solder with a predetermined melting point". When the solder melts, spring arms pull the plates apart and the pip cap falls away. The solder is a eutectic alloy, loaded in shear. | M | QRFS blog (above); https://patents.google.com/patent/US4893679 |
| 6.2 | The two main heat elements are fusible solder links and frangible glass bulbs. Bulbs dominate modern heads. | M | QRFS; Wikipedia Fire sprinkler |
| 6.3 | **Henry S. Parmelee** (1846–1902), a New Haven piano maker, got U.S. patent **No. 154,076** on **11 Aug 1874**, the first practical automatic sprinkler. He fitted it in his own **Mathushek Piano Manufacturing Co.** building. Its heat element was solder or a fusible plug that melted. | H for the patent number and date (VdS); M for the rest | https://vds.de/en/certification/inspection-service/information-innovation/information-news/150-year-sprinkler ; https://en.wikipedia.org/wiki/Henry_S._Parmelee |
| 6.4 | ⚠ "First" is disputed: Wikipedia lists Hiram Maxim's earlier idea and Congreve's 1812 *manual* system. **Script: "In 1874, a piano maker named Henry Parmelee…" Don't say "invented the sprinkler".** | flag | https://en.wikipedia.org/wiki/Fire_sprinkler |
| 6.5 | **Frederick Grinnell** (1836–1905) licensed and improved Parmelee's design, moving the fusible joint out of contact with the water. He patented the "Grinnell sprinkler" in **1881** (Wikipedia; Johnson Controls says 1882, a conflict) and a glass-disc sprinkler in **1890**. | M | https://en.wikipedia.org/wiki/Frederick_Grinnell ; https://www.johnsoncontrols.com/building-insights/feature-story/meet-frederick-grinnell-the-man-who-could-tame-fire |
| 6.6 | Glass-bulb sprinklers came later: production began around **1922** (Grinnell "Quartzoid" bulb, and Johnson Controls says Edison was consulted in 1921). The Science Museum holds a 1927 example. ⚠ VdS credits Grinnell himself with the glass ampoule, but he died in 1905, so this was his company. **Script: "1920s", no named inventor.** | M/L | Johnson Controls; https://collection.sciencemuseumgroup.org.uk/search/object_type/sprinkler |

## 7. Movie myth vs reality
| # | Claim | Conf | Source |
|---|---|---|---|
| 7.1 | "Contrary to motion picture representation, the entire sprinkler system does not activate at the same time" unless it is a **deluge** system. | M (Wikipedia, consistent with all sources) | https://en.wikipedia.org/wiki/Fire_sprinkler |
| 7.2 | NFSA: "sprinklers all go off at once" is a Hollywood trope (e.g. diversion scenes). Fire sprinklers "do not react to smoke". The NFSA also has an article on the worst film and TV scenes. | M | https://nfsa.org/benefits-fire-sprinklers/ ; https://nfsa.org/?p=19772 |
| 7.3 | **Deluge systems** use **open** heads with no bulb. A deluge valve releases water to **all heads at once** when a separate detection system or manual release trips. They're used for high-challenge hazards such as aircraft hangars (NFPA 409) and flammable liquids. | M | https://blog.qrfs.com/493-an-introduction-to-deluge-systems-sprinkler-fixed-water-spray-types/ |
| 7.4 | **NFPA, U.S. Experience with Sprinklers (Ahrens, July 2017; 2010–14 data)**: "Only one sprinkler head operated in four out of five (**79%**) fires in which sprinklers operated. In **97%** of fires with operating sprinklers, five or fewer heads operated." When a single head operated, it was effective in 97% of fires. | **H** | https://plumis.co.uk/sites/plumis-co-uk/files/2019-07/ossprinklers%20%283%29.pdf (mirror of NFPA PDF) |
| 7.5 | NFPA 2021 edition (2015–19): one head in 77%, five or fewer in 97%. | M | NFPA Journal Spring 2022 (search snippet only, page 403s) https://nxtbook.com/nxtbooks/nfpa/journal_2022spring/index.php?startid=70 |
| 7.6 | NFPA 2024 edition (McGree, Apr 2024; 2017–21): **homes**: one head in **85.2%**, five or fewer in 99.2%. All buildings: five or fewer in 96%. Effectiveness: 99% with one head, falling to 82% with 11 or more. | M (VdS summary of the NFPA report) | https://vds.de/en/certification/inspection-service/information-innovation/information-news/nfpa-sprinkler-statistics |
| 7.7 | Scottsdale, AZ, 15-year study: "One or two sprinkler heads controlled or extinguished the fire in **92%** of the incidents." | H | https://ww2.scottsdaleaz.gov/Assets/ScottsdaleAZ/Fire/15-year-executive-study-final.pdf |
| 7.8 | **Script-safe: "Usually only one head opens: the one over the fire."** | H | 7.4 |

## 8. Effectiveness and death-rate statistics
| # | Claim | Conf | Source |
|---|---|---|---|
| 8.1 | NFPA 2017 (2010–14): sprinklers present in 10% of reported U.S. fires. **Death rate per 1,000 fires 87% lower** (0.8 vs 6.3). Civilian injuries 27% lower. Firefighter injuries 67% lower. | **H** | NFPA 2017 PDF (7.4) |
| 8.2 | NFPA 2017: sprinklers **operated in 92%** of fires large enough to activate them and were **effective in 96%** of those, so 88% both operated and were effective. In **three-fifths** of failures the system **had been shut off**. | **H** | NFPA 2017 PDF |
| 8.3 | NFPA 2017, homes: flame damage confined to the room of origin in 97% of sprinklered home fires vs 74% without. | H | NFPA 2017 PDF |
| 8.4 | NFPA 2024 (2017–21): home fire deaths **8.3 vs 0.9 per 1,000 fires** (~90% lower). Present in 11% of structure fires (~53,000/yr). 94% of sprinklered structure fires were confined to the room or object of origin. | M | VdS summary (7.6); UL FSRI infographic https://xplorlabs.org/wp-content/uploads/2023/07/infographic_fire-sprinklers_6.2024.pdf |
| 8.5 | ⚠ The 2017–21 **operation/effectiveness** figures conflict: VdS gives 92%/97%, while FireRescue1 and PA.gov give 95%/98%. **Use the 2017 primary numbers (92%/96%) or avoid them.** | flag | https://www.firerescue1.com/community-risk-reduction/articles/debunking-fire-sprinkler-myths-helps-spotlight-the-power-of-this-protection-D8s953VOsvyaUM7m ; https://www.pa.gov/agencies/osfc/communities/home-sprinklers |
| 8.6 | ⚠ Wikipedia's "over 99% of fires controlled by sprinklers alone" is not from NFPA. Don't use it. | flag | — |

## 9. Heat, not smoke, and why
| # | Claim | Conf | Source |
|---|---|---|---|
| 9.1 | Residential and most commercial sprinklers react to **heat, not smoke**. They don't react to vapes, cigarettes or cooking smoke. | M (NFSA + many fire departments) | https://nfsa.org/benefits-fire-sprinklers/ ; https://charleston-sc.gov/653/How-Fire-Sprinklers-Work |
| 9.2 | Why heat? Ratings sit above the hottest normal ceiling temperature (e.g. red 68 °C is for ceilings up to 38 °C, see §3), so ordinary heat and smoke from toast, steam or candles never open a head. Water only flows where there is real fire heat, which limits water damage and false discharges. Early *warning* is the smoke alarm's job (a separate device). | M (from the max-ambient tables; "why" is engineering rationale, not a quote) | §3 sources; NFPA 2017 smoke-alarm + sprinkler section |
| 9.3 | Illustration from One Meridian Plaza: a **smoke detector** on the 22nd floor went off at ~20:23, while the sprinklers on the 30th floor only opened when the fire's heat reached them hours later. | H | USFA TR-049 (§10) |
| 9.4 | Accidental discharge from a manufacturing defect is often quoted as **1 in 16 million heads per year**, attributed to Factory Mutual loss records. There is no primary FM document, and one UK doc says 1 in 14 million. **Use only as "extremely rare".** | L | https://www.bellairetx.gov/DocumentCenter/View/656 ; https://www.local.gov.uk/sites/default/files/documents/fire-sprinkler-systems-di-e76.pdf |

## 10. Proof beat: real dated incident (recommended)
**One Meridian Plaza, Philadelphia, 23 February 1991.** USFA Technical Report 049 (Routley, Jennings, Chubb; TriData for FEMA).
Source: https://webdataapi.tft.com/documents/One-Meridian-Plaza-Report-(1).pdf (full text, read directly). Conf **H** for everything below:
- Fire started in a vacant 22nd-floor office "in a pile of linseed oil-soaked rags left by a contractor". The 38-storey building was only
  partly sprinklered ("sprinklers were installed on several floors during renovations").
- Burned **for more than 19 hours**. **Three firefighters died**. It "completely consum[ed] **eight floors**". Interior attack was
  abandoned after 11+ hours because of collapse risk. About **$100 million** direct loss.
- "The fire was eventually stopped when it reached the fully sprinklered **30th floor**. **Ten sprinkler heads** activated at
  different points of fire penetration."
- Foreword: "fire departments alone cannot … provide the level of fire protection that modern high-rises demand. The protection
  must be built-in. This fire was finally stopped when it reached a floor where automatic sprinklers had been installed."
- Script beat: "In 1991, a fire in Philadelphia beat firefighters for 19 hours and ate eight floors. It stopped on the one floor
  with sprinklers. Ten little bulbs."

Backup (no sprinklers): **The Station nightclub, West Warwick, RI, 20 Feb 2003**: 100 dead. NIST found conditions became lethal
within 90 s in a mock-up, and that an NFPA 13 sprinkler system contained a fire in a test mock-up. NIST's first recommendation was
sprinklers in all nightclubs. Conf M (NIST summary page, PDF not read). https://www.nist.gov/disaster-failure-studies/station-nightclub-fire-2003

## 11. Vivid numbers (ranked)
1. **Scottsdale 15-year study**: "approximately **341 gallons** of water was used on fires with sprinkler activations, compared to an
   estimate of **2,935 gallons** … [without] sprinkler protection". About 1,290 L vs 11,110 L, ~9× less. The study also gives an
   average loss of $3,534 sprinklered vs $39,672 unsprinklered, and at least 13 lives saved. **H** (the hose figure is the city's *estimate*). URL in 7.7.
2. **79%**: one head was enough in four of five U.S. fires where sprinklers operated. **H**
3. **87% lower** death rate per 1,000 fires. **H**
4. **2 billion+** Job bulbs installed worldwide. **H** (maker claim)
5. A 5 mm bulb takes **33 s** and a 3 mm bulb **11 s** in 135 °C moving air. **H**

## 12. Misconceptions to avoid in the script
- ❌ "All the sprinklers go off at once." ✅ Only heads heated to their rating open (except deluge systems).
- ❌ "Smoke sets them off" / "blow smoke at it". ✅ Heat at the bulb, typically 68 °C (red).
- ❌ "The bulb is full of glycerin / alcohol / water." ✅ "a special liquid" (solvent-type organic liquids per patents).
- ❌ "The glass is coloured." ✅ The **liquid** is dyed.
- ❌ "The bulb melts." ✅ It **shatters** into fragments from internal pressure (fusible *links* melt; bulbs don't).
- ❌ "The bubble is air that pops." ✅ The bubble shrinks and disappears as the liquid expands, then pressure breaks the glass.
- ❌ "Sprinklers are connected to the fire alarm/smoke detector, which turns them on." ✅ In standard wet systems each head is its
  own trigger. Alarms are separate (a flow switch may *report* water flow, not cause it).
- ❌ "The water has to travel from somewhere when triggered." ✅ In wet-pipe systems water is already at the head.
- ❌ "Parmelee invented the sprinkler" / "Grinnell invented the glass bulb". ✅ See §6 flags.
- ❌ Exact "it opens in X seconds in a real fire". ✅ Only the lab numbers in §4.3.
- ❌ 227 °C bulb colour, "99% controlled", "1 in 16 million" as hard fact. All unsupported or weak.
- ⚠ Visual accuracy: the bulb sits **between the frame arms**, pressed between the compression screw (deflector end) and the cap
  over the orifice. Pendent heads hang down (deflector at the bottom), upright heads point up. The deflector is a toothed disc.
