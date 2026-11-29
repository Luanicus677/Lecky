---
name: picture-research
description: Find varied, colourful, striking pictures with free licences for a page of readlecky.com (a source page, a chapter, the About page). Builds a numbered mood board of candidates from Wikipedia articles, Wikimedia Commons, Openverse, museum open-access collections and Geograph, picks two or three that make the page unlike its neighbours, checks each licence on its record, and places them with honest captions. Use whenever adding or improving pictures on the site.
---

# Picture research for readlecky.com

Every source page already has a title page or a facsimile crop of the passage. That is the baseline, and it makes the
pages look alike. This skill is for the second layer: pictures that make a reader stop scrolling. The model is the
Bentham page (`content/ref/bentham-defence-of-usury.md`): his auto-icon in its wooden cabinet beside Adam Smith’s bronze
against St Giles’ and a blue sky, and the panopticon plan at the end, because the man defending “projectors” was one.
`example-moodboard-bentham.jpg` in this folder is the board those three were picked from.

## 1. Aim for two or three pictures of different kinds

1. **The person in an unexpected form**: statue, tomb, death mask, auto-icon, caricature (Vanity Fair’s “Spy”), coin,
   medal, bust. Prefer these to the standard engraved portrait, which every page would otherwise have.
2. **The place, today**: the site of the event or a landmark tied to the story, in colour and good light (the Witch’s Stone
   and Dornoch Cathedral on the Burt page; the Royal Mile for Smith). Look for unusual views: from behind, at night, in snow,
   autumn trees, a close-up of a detail.
3. **The thing itself**: the object, manuscript or building the text is about (the Missorium of Theodosius I; a sixth-century
   manuscript of the Theodosian Code; the 1627 engraving of Bamberg’s witch-prison).
4. **The subject in its own time**: woodcuts, broadsheets, paintings of the event or idea, as near the period as possible
   (the 1589 Peter Stumpp broadsheet and the 1517 *Emeis* werewolf for Boguet; Schongauer’s *St Anthony* for demons in beast form).
5. **The idea made visible**: a plan, map or diagram (Bentham’s panopticon).

Avoid: three pictures of one kind; a second dry portrait; modern illustrations, fan art, AI-generated images; gore that is
there only to shock (ask the owner first; e.g. Bentham’s real preserved head was offered, not used).

## 2. Where to look (tested from this machine, Nov 2026)

| Source | How | Licences | Notes |
|---|---|---|---|
| Wikipedia articles | `--wiki Title` | as on Commons | Editors have usually chosen well. Try the person, the place, the object, and broad topics (“Witch trials in the early modern period”, “Classification of demons”). |
| Wikimedia Commons | `--commons "query"`; also `Category:<Person>` pages and their subcategories (statues, graves, caricatures) | varied: check each | Main source. Rate-limits this machine (429). |
| Openverse | `--openverse "query"` | commercial-use CC only (filtered) | Flickr and other collections: best for colourful modern photos of places. |
| Cleveland Museum of Art | `--cleveland "query"` | CC0 | Full images download. Prints, drawings, paintings. |
| Wellcome Collection | `https://api.wellcomecollection.org/catalogue/v2/works?query=...&include=items` | mostly CC BY 4.0 | Medicine, magic, witchcraft, executions. Also on Commons as “… Wellcome V00…”. |
| Library of Congress | `https://www.loc.gov/pictures/search/?q=...&fo=json` | check each item | Prints and photographs. |
| Europeana | `https://api.europeana.eu/record/v2/search.json?query=...&wskey=api2demo` | check `rights` per item | European museums and libraries. |
| Geograph | `https://www.geograph.org.uk/photo/<id>` (image URL in the page) | CC BY-SA 2.0 | Britain and Ireland places; fallback when Commons refuses a Geograph photo. |
| Internet Archive | `tools/ia_page.sh ID N out.jpg` | public domain scans | Plates and frontispieces inside the scanned books; 1911 *Britannica* plates. |

Not usable from here: the Met and Rijksmuseum search APIs (retired, HTTP 410); NYPL Digital Collections (bot wall: do
not get round it); Art Institute of Chicago (search works, image downloads refused); Gallica, HathiTrust and Google Books
page images. If one of these holds the perfect picture, tell the owner, who can download it in a browser.

## 3. Method

1. **Read the page.** Who, where, what object, what is surprising? Write 4–8 search ideas across the five kinds, including
   odd angles: “<person> grave”, “<person> caricature”, “<person> statue”, “<place> autumn”, “<object> replica”, and the
   Wikipedia articles for the person, the place and the topic.
2. **Check the neighbours.** Look at what nearby pages and the Old Books gallery already show, and do something different.
3. **Build the mood board** (thumbnails come slowly because of rate limits; ~15 candidates take a few minutes):
   ```
   python3 tools/picture_board.py <scratchpad>/board --wiki "Jeremy_Bentham" --wiki "Panopticon" \
       --commons "Bentham auto-icon" --commons "Adam Smith statue Edinburgh" --openverse "Royal Mile Edinburgh" --per 5
   ```
   Look at `board.jpg` once; `candidates.tsv` maps the numbers to files and pages.
4. **Pick two or three.** Colour and contrast; one clear subject that still reads as a 360×240 card; a real connection to
   something on the page; different kinds; an original over a replica, but a replica is fine if the caption says so.
5. **Check each pick’s record** and download it:
   ```
   python3 tools/commons_info.py "Exact file name.jpg" --save <scratchpad>/pick.jpg --width 960
   ```
   For other sources, read the item page for creator, date and rights.
6. **Verify any fact you put in a caption** beyond the record, normally against the Wikipedia article on the person or
   object (fetch the article page; keep to what it says). Anything from memory comes out.
7. **Resize and place** (section 5), build, `python3 tools/make_thumbs.py`, build again, take one screenshot to check the
   layout, run `python3 tools/linkcheck.py`, commit, and list the files and licences in `notes/run-log.md`.

## 4. Licences and credits

- **Usable:** public domain (PD-old, PD-Art, PD-US-expired, PD-Britannica, …), CC0, CC BY, CC BY-SA, GFDL, Wellcome CC BY 4.0,
  Geograph CC BY-SA 2.0.
- **Modern sculpture and buildings:** fine where the record carries freedom of panorama (`FoP-UK`, Ireland). Be wary in
  countries without it for statues (e.g. France, Italy).
- **Reject:** NC or ND licences; provenance like “found on the web” or a blog’s say-so (the cropped Missorium was rejected for
  this); no licence template; copyrighted modern artworks, banknotes, film stills; AI-generated images.
- **Credit line** inside the caption: `<span class="credit">Photo: <a href="FILE PAGE">Author, Wikimedia Commons</a> · CC BY-SA 4.0</span>`;
  for public domain, `<a href="FILE PAGE">Wikimedia Commons</a> · public domain`; museums: `Wellcome Collection, via Wikimedia Commons · CC BY 4.0`.

## 5. Captions and layout

- **Caption** = what it is, by whom, when, where it is now, from the record. Say “replica”, “restored”, “attributed”, or “the
  case has not been identified” when that is the truth. When a picture is this edition’s addition and not in the source, say so
  in the text (“period pictures added by this edition; neither is in Garinet”). Alt text describes what is visible.
- **Two pictures side by side:** `<div class="figure-pair"><figure>…</figure><figure>…</figure></div>`. Best for the
  correspondents or the place pair, and it avoids gaps.
- **`figure.float-right`** only beside a long paragraph: every h2 clears floats, so a tall picture beside a short paragraph
  leaves a blank gap.
- **`figure.wide`** for plans, manuscripts, broadsheets and maps (height is capped at 85% of the screen).
- **`figure.title-page.large.centered`** for a single tall picture at the top of a page (the About page’s statue).
- **Card picture:** the page’s thumbnail is its first title page, else its first facsimile. Add class `thumb-source` to the most
  striking figure to use it instead (Bentham’s auto-icon), then run `tools/make_thumbs.py`. It also becomes the link preview.
  The card is a 360×240 crop from the top (tall pictures) or left (wide ones); if the subject is elsewhere, add
  `data-thumb-y="0.63"` (or `data-thumb-x`) to the figure: the centre of the crop as a fraction of the height (width).
  Delete the old thumbnail before re-running when only the crop changed. Look at the card once.
- **Files:** 600–700 px wide for pairs and floats, 900–1000 px for wide figures, JPEG quality 80, in `assets/img/ref/`
  (source pages), `assets/img/rationalism/<chapter>/` (chapters) or `assets/img/about/`.

## 6. Rate limits

Commons answers this machine with HTTP 429 when asked too fast. The tools wait 6–8 seconds between thumbnails and retry. If
a file still will not come, wait a few minutes, or fetch it from the original source named on its record (Geograph,
archive.org, the museum). Wikipedia and Wiktionary APIs are often 429 from here; ordinary article pages load.

## Checklist

- [ ] Two or three pictures, of different kinds; colour where the subject allows
- [ ] Each tied to something actually on the page
- [ ] Licence read on the record; credit names author, licence and links the record
- [ ] Captions only from the record or a checked Wikipedia article
- [ ] Layout checked once in a screenshot (no gaps, nothing oversized)
- [ ] Card picture chosen on purpose
- [ ] Files and licences listed in `notes/run-log.md`
