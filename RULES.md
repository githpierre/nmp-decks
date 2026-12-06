# Rules: what a deck slide must look like

One line per rule. A rule is here only if Pierre said it or the reference deck shows it. `CHECK` = verified by code (build.py, tools/audit_layout.py, tools/pp/audit_pp.py): no need to remember it,
the build tells you. Rules without CHECK need the eye. The process is in PROTOCOL.md. Full history: archive/RULES-log-2026-11.md.

## Content
- What the startups base holds is decided and never reopened (Pierre, 1 Dec 2026): a company, a round, a status or a category in nmp-seo `data/startups` is kept as it is in the deck, even when it looks odd (SpaceX listed since June 2026 stays a player). Never ask Pierre whether to keep or drop it; signal a doubt only as a note for the base conversation.
- US English, plain words for a smart non-expert, short sentences, no em dash, no exclamation mark, no semicolon (the import
  writes two sentences).
- Every figure sourced and dated. A demo video or a CEO target is not a fact about the market.
- Money as people say it: $285M, $4.2B, ≈5% (no space). CHECK MONEY_FORMAT.
- One sentence: no final dot. Two or more: dots.
- No past year that will look old in a note (« latest 2025 estimates »): write « the latest estimates ».
- Relative time (« this year », « so far », « today ») is rewritten at each deck update.
- Pure players only; Big Tech is never a startup. Company and product names are never shortened to fit.
- A segment keeps exactly the same name everywhere (divider, subtitle, tables, cards).
- Categories stay inside the market definition (nmp-seo market_definitions.csv).
- A slide that cannot be filled completely is removed, never shown with a hole. CHECK GRID_HOLES.
- At least 2 logos per category; otherwise merge categories or drop the slide.
- Database figures: equity rounds only, complete since January 2024 only (no yearly sums before 2024); recomputed after any
  base correction; a fast repeat round is checked at the source before it is used.
- Category split and market size can be our estimate: the note says so and how it is built. No 0% slice.

## Titles and notes
- Slide title: always 2 lines, the most balanced cut, a market or company name never cut. CHECK TITLE_NOT_2_LINES, TITLE_BALANCE.
- Extra-slide titles state the fact (who, what, how much), say « recent » rather than « since 2024 ».
- Chapter kicker is the chapter, never the market name. CHECK KICKER_IS_MARKET.
- Note (bottom left): 2 balanced lines by default (YAML list, no dots), 1 line if one idea fits,
  3 only for 3 important ideas; never runs into the footer label. CHECK NOTE_BALANCE, NOTE_WIDTH.
- Centred sentences of 2 lines or more (stories, why texts): lines as equal as possible, like titles (fixlib `balance`).
- Footer label: Pierre's list `data/market_labels.txt`, one line. CHECK in build.py, FOOT_LABEL.

## Text boxes and grids
- Sibling boxes: same width, same font size, same number of lines (labels too). A text too long is shortened, never shrunk.
  CHECK FONT_MIXED, LABEL_LINES, BODY_LINES.
- Lines balanced (no orphan word), a number stays with its unit (automatic, rawfit.js).
- Card labels on 2 lines; a one-word label gets a second word (« CAR MAKERS »). CHECK LABEL_LINES (build), and before the
  import `tools/check_results.py` refuses a one-word label where the model has two lines (Neocloud, 19 Nov 2026).
- A box of 2 lines or more is filled: its longest line takes at least 58 % of the inner width; a text too short gets one more
  fact (about 2 full lines). CHECK HALF_FILLED. Sibling boxes start at the same height. CHECK SIBLING_TOP.
- A text never sits on a line, an arrow or a card border; a word or a figure is never cut in two lines.
  CHECK TEXT_ON_LINE, TEXT_ON_BORDER, WORD_SPLIT.
- Text never touches its bubble. CHECK TEXT_PAD. Card text centered vertically; pill + text centered together.
- Icon-card grids: every text on 4 lines. Dated rails (rounds, deals, news): 6 dates per page, every entry on 2 lines.
- Body inside x 90-870. CHECK MARGIN, MARGIN_ALL.
- The layout follows the number of items: 4 cards of a 6-slot grid go 2 + 2, N categories use a template that takes N.
- Same slide type = same look on every page of a series (1/2, 2/2): decisions are copied by make_decisions.py; a page built
  with another template takes the series' template name (base.html.j2). CHECK SERIES_ICON_MIX.
- « Which categories will we use? »: names in capitals on 2 lines, the same names as the dividers, identical cards (fixlib
  `catsGrid`). Segment dividers: one line, one title size for the whole deck, clear of the side arrows (fixlib `deck`;
  Pierre chose it on 13 Nov 2026 over 2-line names and over removing the arrows: never propose those again).

## Colors, icons, logos
- Pink never as thin text or thin small icons on navy; pink fills (pill, bar, bold) or a 2 px frame are fine. CHECK PINK_TEXT.
- No big pink numbers on navy (white). Never white and sand mixed in one text. Second bar color: light blue #7FA9C9, navy text on it.
- Pink pill only on Market opportunity extra slides (« SIGNAL »). MARKET MAP pill only on the product page.
- Every emoji has a line icon in tools/atelier2/icons.py. CHECK EMOJI_UNMAPPED, EMOJI_MIX.
- Logos: white rounded tile, logo at 66 %, thin light border. The only logo library is githpierre/nmp-logos (cloned next to
  nmp-decks, read its `LOGOS.md`). `assets/logos/` is a generated copy (`<id>.png`, `<id>--symbol.png`, `ini/`, `pp_live/`):
  never add a logo there by hand, add it to nmp-logos (`add_logo.py`) then run `../nmp-logos/tools/decks_sync.py` and `--check`
  (18 Nov 2026). Order in `logo()`: nmp-logos, then assets/logos, then the site favicon (to add to nmp-logos).
  Wordmarks (content wider than 2.5x its height) are refused: unreadable in a square tile. CHECK in import_research.nmp_logo
  and logo() (Neocloud S09, 19 Nov 2026: PaleBlueDot's wordmark showed a blank tile); listed in logos_missing.txt. Still missing: ask Pierre in one
  list; initials meanwhile. Decoration images (assets/deco) are never logos.
- Short date labels of timelines in capitals (« EARLY 2024 », « TODAY »). CHECK DATE_CASE.
- A chart label never touches a bubble or another label. CHECK LABEL_ON_SHAPE.

## Guards
- Every hand-written sentence that quotes the startups base uses `{db.key}` (facts written by make_db_slides.py in
  db_facts.yaml), never a typed figure: a base update re-flows every slide. A YAML value starting with `{` is quoted.
- A key written twice in edits.yaml / live.yaml / db_text.yaml stops the import (DUPLICATE KEY).
- Icons copied from the reference market and still identical are listed by the import (MODEL ICON LEFT).
- Broken images and script errors fail the audit (BROKEN_IMG, JS_ERROR).
- A date is never cut short (« Q3 2 » for 2025). CHECK DATE_CUT. Sentences on rounds read « a $787M growth equity round »,
  « for its life science AI », and name a real publisher: `make_db_slides.py` prints PUBLISHER UNKNOWN for a name it guessed.
- `diff_slides.py` sees a changed word in small text (12 clearly different pixels at 960 px), not only big moves.
- The examples inside the research prompts are written per market in the spec (`examples:`), never left from another market.
- Latest rounds (« Which rounds were announced last? »): when more than half of the 12 latest rounds are under $10M, the slides
  list the 12 latest rounds of $10M or more and the note says so (Pierre, 13 Nov 2026, Healthcare AI: 25 rounds a month).
- A twin whose live slide shows amounts older than the base (S09 after a definition change) is recomputed from the base
  (`tools/pp/s09_from_base.py`) and the live image is replaced in place, same file name (Pierre, 13 Nov 2026).
- A company the live radar (S01) puts outside the market is on no other slide as a player (Tempus, Healthcare AI).
- A converted chart (`x/sig_*`) keeps the bar sizes of its original data: give `vbars` or `hbars` with the values, or use a
  data template. The import prints FIXED CHART, and a chart whose bars cannot be matched to its values is a script error
  (13 Nov 2026: Humanoid slide 51 showed the bars of another market).
- `x/broke_these_startups_did_each` draws its cause dots for the reference market: a new market uses the live S11 twin
  (`pp_killers`) or drops the slide (import: FIXED CHART). Advanced Nuclear, 18 Nov 2026.
- The S09 twin (`invbets`) is computed from the base by `tools/pp/s09_from_base.py`: the build stops when it has no rows
  (Advanced Nuclear, 18 Nov 2026: the slide was empty). Short category names live in `decks/<h>/cat_short.yaml`,
  read by the S09 script and the database slides, as on the live S09 slide.
- A label that the refit puts on two lines must have two words: a single word is cut in the middle (« UTILITI / ES »,
  check WORD_SPLIT). Use the same two-word name on every slide (« Power utilities »).
- Piste A (18 Nov 2026): the research self-check also refuses a word longer than the key's WORDMAX (longest word seen in a
  validated deck, `make_spec.py`), an emoji not in `icons.json` on templates that redraw emojis as icons (`specs/icon_templates.json`,
  made by `tools/icon_templates.py`), and list notes with a line too long or lines of unequal length (shortest under 82%).
  The import prints the same as TEXT LENGTH, `check_results.py` too. Goal: the first import arrives at 0.
- Research results are kept in `decks/<handle>/research`. Each chapter prompt ends with a self-check script (lengths, em dash,
  semicolon): the other LLM delivers at « 0 problems », so the fit to the boxes is not redone here.

## Charts and maps
- Splits by category (donut, shares): never copied from a study. Our own best estimate, explained in the note (up to 3
  lines). Too weak to defend: drop the slide (Claude judges). Categories = the base's (markets.category).
- Charts are computed from the data in deck.yaml (`vbars`, `hbars`, `split`, `dots`, `curves`); never a pixel size by hand.
- Decorative arrows on charts are muted (#789096) and centered on their bar. CHECK ARROW_OFFCENTER.
- World map: each region text on 3 lines, short enough that its box does not widen; leader lines start at the middle of the
  text edge, rounded elbow, end on the dot. CHECK MAP_TEXT_LINES, MAP_BOX_WIDENED. A missing region is added to the template.
- Top players grid: the place of a logo means something (stage, size), never the automatic pattern. CHECK GRID_ROBOTIC.
- Google Trends: curve divided by 2 after Google's August 2025 jump, 3-week median, stops at its last peak; the generic term
  with the clearest rise is kept (no ambiguous or near-zero term).

## Fixed designs (Pierre decided, never propose again)
- Cover: copied from Pierre's cover slide (tools/cover_from_slides.py: photo layers with crop and transparency, title size
  and place); disclaimer under the title, never over the photo's subject; navy button background only on a busy photo.
  CHECK COVER_TEXT_ON_SUBJECT, and the eye: next to the slide thumbnail.
- « In simple terms » framed sentence; dated lists with hollow pink circles; priority tables with fixed geometry.
- Contrast slides « How X turned… »: 8 rows, grey left box, small grey arrow, white logo tile, right box with 2 px pink frame.
  Row spacing and text size stay as they are (more air or bigger text refused, 13 Nov 2026). CHECK CONTRAST ROWS (import), FILL.
- Keep: the small gap at the end of connectors, column headers in line color, the grey emoji of « bad customer experience »,
  2 px pink frames, Pierre's own layouts (no redesign unless he asks; targeted fixes only).
- Last slide « Thank you for your time »: title left-aligned.

## Product-page slides (pp_*, S01-S12)
- In a deck, a twin copies the live slide exactly (decks/<slug>/live.yaml); twins are not listed in the sources.
- S04 pains: 6 pains, audience headers on 2 lines. S07 risks: each event on 3 lines. S08 drivers: 30 events, 3 highlighted,
  46 characters max. S11: at least 5 rows. S12: 6-7 criteria, 5-6 companies. S03 donut: labels beside slices, 2 logos per category.
  CHECK in tools/pp/audit_pp.py.

## Extra slides (slides complémentaires)
- A strong, sourced fact shown with the template that fits the data; 5 to 15 per deck, placed where they serve the story.
- The slide before must already raise the idea (`link:` in extras.yaml; the import warns without it).
- One design at most twice among a deck's extra slides. Side text never wider than its kicker, centered.
- Market opportunity: the signals slide lists 6-8 signals, each followed by its SIGNAL slide, in the same order;
  its first sentence says why the fact shows the market is hot.
- SIGNAL slides: the content block sits a little lower than the middle between the pill and the note (55 % of the free
  space above), never stuck under the pill (fixlib `pillCentre`, skipped on product-page twins).
- A SIGNAL shows momentum now. `fresh: {period, end}` on each: month at most 6 months old, quarter 9, half-year 12, a
  cumulative total at a date 12; a yearly figure is the current year (last year until April). No fresh figure published:
  estimate the current year from the latest half-year or quarter (« should sell… »), with the arithmetic in the note.
  An estimate is shown as 2 bars, last year against this year « (EST.) » (chosen over 3 bars and over a strip of figures).
  CHECK SIGNAL STALE, SIGNAL NO DATE (import). Older figures stay fine on the other slides.

## Delivery
- Name « <Market> - Q<n> <year> - newmarketpitch.com ©.pdf », quarter of the day of production.
- PDF = screen render of each slide (2x PNG, lossless: JPEG 72 turned soft shadows on navy into blocks, Pierre 14 Nov 2026) over the vector page (text selectable, links clickable), qpdf compression.
- Audit images (PNG) are the screen render with images. First build: every slide, on sheets of 6. Later rounds: the slides
  listed as changed (tools/diff_slides.py). Pierre sees the deck on a review page before the PDF.

## Review pages for Pierre
- One scrolling HTML page: yellow band (what changes, Claude's pick and why), Oui / Non per item, Claude's pick in green,
  « Copier mes réponses ». Round 2+: only what he must see again.
- Atelier du juge = a recurring judgment (6 real cases, variants A/B/C, one thing changes). Design choice = 6-9 truly different
  variants, large. « Sois créatif » = change the layout, not a detail.

## Pierre's review of Healthcare AI (14 Nov 2026), each with its check
- Amounts read at a glance: $10B or more without decimal ($56B, never $56.01B), under $10B one decimal at most ($2.1B), same for M.
  A share keeps one decimal at most. Applied by the import to every text except notes (notes keep the exact arithmetic). Given to the research LLM as a format rule.
- The pages of a series (1/2, 2/3…) share one design and one number of items. CHECK SERIES MIXED (import). The three « How can we categorize companies » pages are ALWAYS one series 1/3, 2/3, 3/3 (solution, buyer, business model) in the same design with the number of base categories on every page: buyers and business models get as many rows as the categories (Pierre, 18 Nov 2026, said twice). `page: null` is never used to silence the check on them.
- One icon per category on a slide: never the same icon twice (18 Nov 2026, HAI buyers). CHECK ICON TWICE (import, blocks --png). Labels of a categorize page all on the same number of lines.
- The three circles (markets it sits between): two words each, one word per line. CHECK VENN WORDS.
- Top companies slide: company names in capitals (import).
- Segment dividers: no slide title on top. Their name takes the largest size, up to 34pt (Pierre, 18 Nov 2026: 40pt was too big), at which the longest name of the deck stays clear of the side arrows, and every divider uses that size (fixlib deck()).
- A map region renamed to a country puts its dot on that country (worldmap PL table). CHECK MAP PLACE for a name the map does not know.
- Text lengths Pierre asked for (targets for the research prompts): myth answers ~125 characters, « truths that flipped » right boxes ~70,
  rows of dated timelines (latest developments, deals, news, scored big, rounds) 120-140 characters with one more concrete fact.
  Rounds rows from the base say what the company does (markets.csv what_they_do).

## Method v2: one text spec for every slide (Pierre, 14 Nov 2026)
- specs/slides.yaml (tools/make_spec.py) gives every template key its range: max = the longest text that fits in a validated deck,
  min = 0.85 x the median length in the deck filled to Pierre's remarks (body texts only), caps and words from specs/overrides.yaml.
- The research prompts print the range under every slide and the self-check refuses any text out of it, plus em dash, semicolon and
  amount format. tools/check_results.py runs the same checks on any result file before import.
- The import prints TEXT LENGTH for every text out of range (gate, like the other capital warnings) and writes CAPS keys in capitals.
  A sentence built from the base (db.yaml) is only held to its maximum.
- Market definition, pain points and value creation are written by Claude from the same brief (decks/<handle>/evergreen/),
  in the result format, checked with tools/check_results.py. The research zip holds only the chapters with dated facts.
- Texts brought into range after a deck was built go in decks/<handle>/lengths.yaml (applied last, `__replace2__` for nested texts).

## Longevity first build (18 Nov 2026), each with its check
- Deck logos sit in square tiles: the import takes the `--symbol` file of nmp-logos when there is one (a wide wordmark like Function Health is unreadable at 30 px). Check: `nmp_logo(..., symbol=True)` in import_research.py.
- Database sentences use the names people use: investor suffixes are cut (« Fidelity », « Lightspeed », never « Fidelity Management & Research Company »), company suffixes too on narrow slides (« Character Bio, Aeovian »), the category is the short slide name of cat_short.yaml, never the base label, and place names keep their capital (« in India »). Check: make_db_slides.py inv_short, co_short, CS, PROPER.
- A publisher label on a slide is a real name (« SEC filing », « Mint »), never a domain stem (« Formds », « Mentionfox »). Check: PUBLISHER UNKNOWN in make_db_slides.py, PUB in build_sources.py.
- The stage pill of the pipeline slide holds 6 characters at most (« PH 1 »). Check: STAGE LABEL in the import.
- Key sources written but build_sources.py not run leaves the reference market's sources: the import says MODEL SOURCES LEFT when sources_key.yaml is newer than sources_slides.yaml (piste B gate).
- Labels and texts on the same card belong to the same company: read every card of a « stand out » or radar slide against its name (NewLimit and Neko Health texts were swapped by the research; CoreWeave and Fireworks on Neocloud). CHECK: `check_results.py` prints each header-text pair of x/startups_stand_out as a REVIEW line when the text does not name the company: read them.
- A KPI slide with up arrows only shows rises: a falling funnel (600 teams to 10) takes a face-off or a funnel.
- The footer label is the exact line of data/market_labels.txt (« Longevity market »), in plans/<handle>.yaml.
- The cover title can contain « M A R K E T »: cover_from_slides.py finds the subtitle by « P I T C H ».
- « What is behind these categories? » (ed048) only follows a split of the market by category (ed047p); without it the slide is dropped by the import (Pierre, 18 Nov 2026).
- Number badges (1-8 in the corner of cards) keep their numbers: the import ignores an emoji given for a badge (empty circles on Longevity and Advanced Nuclear, 18 Nov 2026).
- Segment dividers of one chapter all have their name on 2 balanced lines, so every divider of the series has the same number of lines (Pierre, 18 Nov 2026).
- A doubt on whether a company belongs to the market is settled by Claude with the market's decision rule
  (nmp-seo market_definitions.csv), at step 0 with `tools/borderline.py`, never asked to Pierre (18 Nov 2026, said many times).
- Database slides and the S09 twin count only startups by the base's own rule (`startup_status.table_startup_base`): the base keeps
  non-startups in a market as history (Lanserhof, founded 1984, sat among Longevity rounds; Rolls-Royce SMR among Advanced Nuclear
  rounds, 18 Nov 2026). Never remove a non-startup from markets.csv to hide it: filter in the tool.

## Neocloud first build (19 Nov 2026), each with its check
- A title copied from the reference deck must be about this market (ed140 kept « developers, doctors and regulators » from In Vivo CAR-T). CHECK: `check_results.py` REVIEW line for a model title shared by 3 other full decks or fewer.
- A product-page twin is fixed when the live slide contradicts its own title (S04 « customers » listed the neoclouds' own pains and a « Crypto miners » column): the twin follows the pain segments, the new version goes to the retour.
- An extra slide carries its own `sources:` in extras.yaml, so the sources list includes them (import_research).
- Sources pages: publisher names come from the PUB table of build_sources.py; an IR host (x.gcs-web.com) gives the company, a CDN file with /CIK-/ is a SEC filing, a lower-case brand (fal) keeps its case.
- « What is behind these categories? » (ed048) explains every category of the donut just before it (ed047p), in the same order: 3 cards per page, so 6 categories make 2 pages (ed048 1/2 + ed048-2 2/2 in extras.yaml). CHECK CATEGORIES MISMATCH (import, blocks --png) (Pierre, 19 Nov 2026: 6 categories on the donut, 3 behind it).
- The card labels of a series of pages share one line count: if one label needs 2 lines, every label of the series goes on 2 balanced lines (import).
- Sibling cards of every slide, template slides included, have the same number of lines (Pierre, 19 Nov 2026, slide 12: cards on 3 and 4 lines). CHECK CARD_LINES (audit_layout): BODY_LINES only read the converted (raw) slides, so the cards template was never checked. Chart notes above bars (fundbars) put each comma part on its own line for the same reason.
- The block of the pp_winner table (criteria + company columns) is centred on the slide (Pierre, 19 Nov 2026, slide 187: 36 px to the right).

## AI in drug discovery first build (20 Nov 2026)
- ed175: each capital header is the company of the sentence just under it in the prompt model (pairs 19/18, 23/22…). The
  prompt now shows the pairs together; check_results flags a header whose text's source names another header's company.
- Amount rule applies to slide text and claims, never to source quotes (copied word for word). Halves round up ($64.5M -> $65M).
- Notes over bars from the startups base: always three short lines (top company, top round, number of rounds).
- A cover title that runs past the slide edge gets a smaller size in cover.yaml, and Pierre is told.
- In YAML, write the keys 'on' and 'off' in quotes (bare, they become true/false).
- Market size and CAGR: the deck follows the live page (S03) unless the research is clearly better sourced; then the deck takes
  the research figures and the new S03 goes into the retour (AI drug discovery, 20 Nov 2026: $3.4B / 26 % instead of $4B / 20 %,
  Pierre left it to my judgment). Always say which one was kept and why.
- Source slides: build_sources prints PUBLISHER GUESSED for a name made from a domain (« Chaidiscovery »): add the real name to PUB
  before the review (AI drug discovery, 20 Nov 2026: 30 such labels).
- Pierre, 20 Nov 2026 (AI drug discovery review):
  - Myths slides: the myth (left box) always on 2 lines, the answer (right box) 3 to 6 words longer than the old 105-125
    characters, so 125-150 (specs/overrides.yaml). CHECK BOX_LINES (audit_layout): sibling boxes where one short text counted
    as a label and the others as bodies were never compared (« Big deals mean big cash » on 1 line).
  - Categories slides: each description on 2 lines and well filled, 60-72 characters (3 lines touch the box). CHECK
    CATEGORY_LINES.
  - Pages of one series (1/2, 2/2) have exactly the same boxes. Converted PowerPoint pages (« …_2 ») had other widths
    (value bubbles 307 px against 268 px, news texts 539 against 583): import now gives every page the template of page 1
    when the keys match, the _2 templates of news and setbacks are aligned on page 1, and SERIES GEOMETRY blocks --png
    when widths still differ.
  - A single waffle grid sits next to the dashed line of the side text, with bigger squares, never at the far left.
  - specs/slides.yaml is generated: Pierre's targets go in specs/overrides.yaml, then run tools/make_spec.py.
- Google Trends (22 Nov 2026, rewritten after the control curves): « weather » and « youtube » stay flat, but every small
  term moves together (stablecoins, AI insurance, managing general agent, general agent, chatgpt insurance): up from July
  2025, same drop the week of 12 July 2026, collapse in October 2026. Google changed how it counts small terms, not big ones,
  so dividing by a control term fixes nothing. Never present a move since mid-2025 as a rise, a fall or a signal. The title
  of the Google slide is about the long rise since 2021, and a note explains the Google effect. Show Pierre the curves of
  each new market before applying this rule.

## Natural hydrogen first build (21 Nov 2026), each with its check
- A young market can have fewer than 12 rounds since 2024: ed156/ed157 are completed with the latest older rounds of the same
  startups, never left with the template rows (an in vivo CAR-T round, Starna Therapeutics, sat on Natural hydrogen's ed157).
  CHECK make_db_slides stops when it still has fewer than 12 rounds.
- An undisclosed round is never a « biggest round » bar ($0M Koloma on ed165p), and a half-year with only undisclosed rounds says
  « Koloma, undisclosed amount, in 1 round » over its bar, never a bare arrow. « 1 round », never « 1 rounds ». CHECK in
  make_db_slides (raises() skips amount 0, ann() writes the zero case, plural by count).
- S09 twin: a category with no public amount is left out of the rows (it drew « $nanM »). CHECK s09_from_base prints DROPPED.
- No word split by a hyphen at a line end (« iron- / rich », « source- / to-trap »): build.py wraps every hyphenated word in
  <nobr> (24 Nov 2026, our fonts have no non-breaking hyphen), CHECK HYPHEN_SPLIT (audit_layout) stays as the safety net.
- A name and its number stay on one line (« Ramsay / 3 »): build.py binds « Word N » with a non-breaking space.
- US English on every slide (« modeled », « license »); a proper name keeps its spelling (« Petroleum Exploration Licence »).
  CHECK check_results « British spelling ».
- One round, one figure across chapters: Koloma was « $245M » on 3 slides and « $246M » on 6. Use the base figure. CHECK
  check_results « one round written two ways » (same company, amounts within 3%).
- A summary line that names several startups keeps each backer with its own startup (« Koloma $400M and Mantle8 $36M, with bp and
  Rio Tinto as backers » gave Snowfox's backers to the others). No check can see it: read every multi-company line once.
- One unit per fact in a deck: « 4,100 square kilometers » everywhere, not « 1,600 square miles » on one slide.
- Page 2/2 takes the title of page 1/2 (ed205 kept « Which startups scored big recently? » in every deck). CHECK import prints
  PAGE TITLE and copies it.
- Maturity score box (.maturity .score) is 180 px wide: at 330 px a low score ran past the left margin.
- Pierre, 21 Nov 2026 (Natural hydrogen review):
  - Category slides (sx_categories_n): the icon circle overlaps the top-left corner of the label box, as in the 4-row
    PowerPoint model (icon top = box top - 5.3 px). It sat 9 px lower on every slide made with sx_categories_n.
  - Estimates slide: the value cell holds the amount alone (« $4.6B »), never « $4.6B 2026 »; the year goes in the comment.
    CHECK check_results « estimates value with a year »; the research prompt says it.
  - A column of numbers is aligned the same way top to bottom (ranking « 4 » was left-aligned among centered numbers, a copy
    defect of the PowerPoint template). CHECK ALIGN_ODD (build.py) on every x/ template of the deck.

## Stablecoin payments first build (22 Nov 2026), each with its check
- A company that the S01 radar (ed007p) places outside the market is never a player on another slide. The live S05 and S12
  compared Tether, Circle, PayPal and Ripple: both twins were rewritten with players from inside (Bridge, BVNK, Rain…), as the
  S04 Neocloud rule does for pains. A sentence may still name it (« bought by Stripe »). CHECK tools/check_outside.py (run by
  rebuild.sh, OUTSIDE PLAYER blocks --png).
- (skip_rounds line of 22 Nov 2026: replaced by the 24 Nov 2026 rule below, the base rules decide.)
- A favicon that two sites share is the host's icon, not the company's (MoonPay showed Vercel's triangle). CHECK
  import_research refuses it and prints FAVICON SHARED; known cases go in NO_FAVICON.
- (Stablecoin payments Trends line of 22 Nov 2026, `to_today` and ÷2: replaced by the 24 Nov 2026 rule below.)
- Market size is the revenue of the companies, never the money that flows through them. When the research only measures flows
  ($643B of stablecoin payments a year), the deck keeps the live revenue figure and explains it as flows × a take rate written as
  our assumption (0.8%, slides 43-44). Pierre approved, 22 Nov 2026. No check: read the size slides against the live S03.
- The market name of import.args (--name) is written as in a sentence (« stablecoin payments »), so titles never capitalize it
  mid-sentence; a proper name keeps its capitals (« In Vivo CAR-T »).
- Investor names: a lead whose short form is a generic word (« led by Blockchain » for Blockchain Capital) keeps its full name.
  Category words keep acronyms (« payment APIs », never « payment apis »). Done by make_db_slides (GENERIC_INV, case rule).
- Pierre, 22 Nov 2026 (Stablecoin payments review): every recommendation of the review page accepted (7 SIGNAL slides, the
  domestic-share and Circle-margin extras, the donut shares, the rewritten S04, S05, S09 and S12, the S11 live slide replaced by
  the deck's ed199p in the retour).
- Step and risk cards (`LABEL\n\nbody`): the label is everything before the blank line, written on ONE line; the box wraps it. A line break inside the label pushes its second word into the body (AI in insurance, 22 Nov 2026). CHECK LABEL SPLIT (import).

## MGA first build (22 Nov 2026)
- Segment names (pain and value) are checked BEFORE they are proposed to Pierre: no word over 10 letters, since they go in capital
  card labels (« Business policyholders » had to become « Business clients » after approval). CHECK SEGMENT WORD TOO LONG
  (make_market_prompts.py).
- Round sentences from the base read « an $80M Series C » and never « for its specialty commercial »: when the company's own
  description is too long, the sentence uses `decks/<h>/cat_phrase.yaml` (« for its specialty business insurance »); a plural
  noun of people (« Homeowners insurance… ») is never read as a verb (make_db_slides.py).
- A market whose Google curve is noise (Pierre's call, MGA) has no Google slide: `ed039p: {drop: true}` in edits.yaml, and
  ed032 lists seven SIGNAL slides instead of six plus Google.

## AI data center first build (22-23 Nov 2026)
- (AI data center Trends rendering C of 22 Nov 2026, `dash_from`: replaced by the 24 Nov 2026 rule below.)
- Sibling rows of a table hold the same number of lines (Pierre, 23 Nov 2026, AI data center « Which pains deserve attention
  first? »: pains on 1 line next to pains on 2). Short values (« 17 GW », « $1.4B ») never wrap. CHECK: audit_layout ROW_LINES, LIST_LINES (rows with only inline styles, e.g. league tables)
  (same-class siblings in a mixed grid, which CARD_LINES skipped) and VALUE_WRAP; the key-trend template's value boxes are
  100px wide and nowrap (they were 36-43px).

## MedTech first build (23 Nov 2026), each with its check
- The research prompts copy the structure of the reference deck (in vivo CAR-T); a market name the other LLM leaves in a
  result (ed097 kept « in vivo CAR-T » in its title) is now a problem in tools/check_results.py, not a REVIEW line. The
  import already refused it (MODEL MARKET LEFT blocks --png); the check now catches it as soon as a result comes back.
- One company = one id in nmp-logos. Two ids with the same domain (pear-therapeutics + peartherapeutics) make find_logo give
  up and the deck draws an initials tile. Check: import_research.py prints LOGO AMBIGUOUS with the ids; merge them in
  nmp-logos/index.csv (keep the base id, old file in bad_files). index.csv is CRLF: keep it CRLF when rewriting it.
- Market sizes of $1,000B and more are written in trillions ($1.06T): tools/pp/pp_prepare.py money().
- A Trends curve cut before mid-2025 shows its real period under the chart (live.yaml `period:`, pp_trends.j2), never
  « last five years ».
- Database rows: the line limit counts the joining words around the publisher (tools/make_db_slides.py, margin 10).
- Numbers of 1,000 and more always carry a thousands comma, in templates too (share_waffle printed « 1230 of 1614 », MedTech).

## Pierre, 24 Nov 2026 (merge of the 8 delegated returns), each with its check
- Google Trends, ONE look for every deck: the curve is cut at 2025-07-27 (`cut: '2025-07-27'` in live.yaml ed039p), the caption
  gives the period (« November 2021 to July 2025 »), the title and the ed032 line speak of the rise up to mid-2025, and the note
  says Google changed how it counts small terms in mid-2025. This replaces `to_today` (Stablecoin payments), `dash_from`
  (AI data center) and the cut in May 2025 (AI in insurance): the options stay in pp_prepare only so old states rebuild. A term
  at 0 or « <1 » most weeks before the cut has no Google slide (MGA). CHECK: pp_prepare.trends applies the cut by default
  and prints TRENDS TEXT (blocks --png) when the date or note still speaks of « the last five years » or « lately ».
  The line comes from build.py, so rebuild.sh greps the build log for it (it was printed but never seen, Legal AI 6 Dec 2026).
  It then caught IBD Therapeutics: title « doubled » on a ×1.76 curve, and the stat label rounds to 0.5 (×2). Under ×3, set
  `stat` to one decimal (×1.8) and write the title from it (« rose by about 80% »).
- A doubtful round is fixed in the base by the base rules (nmp-seo RULES 131: a round sourced only by a database such as Forge
  stays counted, low confidence; a repeat of an earlier round is removed), never hidden from the slides by a deck conversation.
  skip_rounds.yaml is empty and stays for a round the base cannot fix yet. A round already ruled on goes to checked_rounds.yaml
  (round id + rule), so WEAK ROUND SOURCE and ROUND EXTENSION do not warn about it again.
- A Trends title that names a multiple (« doubled », « tripled ») matches the stat shown (« doubled » on ×2.5 slipped
  through on Longevity, 24 Nov 2026). CHECK: TRENDS TEXT in pp_prepare.trends.
- Database slides of a thin market (24 Nov 2026, Natural hydrogen): a bar with rounds but no public amount reads « Undisclosed »,
  never « $0M » (make_db_slides sets lab, fundbars shows it); « most active investors » with one deal each is dropped.
- A company the radar places outside but the market definition includes (Function Health, preventive testing in Longevity v3)
  leaves the radar corner, replaced by a clearly outside company with a logo (Calm). OUTSIDE PLAYER finds it.
- The PDF name starts with a capital letter whatever the deck header says (build.py).
- Google curves are drawn smooth: 3-week median, then a 5-week average for the drawing only (Pierre, 24 Nov 2026, « lisse toi-même »:
  small whole numbers drew steps). The stat (×N) is computed before the average, so it never moves. No re-download needed for that.
- S09 (ed168p) has 7 rows at most: a category that would make an 8th row is merged into « Other » in cat_short.yaml (Advanced
  nuclear, 24 Nov 2026: 8 rows pushed the table into the title). cat_short.yaml keeps the short names of the live S09 slide.
- A logo found by adding a suffix to the name (« Wyre » -> wyre-ai) must belong to the same company: same domain in nmp-logos, and
  never an « -ai » guess without a domain (Wyre showed the logo of Wyre AI, Stablecoin S11-01, 24 Nov 2026). import_research.logo checks it.
- A market term too rare on Google (0 most weeks before the cut) gives way to its wider parent term, and the text says so
  (In vivo CAR-T follows « car-t », Pierre, 24 Nov 2026). A curve with values of only 0 to 8 before the cut draws a staircase:
  the drawing is smoothed (rule above), no new download is needed.
- « a » or « an » before an amount follows the figure as printed, after rounding (« an $11.9B » became « an $12B »,
  Neocloud): tidy_numbers fixes the article, CHECK: tools/check_article.py (ARTICLE AMOUNT, blocks --png).
- OUTSIDE PLAYER on a hand-made slide: the outside company leaves the slide, the note counts what is left (IREN left the
  Neocloud setbacks grid, now five operators).
- Companies shared by two markets are described the same way in both decks (AI in insurance and MGA, Neocloud and AI data
  center): the later deck copies the earlier one's wording for the same fact.

## Synthetic biology first build (26 Nov 2026), each with its check
- A segment name that does not fit a two-line label (one long word: « Biofoundries », « Therapeutics ») gets a second word or a
  hyphen before the deck is built (« Robotic biofoundries », « Bio-manufacturing »), and keeps it everywhere. CHECK check_results
  (one-word label, word longer than WORDMAX).
- A list of company names (« EvolutionaryScale, eGenesis ») is never cut or renamed to pass WORDMAX: the layout audit (WORD_SPLIT)
  judges it. A label measured on a build that holds on one line raises its WORDMAX in specs/overrides.yaml, never a shorter name.
- The S03 twin (ed052p) takes the market size of the deck's own size chapter (ed045), never an older figure of the live page;
  the live image is replaced at delivery. CHECK: read ed045 and ed052p side by side at step 5.

## Waffle legend (26 Nov 2026)
- A waffle never says « one square = 1% »: the line is gone from `share_waffle.j2`, no option brings it back (Pierre said it on several decks, then again on Synthetic biology slide 33). CHECK: `SQUARE_LEGEND` in audit_layout.py.

## FemTech first build (26 Nov 2026), each with its check
- A radar corner (S01) that the market definition includes leaves the corner (Progyny = fertility financing, inside the femtech
  definition, named on 13 slides): replaced by a clearly outside company with a logo (Calm), the live S01 goes into the retour.
  Same rule as Function Health (Longevity). CHECK: the import lists « radar corner X is named on » for every corner.
- A product-page twin read by OCR carries reading noise (« 7 5 employers », « treatments to men iS »): read every twin text
  against the live slide before the first build. CHECK: grep live.yaml for a lone digit or a two-letter word in capitals.
- The S03 twin (ed052p) takes the CAGR of the deck's own chapter (ed051, ≈15%) as well as its size (ed045), and its note names
  the publishers the deck really uses (the live note said Precedence, the deck uses Mordor).
- A donut whose categories changed since the live page (5 old categories, 6 base categories) is redone on the base categories:
  the old shares are kept where a category maps one to one, and a merged old slice is split by the money each new category
  raised since 2024 in the base, written in the note (femtech: 13% of other women's care -> 7% pelvic, 6% cancer tests).
- The S10 grid (pp_grid) takes `rows_above: true` when a row label is long (« Software self-management » ran off the left
  edge): labels sit above each row, as on the live slide.
- `tools/atelier2/icons.py` run without /home/claude/icons/node_modules writes an EMPTY icons.json (every emoji then shows
  EMOJI_UNMAPPED and a JS_ERROR on the myths slides): install lucide-static and @phosphor-icons/core first, never commit an
  icons.json under 100 icons.
- `tools/build_sources.py` rewrites edits.yaml (key sources): comments and flow lists of edits.yaml are lost, so a later
  text replacement on edits.yaml can silently miss. Edit edits.yaml through yaml load / dump after build_sources has run.
- A Trends title names the multiple the slide prints (the ×N stat, peak against a typical week), not a ratio of half-years
  computed elsewhere (×1.82 half-years, ×2.5 on the slide: « more than doubled »). CHECK TRENDS TEXT.
- Two surveys on the same benefit can both be right when they measure different employers: KFF 27% (firms of 200+ workers
  with health benefits) and Mercer 54% (employers of 500+) for IVF in 2026. Each slide names its population.
- A row of a contrast slide stays between 70% and 90% of its box (CHECK FILL): about 50 to 58 characters.
- Known open issue: the Australia leader line of the worldmap ends inside its text when the text is on 3 lines (ed183).
- A lesson of the survivors slide (pp_survivors) holds on one line: 37 characters at most (39 broke onto a second line with one
  orphan word on 4 of 5 rows of femtech, 26 Nov 2026).

## Product-page replacement (27 Nov 2026)
- When a replaced slide changes its title, its alt changes everywhere it is used: the file alt, `custom.v1_sections` of the page AND every `custom.encarts` entry that shows it (femtech-top-investors kept the old S02 alt after the first import).

## AI market research, first build (27 Nov 2026)
- The deck name (`--name`, plan `name`) and the footer label are the market's short name from data/market_labels.txt (« AI market research »), never the long catalog name (« AI-Powered Market Research Industry »): the long one pushed four titles to three lines. CHECK: build.py refuses a footer label not in the list.
- YES / NO in a research file must be quoted: YAML reads them as true / false and the slide shows « FALSE ». CHECK: check_results prints « YES or NO without quotes ».

## Quantum sensing, first build (27 Nov 2026)
- A round dated only by its year in the base (« 2022 », Infleqtion's $110M) shows the year alone on the biggest-rounds slides, never a guessed quarter: make_db_slides.py crashed on it. CHECK: make_db_slides.py handles year-only dates.
- A value with « : » inside in a research file must be quoted, or the YAML does not parse (note of signal 5, Infleqtion backlog). CHECK: research_fix.py of the deck quotes it; the extras writer fails loudly on a block that does not parse.
- A twin of a live slide whose live text is cut mid-sentence (S07 threats of quantum sensing: « between laboratory demos and ») is completed in the twin, and the live slide is replaced with the twin.
- On the acronyms slide (ed011) the text under an acronym is the key 2 below it (CAR 6 -> 4, LNP 11 -> 9, LVV 15 -> 13, LD 19 -> 17, CRS 23 -> 21, MRD 27 -> 25). The deepfake and quantum sensing writers put four texts under the wrong acronym (KYC over the IDV text). CHECK: check_results prints « REVIEW ed011 pair » for each acronym, read them before the build.
- A live twin made by live_from_specs reads the live slide by OCR: names and notes come out wrong (« Ion@Q », « quantum sensini »). Read every text of each twin against the live image before the build.
- make_db_slides.py takes today's date by default (it was fixed at 12 Nov 2026, so the « last twelve months » window of every rebuild went stale).
- A round amount in a research text that disagrees with the base (NVision, $55M in its release, $38M in the base) is left out of the text and signaled to Pierre, so the deck never shows two amounts for one round.
- The product-page S09-02 (« Which <market> startups got the biggest checks lately? ») is rebuilt from the base with tools/pp/raises_from_base.py: one bar per startup, its biggest equity round of the last two years. The logo comes from the base company id, never from the short display name (« NVision » fetched another firm's favicon).
- EdTech Trends term (28 Nov 2026): « ai tutor » kept (2023 average 6.6, 2025 average 14.9 up to the cut, no ambiguity). « edtech » and « education tool » stay flat up to July 2025, « ai learning » rises more but also means learning about AI. The S02 twin uses « ai tutor », and the live S02-01 (« edtech ») is replaced with it.

## EdTech, first build of the new pipeline (28 Nov 2026)
- World map: a leader line never runs over its region text. Australia and Latin America start from the text corner by default
  (the « middle » of the facing edge sent their lines through the last line of text). CHECK MAP_LINE_ON_TEXT (build audit).
- Live twins read by OCR: every label is checked against the live image before the build (ed171p came back as
  « cademlcimastely » and an empty first row; the row labels sit under each band on the live slide, one row lower).
- The market name keeps its own case everywhere, live twins included (« EdTech », never « edtech » copied from a live title).
- One figure per fact across the deck: a live twin with an older figure takes the latest one (Duolingo 12.7M became 13.1M
  paid subscribers, Q3 2026), and the product-page slide is replaced with it.
- A research grid that comes back transposed (company columns, one-word headers) is rebuilt in the reference shape in
  research_fix.py; a row name over 10 letters (INSTRUCTURE) is swapped for another sourced company.
- Pain segment names that are a single long word (Universities, Employers) become two short words on the cards
  (College campuses, Corporate employers), so every « Which categories » label sits on 2 lines.
- A logo sent as a wide wordmark also needs its square symbol in nmp-logos (`add_logo.py --symbol`), or deck tiles fall back to
  initials (10 of Pierre's 28 Nov logos). find_logo now returns a symbol-only company when a symbol is asked (Relay, Exscientia
  drew initials). After a logo batch: rebuild every deck whose logos_missing.txt names one, and check that list is empty.

## AgriTech, first build (29 Nov 2026)
- The live S01 radar must follow the current market definition: v3 includes technology-led indoor farms (Oishii) and farm
  machinery with tech (Deere), so both left the corners for clearly outside companies (Beyond Meat, Instacart). OUTSIDE PLAYER found it.
- A corner company named in a sentence elsewhere must not contradict its corner text (Caterpillar « machines far from farms »
  while S11 said it bought Monarch Tractor's assets). CHECK: OUTSIDE MENTION (check_outside.py, printed by rebuild.sh, for the eye).
- Google Trends: when every term falls back to its 2021 level after mid-2026 (all five AgriTech terms did, by 3 to 5 times), the
  cut at July 2025 stays the rule; the term kept is the one with the clearest rise up to the cut (agricultural drone, x2.5).
- Market size with no full-scope study: our own estimate is the midpoint of the two estimates whose scope is closest to the
  definition, the narrower and wider ones framing it in the text (AgriTech $35B = Compare $34B and Econ $36B, Emergen $25B too
  narrow, TBRC $39B too wide). The CAGR range is the lowest and highest published rates around the base case.
- Every live slide has its twin in the deck. The reference deck has no slot for S11 (pp_killers, « What broke these startups »)
  nor for the survivors slide, so AgriTech carries them as extras pp_s11 and pp_s11b after ed200. CHECK: « live.yaml: slide not in
  deck » is now printed by rebuild.sh and blocks --png.
- nmp-logos: an id must name the company of its domain (« kalera » held the 80 Acres Farms logo, 80acresfarms.com); renamed.

## AI accounting, first build (29 Nov 2026)
- A product-page twin copies the words of the live slide, never its OCR debris. The S01 corner texts of AI accounting read « what it €alls'50/50 » and « so it is , on the edge », AI drug discovery's Schrodinger corner was unreadable, and the row labels of the AI accounting S10 twin read « Lill a LpERE My ob ». The import now prints OCR GARBLE and blocks `--png`. Fix the text by reading the live image.
- A map region named with a short form the map does not know (« NZ ») puts its dot on the default region (East Asia). Keep the short name and give `at: [x, y]` (New Zealand: 713, 535).
- Research text fixes in `research_fix.py` must run on the original result files: copy them again from the uploads before each run, or a new fix whose old text was already changed silently does nothing.
- Segment and buyer labels: words of 11 letters or fewer (« SOLOPRENEURS » and « AUDITORS » in a narrow box were cut), and sibling labels on the same number of lines (one-word labels get a qualifier: « SOLO FREELANCERS », « CLOSE CONTROLLERS »).
- Pain rows of the priority table: 50 characters or more each, so every row wraps to 2 lines (rows of 44 to 48 characters broke on 1 or 2 lines at random).
- The signals list (ed032) reads left to right as keys 5, 9, 11, 7, then 13, 15, 19: signal 1 goes in key 5, 2 in key 9, 3 in key 11, 4 in key 7. The import prints SIGNAL ORDER when the numbers do not read 1 to 7.
- One icon per step on a money-flow slide (ed109): the import prints ICON TWICE (AI accounting had 🔍 on two steps of the close and audit flows).
- Two slides of a deck never share a title (series pages and segment slides apart): the import prints TITLE TWICE. When the live S07 twin (ed142p) takes « What could go wrong for X? », iv_safety becomes « Which warning signs have already shown up? » (AI accounting, AI drug discovery and Stablecoin payments had both).
- The market name keeps its capitals in every sentence: the prepared twins wrote « ai accounting » in the notes of S07, S08 and S09 (138 lines fixed across live.yaml files). The import prints MARKET CASE.
- An extra slide whose anchor is missing is dropped: the import prints « extra slide: anchor not found » and now blocks `--png` (Stablecoin payments, 30 Nov 2026: the survivors slide vanished because its anchor came later in extras.yaml). An extra anchored on another extra comes after it in the file.

## Smart glasses (30 Nov 2026, done in another conversation, merged 30 Nov)
- live.yaml wins over the research. When Pierre changes what a product-page slide shows (new pain columns for ed058, new
  donut categories for ed047p), rewrite that slide in live.yaml from the research at once, or the old live slide stays in
  the deck (happened with ed058: old columns and maker problems instead of customer problems).
- The market name replaces the model name in lower case in the middle of a sentence (« How much have smart glasses
  startups raised »), unless it starts with an acronym (« AI in drug discovery »). Fixed in import_research.py.
- ed061 labels (5 buyer groups under the pain table): about 7 letters per word at most, 2 lines (DAILY USERS, VIDEO
  MAKERS, SPORT LOVERS, FIELD WORKERS, SENSORY LOSS); set them in edits.yaml when the segment names are longer.
- iv_pipeline stage labels: 6 characters at most (LIVE, SOON); iv_fda labels: one word when the text is long.
- Research by agents (Pierre said yes, 30 Nov): one agent per chapter, a shared facts file with URLs to save searches,
  about 15 searches each; then check_results.py on every file and a read of each agent's doubts before importing.
- Smart glasses finish (30 Nov 2026): a twin dropped on purpose in edits.yaml (`drop: true`) no longer counts as « slide not in deck ». The redrawn « meta ray-ban » curve (no real CSV) was flat up to the July 2025 cut, so ed039p is dropped from the deck until Pierre sends the CSV. A survivors or extra slide anchored on another extra comes after it in extras.yaml.

## Military drones (1 Dec 2026)
- A company the startups base keeps in the market is treated as a player on every slide: a live twin whose note leaves it out
  (S10 « We left out … and Anduril ») is corrected in the twin, and the live image is replaced at delivery (Pierre, 1 Dec 2026).
- Google Trends peaks can come from news far from the market (military drones peaked in December 2024 with the New Jersey
  mystery drone sightings): the text names the real cause of the peak.
## Space economy, first build (1 Dec 2026)
- A live twin label read by OCR can be garbage ("$13n 9148" as the first column of the S10 grid): OCR GARBLE now flags a "$13n"-like token (a dollar figure followed by a lower-case letter). Check: import_research OCR GARBLE.
- What the startups base holds is never reopened (rule in Content): SpaceX, listed since June 2026, stays a player.
- The donut ed047p splits the market on OUR value segments, never on a study's sectors (Space economy copied the SIA revenue groups): CATEGORIES MISMATCH donut now blocks the build; no own estimate, then drop ed047p and ed048. Check: import_research CATEGORIES MISMATCH donut.
- A title never says « 80% » when the slide's own figure is another number (ed090 said 80%, the note 89%): rewrite the title as « most of ».


## eVTOL, first build (1 Dec 2026, research done in the conversation, Pierre's choice)
- Research by agents in one turn: the session has a shared budget of about 200 web searches, so 9 chapter agents ran out near the end (ed188-ed189 came back no_data). Plan about 20 searches per chapter and a shared facts file read first.
- A fact stated by two chapters must say the same thing: the research said EHang flies paying riders (pipeline LIVE, ed096) while its Q2 2026 results still say « routine trial operations ». Before the build, grep every company's status words (LIVE, paid, commercial) across chapters and keep the most recent primary source.
- Market size of a pre-revenue market: the bottom-up sales of the makers that publish them ($250M, mostly Joby's Blade flights) beat a study's $1.4B; the S03 twin follows ed045, the live S03-01 is replaced at delivery.
- A donut where only 2 categories have sales is too weak (ed048 has 3 fixed cards, 2 categories leave a hole): ed047p and ed048 are dropped from the deck, the live S03-02 stays online until a better split exists.
- Contrast slides find their logo from the right-hand name (« JOBY »): a short name maps to the base name in import_research.py, else the slide shows an initials tile.
- The slides a product page really shows are in its `custom.v1_sections` (Shopify), not in nmp-product-pages `slides/manifest.csv`, which can lag: eVTOL showed S02-03 (Joby timeline) while the manifest had no S02 at all. Read v1_sections at step 0, before deciding which twins exist (1 Dec 2026).
- Military drones (1 Dec 2026): a market report describes buyers, money, orders and companies, never combat requirements or how a weapon performs. Per-unit pain-point deep dives (range, jamming, targeting needs) and « maximum customer value » texts about field effectiveness are left out of weapon markets; the business framing (contracts, acceptance, oversight) is kept.
- edits.yaml replaces a slide's whole `t` (and `rows`, `items`, `regions`): an edit of a few keys must carry every other key of the slide, or the slide loses them (SERIES MIXED, GRID_HOLES on Military drones, 1 Dec 2026).
- A text read from a live slide image is checked by eye against the image: a dotted line misread as « $3 | » ended up in an S10 row label (AI agent observability, 2 Dec 2026). Check STRAY_BAR in build.py.

## Longevity biotech, first build (3 Dec 2026, research done in the conversation)
- Money-flow slide (ed109): the bottom row reads right to left, so steps 5 to 8 go in keys 12, 10, 11, 13 (keys 9, 7, 6, 8 for steps 1 to 4). A writer that listed steps 5 to 8 as 13, 11, 10, 12 showed them in reverse. Check: look at one flow slide per deck in the sheets of 6.
- A live twin copies the live slide, but not its defects: the live S10 had a blank tile (NewLimit's logo pasted off the tile), three logos piled on one another and OCR garbage as row labels. The twin is corrected (logo in its tile, one tile per logo, row labels read on the image) and the live image is replaced at delivery. Check: OCR GARBLE now flags « =u », 4 short capital words in a row and an S10 row label that does not start with a capital.
- A short company name that is only digits names nobody (« 199 Biotechnologies » became « 199 » in ed167): co_short keeps the full name. Check: make_db_slides co_short.
- A live twin risk that a fresh fact contradicts is rewritten (S07 « funding keeps falling » while Q1 2026 was up 56%): the twin says « funding falls back after the 2026 rebound », the live S07 is replaced at delivery.

## Fraud prevention, first build (3 Dec 2026)
- The signals list (ed032) reads its 7 texts in the order 5, 9, 11, 7, 13, 15, 19 (left to right, then the second row), not in key order. Signal N of the list is the subject of SIGNAL slide N. Check: SIGNAL ORDER now also compares each list text with the title of its SIGNAL slide (it caught Longevity too, fixed and rebuilt).
- Key sources come in pages of 5: sources_key.yaml has 5, 10, 15 or 20 rows. A part-filled page kept the rows of the reference deck. Check: build_sources.py stops on a row count that is not a multiple of 5.
- A category name inside a sentence of db_text is in lower case (« ahead of account and identity fraud »). make_db_slides.py lowers {db.catN} when it is not at the start of a sentence.
- A series whose later page had no data is renumbered (ed192 « 1/2 » alone once ed195 was dropped): import_research.py does it before SERIES MIXED.
- OCR row labels of a live S10 (« De eT ee ee eee | FF ») are refused: OCR GARBLE checks each row label for real words.
- S09 « top startups »: a row with fewer than 3 logos is completed with the biggest raisers of the same category since 2024, then the other startups of the category in the base (Payment fraud had Casap alone, Senolytics had no logo at all). The names under the category stay those of the last 12 months, logo or not. s09_from_base.py does it.
- Trends term choice, Longevity and Fraud prevention (3 Dec 2026): « longevity » kept (x2.5 up to the cut) over « how to live longer » (x1.7), « live longer » (x1.5) and « longevity biotech » (0 most weeks). « fraud prevention » kept (x2.1, steady); « deepfake scam » is at 0 most weeks before the cut, « fraud issue » peaks on a one-off spike in March 2024, « cybersecurity » is outside the market. The live S02 of both markets was replaced with the twin.

## IBD Therapeutics, prep (5 Dec 2026)
- `model_words` (words of the model markets the LLM must not leave) never lists a word that is normal in the new market. IBD: « T cells », « in vivo » and « agent » (biologic agents) removed, they belong to the field.
- A segment name is one short word group that fits a pill (« Gastroenterologists » → « Gut doctors »): make_market_prompts warns, rename before sending the prompts.
- Trends term choice, IBD Therapeutics (5 Dec 2026): « ibd treatment » kept (2022 average 29, 2025 average 43 up to the cut, x1.5). « crohn's disease » falls (49 to 42) and « ulcerative colitis » stays flat (20 to 22) up to the cut. All three fall back near their 2022 level from October 2026, as AgriTech did: the cut at 2025-07-27 stays.
- check_results « reference market name left » matches CAR-T as a word only: « scar-targeted » held IBD at 1 problem (5 Dec 2026).
- A live product page can contradict itself: IBD S01 puts Pfizer and Lilly outside, while live S05 and S12 compared AbbVie, Takeda, J&J, Lilly and Pfizer. The twins are rewritten with insiders (Spyre, Caldera, Agomab, NImmune, cAMPfield), as for Stablecoin, and Pierre is told the live slides contradict S01.
- In a sentence or a title the market name keeps the deck's case (« IBD therapeutics »), never the label case (« IBD Therapeutics » came back in 20 research titles, IBD 5 Dec 2026). CHECK: MARKET CASE « label case » in import_research.
- A Trends stat is « peak against a typical week »: « rose by half » was written for a ×2 stat. The title uses the slide's multiple (IBD, 5 Dec 2026).
- iv_fda steps run left to right in time: the research LLM put APPROVAL before PHASE 3 by key order. Look at the drawn order, not the keys.
- A favicon or logo taken after a buyout is the buyer's (ventyxbio.com shows Eli Lilly): NO_FAVICON, initials until the real logo comes.
- db_text sentences that rank stages or rounds read the base: « Seed was the most common round » was false for IBD (Series A 8, seed 2). Write the sentence for the order the figures give.
