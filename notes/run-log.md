# Run log

One dated entry per work session, newest LAST. Scheduled runs append here (see CLAUDE.md, 'Scheduled runs').
Each entry: what was done (source pages, notes linked, OCR fixes), findings worth the owner's attention,
dead ends, coverage after the run (`python3 tools/coverage.py`), and any 'Questions for the owner'.

## 2026-11-28 (interactive)
- Custom domain readlecky.com live (Porkbun DNS, GitHub Pages, HTTPS); sitemap.xml + robots.txt; Google Search Console
  (Domain property, TXT verification at Porkbun) and Bing (imported from Google).
- CLAUDE.md trimmed; old contents moved to notes/source-log.md. Helper tools added: tools/ia_page.sh, gbox.py,
  lecky_line.py, linkcheck.py, coverage.py.
- Coverage: 565/850 footnotes linked; about 76 notes cite nothing linkable.
- Scheduled task "Lecky footnote run" created: 02:43 and 14:43 Europe/Dublin, 45-minute runs in the worker session
  "Lecky scheduled worker". First run 28 Nov 14:43. Owner to check the weekly usage bar before/after the first runs.

## 2026-11-28 14:44–15:16 UTC (scheduled run)
Worked on vol. I ch. III (lowest linked share). Coverage there 85/184 → 101/184.
- New source pages (all read on page images, facsimile crops, translation drafts): augustine-de-genesi-contra-manichaeos (5 passages;
  notes 89, 90, 92, 104), seneca-epistle-31 (56), justin-martyr-first-apology (1), more-utopia (179), lessing-laokoon (55),
  plato-phaedo (163), heyne-opuscula-academica (61), denis-idees-morales (124, 141, 142).
- Extended: tertullian-de-anima ch. 9 (167), bacon-novum-organum aph. 79 (103), raoul-rochette-tableau-des-catacombes pp. 187,
  191–192 (6). 16 notes linked in all.
- Findings for the owner (added to lecky-and-his-sources / curiosities):
  - Seneca's "Deus nudus est", Lecky's only evidence that the gods were "emphatically said" to be naked, means God has no robe of
    office (*praetexta*); it is about rank, not bodies or art.
  - Heyne's p. 339 already cites and dismisses the Pausanias passage that Lecky raises against him.
  - More's "twenty on one gibbet" is a lawyer's boast in praise of English justice; More's Latin says "sometimes", Robinson's
    English "for the moste part".
  - Bacon gives theology as his *second* cause of the neglect of science; Lecky: "more than to any other single cause".
  - Augustine: Lecky's "Lib. v. cap. 25" is book I (the work has two books); note 89's "bone of his bone" gloss is from II.13 and
    concerns the soul, not Christ and the Church. Recorded on lecky-and-his-sources ("Wrong chapter"); NOT added to as-printed.md,
    since it may be Lecky's own slip rather than the printer's.
  - Curiosities added: the naked God (Seneca); a soul seen in ecstasy at Sunday service, just after Tertullian had preached on the soul.
- Not found (two quick searches only, not yet a dead end): Raoul-Rochette, *Discours sur les types de l'art chrétien* p. 71 (n19).
- Linkcheck: 0 broken links. Muse not used ($0).
- ALL: 581/850 linked; 193 unlinked notes cite a work.
- Questions for the owner: none.

## 2026-11-29 02:44–03:10 UTC (scheduled run)
Vol. I ch. III 101/184 → 109/184; then vol. II ch. VI 105/189 → 109/189. 12 notes linked.
- New source pages (all read on page images, facsimile crops, translation drafts): matthew-of-westminster-flores-historiarum
  (vol1-ch3 n102, n146; Yonge's English translation), magnin-origines-du-theatre (n143), loiseleur-crimes-et-peines (n157, n159;
  vol2-ch6 n4), lemoine-vitalisme-de-stahl (n121), taillandier-scot-erigene (n147, n148), legrand-daussy-vie-privee-des-francois
  (vol2-ch6 n174), montalembert-moines-doccident (vol2-ch6 n183). Extended: burney-general-history-of-music vol. I p. 174 (vol2-ch6 n134).
- Findings for the owner (on lecky-and-his-sources / curiosities):
  - Montalembert has Joseph II suppressing **124** monasteries worth **200 million** florins; Lecky prints 184 and "two millions"
    (checked on Lecky's page image). Possibly a printer's misreading; recorded under "Dates, figures and names", not on as-printed.md.
  - Silvester II legend: Lecky's oxen stopping at the Lateran door and the chapel "in the Basilica of St. Croce" are not in Matthew of
    Westminster, whom he calls "the original account"; Matthew has a two-horse cart and "a church called Jerusalem".
  - Erigena's "Scotus/Sotus … only a table's width" jest is under A.D. 883 in Matthew, not Lecky's 880 (translation only).
  - Loiseleur: Augustus himself crucified a slave for *eating* a quail (Lecky: "stolen"); France abolished torture in steps (1780,
    provisionally 1788, 1789).
  - Curiosities added: Erigena's table's width; hell as a bad conscience (Erigena); the emperor and the quail.
- Not resolved: Grote vol. ii p. 123 (vol2-ch6 n12): passage found in two other editions, Lecky's not found; Locke, *Treatise on
  Government* (vol1-ch3 n125): no Euhemerist passage found by keyword, so the attribution may be wrong; Romilly *Life* (n184):
  statistics scattered over three volumes, not attempted. Details in source-log.
- Not deleted: two stray images (`/l355.jpg`, `/l357.jpg`) written to the container's root directory by a shell mistake; a safety
  check blocked removing them. They are outside the repository and vanish with the container.
- Linkcheck: 0 broken links. Muse not used ($0).
- ALL: 593/850 linked; 181 unlinked notes cite a work.
- Questions for the owner: none.

## 2026-11-29 (interactive: owner's review notes)
- About page rewritten (who Lecky was, current status with live counts, how it is made, credits) with Lecky's Elliott & Fry portrait
  (from archive.org `cu31924071191468` n279) and Goscombe John's 1906 statue at Trinity (Commons, CC BY-SA 4.0).
- Wiktionary popups added to popups.js (same MediaWiki parse API); CSS class `figure-pair` for two pictures side by side.
- Curiosities: Wikipedia/Wiktionary links (Buckle, Bodin, Pico, what the deuce, Old Nick, Messalians, Charles the Bald, Hudibras,
  Butler, Hopkins, Nicholas of Lyra); "Forty years with a demon", "An ambassador to the Devil" and the ventriloquist item rewritten.
- Garinet: ventriloquist note reworded (Lecky's summary is fair; Garinet mocks the abbé Fiard, not the doctrine's report); Boguet
  section + Geiler von Kaysersberg werewolf woodcut (1517) and the 1589 Peter Stumpp broadsheet (Commons, PD).
- Wier: Belial and Council in Trullo links; edition-quibble sentence dropped from the abstract; Weyer's 1577 woodcut portrait (CC0).
- Binsfeld: Scribonius linked to German Wikipedia (no English article). Maury: Charles the Bald link. Burt: Edmund Burt link (the old
  Edward_Burt link was a disambiguation page), Dornoch placed in Sutherland/Highlands, Janet Horne paragraph (from Wikipedia, labelled
  unchecked), Witch's Stone (geograph, CC BY-SA 2.0) and Dornoch Cathedral (Commons, CC BY-SA 4.0).
- Not done: a picture of the ivory cover of Charles the Bald's Gospel-book that Maury describes (no Commons file could be matched to it
  with confidence).
- Later the same day: About shows only the statue (portrait removed, owner's choice). build.py now stamps every CSS/JS link with
  ?v=<hash> so browsers fetch new code at once (the owner saw no Wiktionary popup because of a cached popups.js).
  Pictures from Wikipedia's "Classification of demons" and "Witch trials in the early modern period" articles: Schongauer's
  Temptation of St Anthony (vol1-ch1 #werewolves), the Louisa Mabree cage-of-cats aquatint (vol1-ch1 #france; case unidentified),
  Klontzas's Hell (vol1-ch3 #decline-of-hell), the 1627 Bamberg Malefizhaus engraving (michelet-la-sorciere #treves-bamberg).
- Codex Theodosianus XV.7.8 page: abstract rewritten to explain why an actress could not leave the stage (infamia; "enchained for
  life", Lecky; release for baptism under an earlier law, this law adds the relapse clause); new first section "The Theodosian Code
  and the emperors who made it" with Louvre busts of Theodosius II (CC BY 2.5) and Valentinian III (CC BY-SA 4.0) and two pages of
  BnF MS lat. 9643 (6th c., PD). Facts from Wikipedia (Codex Theodosianus: commission 429, published 438, in force 1 Jan 439).

## 2026-11-29 14:44–15:06 UTC (scheduled run; worker restarted at about 15:06, wrap-up at 16:43)
Vol. II ch. VI (now the lowest share) 109/189 → 121/189. 12 notes linked.
- New source pages (read on page images, crops, translation drafts): tertullian-ad-nationes (n105), smith-wealth-of-nations (n172),
  bentham-defence-of-usury (n60), say-traite-deconomie-politique (n23, n171, n180), babbage-economy-of-machinery (n176),
  demosthenes-olynthiacs (n100). Extended: tertullian-de-spectaculis ch. 23 (n106), grotius II.12.20 (n51), turgot §§ XXVI-XXVII (n37).
  Work-level link: chevalier-lettres-sur-lorganisation-du-travail (n178).
- Findings (added to lecky-and-his-sources):
  - Babbage gives the towns' growth 1801-1831 as **132** per cent and Great Britain's as about 52; Lecky prints 123 and 51 (checked
    on Lecky's page image). Another apparent digit transposition, like Montalembert's 124/184.
  - Tertullian's man burnt alive as Hercules was in the gladiators' arena, seen "often"; Lecky puts him at the end of a tragedy,
    "occasionally".
  - Grotius on usury is cautious: the arguments that it breaks natural law "are not such as compel assent"; Lecky says he maintained
    "strongly" that it did not (noted on the Grotius page only).
  - The capital penalty for proposing to divert the Athenian theatre fund is in the translator Kennedy's note, not in Demosthenes' text.
- Not finished: Michelet, Origines du droit p. 368 (n68), see source-log.
- The worker process restarted mid-run; the run overran its window, and wrap-up was done at 16:43 UTC.
- Linkcheck: 0 broken links. Muse not used ($0).
- ALL: 605/850 linked; 169 unlinked notes cite a work.
- Questions for the owner: Lecky's figure discrepancies (Montalembert 124 to 184, Babbage 132 to 123) look like printer's digit
  slips. Should they also go on as-printed.md, or stay only on "Lecky and his sources"?
- Codex XV.7.8: + Missorium of Theodosius I (Theodosius I with Valentinian II and Arcadius; photo of the Mérida replica, CC BY 3.0,
  captioned as a replica; the 1911 Britannica plate of the original is PD but Commons rate-limited the download).
- Bentham, Defence of Usury: new first section with Bentham's auto-icon (CC BY-SA 2.0) and Stoddart's Adam Smith on the Royal Mile
  (CC BY-SA 4.0, FoP-UK); new section 'Bentham the projector' with Reveley's 1791 panopticon plan (CC BY-SA 4.0). New option: class
  thumb-source on a figure makes it the page's card picture (build.py + make_thumbs.py); the auto-icon is Bentham's card.
- Picture research written up as a project skill: .claude/skills/picture-research/SKILL.md (with the Bentham mood board as
  example); new tools/picture_board.py (Wikipedia/Commons/Openverse/Cleveland candidates -> numbered board) and tools/commons_info.py.
- Picture-research skill used on Llorente: new first section 'The inquisitor who opened the archives' with Goya's portrait of
  Llorente (1809-13, MASP, PD) and Goya's Escena de Inquisicion (1808-12, RABASF, PD; the page's card picture), and Berruguete's
  St Dominic presiding over an auto-da-fe (c. 1493-99, Prado, PD) in the Seville section. Rejected: 1770 view of the Castle of
  San Jorge (unknown artist, date only from a blog). thumb-source now also sets og:image; thumbnail regex allows extra attributes.
- Picture-research skill used on the two most-linked one-picture pages.
  Malleus (all three are figure.wide at section ends: the sections' prose paragraphs are too short for floats):
  Kininger's incubi in hair-273 (Commons Incubus.jpg, PD-Art; Commons dates it 1795, Wikipedia's Incubus caption 1879:
  the caption gives both); Baldung's Witches' Sabbath 1510 in femina-65 (Met 19.28.2, CC0; card picture); Wickiana
  execution at Baden, 4 Nov 1585, in cologne-461, tied to the "secular arm" sentence (Wickiana5.jpg, PD-Art).
  Hutchinson: Devon witches plaque, Rougemont Castle, floated in last-three-1682 (Witchplaque.JPG, PD-self Totnesmartin;
  it names Alice Molland d. 1685, whose hanging Wikipedia says is unrecorded); German engraving of Mora 1670 wide in
  mohra-1670 (Häxprocess_Mora_1670.jpg, PD-old-100); new section hopkins-book after lowes-90 with a pair: the Discovery
  of Witches 1647 frontispiece and title (PD) and the swimming-test woodcut from Summers's 1928 reprint, p. 48
  (DiscoveryOfWitches-p48.png, PD; original source not identified; card picture, chosen by the owner).
  Not used: Brandeston church (Geograph 1424549, CC BY-SA 2.0; Lowes's parish not verified here).
  tools/make_thumbs.py: figures may set data-thumb-y / data-thumb-x to move the card crop (documented in the skill).
- Gibbon page (had no pictures). Both notes now checked on Gibbon's own printings, with facsimiles: ch. XXVIII note 56 in
  vol. III, London 1781 (bim_eighteenth-century_the-history-of-the-decli_gibbon-edward_1781_7, p. 89 = n100; same wording
  as Gutenberg); the Aliturus note in a 1776 printing of vol. I (bim_..._gibbon-edward_1776, notes at end of volume,
  pp. lxxviii-lxxix = n687-688), where it is note [39] (Gutenberg: 40) and cites Josephus "c. 3." (Gutenberg: "c. 2").
  The p. lxxix strip has its contrast raised (show-through); the caption says so. Pictures: "The Luminous Historian",
  caricature of Gibbon, W. Holland 1788, attrib. Rev. James Douglas, BM 1868,0808.5781 (PD-scan; card picture);
  Theophilus on the Serapeum, Alexandrian World Chronicle, 5th c. (PD-Art; Gibbon's ch. XXVIII narrates the demolition,
  checked on the 1781 OCR); pair: Poppaea bust, Palazzo Massimo (GFDL, TcfkaPanairjdde) and theatre-masks mosaic,
  Capitoline MC0392 (PD-Art; photo Carole Raddato CC BY-SA 2.0).

## 2026-11-30 02:43–03:10 UTC (scheduled run)
Vol. I ch. III (lowest share) 109/184 → 118/184. 9 notes linked: n12, n30, n33, n35, n36, n101, n114, n131, n177.
- New source pages (read on page images, crops, translation drafts): mone-lateinische-hymnen (n30), king-psalter-of-the-blessed-virgin
  (n33), collin-de-plancy-dictionnaire-infernal (n177), strutt-sports-and-pastimes (n131), raxo-de-cometis (n114),
  fromondus-ant-aristarchus (n101, Lecky's edition and page), marangoni-sancta-sanctorum (n35, Lecky's edition and pages; n36).
  Extended: marangoni-cose-gentilesche, new section on ch. XIX, the genii (n12).
- Findings (lecky-and-his-sources unless noted):
  - Becket's hymn: in Mone the "per aurem concepisti" hymn (no. 460) has no Becket ascription; the ascription "composita a beato
    Thoma archiep. Cantuariensi" belongs to no. 465, a different hymn with the same first line.
  - Plancy puts hell in the sun on Swinden's authority and the sunspots on unnamed "some"; Lecky's "early theologians" is not there.
  - Strutt: the skill with the cock-stele is the child's in More's description of childhood; "accustomed to boast" is Lecky's.
  - Marangoni ch. XIX argues the reverse of Lecky's "coalesced with guardian angels": the Church took its angels "not from the
    genii of the Gentiles, but from the Holy Scriptures".
  - The 1616 decree: Lecky's "censuit dictos hic Copernicum" is Fromondus's "dictos Nic. Copernicum" (checked on Lecky's page;
    entered on as-printed.md, with a collation table on the source page).
  - Marangoni defends the Abgar letters: placed among the apocrypha by Gelasius but "not condemned as false".
- Curiosities: + "Propped up to be hit again" (Strutt), + "A comet in the seventh house" (Raxo).
- Dead end: Fromondus, Vesta (1634), n100: not on archive.org.
- Linkcheck: 0 broken links. Muse not used ($0).
- ALL: 614/850 linked; 160 unlinked notes cite a work.
- Questions for the owner: still open from the last run: should Lecky's apparent digit slips (Montalembert 124/184, Babbage
  132/123) also go on as-printed.md? This run put the misquotation "hic" for "Nic." there, on the view that a misread word in a
  quotation is a slip of the same kind.

## 2026-11-30 14:44–14:58 UTC (scheduled run; interrupted, no wrap-up; logged on 1 Dec)
The worker stopped at about 14:58 with the Berkeley work uncommitted; it was found intact and committed at the start of the
1 Dec 14:43 run. Vol. I ch. IV 28/45 → 33/45; vol. II ch. VI +1.
- Extended: wall-history-of-infant-baptism (vol. 1 p. 282, crying babies, n3; vol. 2 p. 205, "everlasting fire", n4),
  berkeley-querist (1750 ed., queries 161, 555-559, collated, vol2-ch6 n170).
- New: taylor-ductor-dubitantium (n36; OCR fix "Doctor" -> "Ductor" in the chapter, checked on Lecky's page),
  laplace-theorie-analytique-des-probabilites (n40), craig-theologiae-christianae-principia (n39).
- Findings: Wall warns that Augustine's "everlasting fire" for unbaptised infants occurs only in one sermon, perhaps spurious;
  Lecky drops the caveat (lecky-and-his-sources). Craig computed that Christ must return within 1454 years (curiosity).
  Lecky's Berkeley numbers fit the 1750 edition; he silently skips query 558. The Laplace scan is catalogued as the 1820
  edition but its signature reads "Œuvres de L. — VII".
- The 1 Dec 02:43 firing was not delivered to this session until 14:43 (no run then).

## 2026-12-01 14:43–15:08 UTC (scheduled run)
Vol. I ch. III 118/184 → 121/184; vol. II ch. VI 122/189 → 128/189.
- New: platina-lives-of-the-popes (n77), gataker-nature-and-use-of-lots (n108), bodin-six-livres-de-la-republique (vol2-ch6 n163;
  OCR fix "La Repulliqite" -> "*La République*", checked), bertrand-magnetisme-animal-en-france (n98), brady-historical-treatise-of-cities (n21), locke-considerations-lowering-of-interest (n58).
  Extended: matter-histoire-du-gnosticisme (tome I pp. 300-302, n26), bedarride-les-juifs-en-france (pp. 258-259, n82).
- Mistake and repair: I first wrote matter-histoire-du-gnosticisme.md as a new file, overwriting the existing tome III page
  (#pallor, #arras); linkcheck caught it and the page was restored from git and merged (commit after 20fa963). Lesson: always
  `ls content/ref | grep <author>` before creating a page; the source-log grep alone missed it.
- Findings (lecky-and-his-sources):
  - Platina describes the persecution of Pomponio's Academy (scholars accused of Platonism and of loving pagan antiquities),
    not of "the artists" as Lecky says.
  - Bodin raises the kind Spanish masters only as an objection ("On dira qu'en Espagne…") and dismisses it with a proverb.
  - Matter's hymns of Bardesanes are on pp. 300-302 in both editions, not Lecky's pp. 360-362.
  - Bédarride has no "medicine and money-lending" on pp. 258-259 (noted on the source page only).
- Curiosities: + Paracelsus's magnetic man (Bertrand).
- Not done: Sharon Turner vol. iv pp. 39-40 (vol2-ch6 n99): `duringmiddleages04turnuoft` (1853) has no text layer; the 1828-1839
  scans tried have no "Roger Bacon"; not resolved. Augustine Epist. 28 (vol1-ch4 n6): passage not identified.
- Linkcheck: 0 broken links. Muse not used ($0).
- ALL: 628/850 linked; 146 unlinked notes cite a work
- Questions for the owner: still open: should apparent digit slips (Montalembert 124/184, Babbage 132/123) and misread
  words in quotations ("hic" for "Nic.") go on as-printed.md, or only on "Lecky and his sources"?

- 1 Dec 2026: Claude API set-up for the owner's $100 of Console credits. Network secrets cannot be saved for Anthropic's own
  hosts, so the key goes in an environment variable the owner adds: LECKY_ANTHROPIC_KEY (not ANTHROPIC_API_KEY, which
  Claude Code would use for itself). New tools/claude_api.py (Opus 5.5, streaming, server-side fallbacks, page images,
  ledger notes/api-spend.tsv, $8/day cap); tested to the API with a dummy key (401 as expected); anthropic SDK added to
  requirements.txt. Not yet tested with the real key. First API jobs, in order: (1) whole-book hunts for unlinked
  footnotes whose book is online (coverage.py --todo minus DEAD ENDS); (2) proofread "from the OCR" transcriptions on
  source pages against their page images; (3) first-draft translations of untranslated passages.

## 2026-12-01 20:30–21:00 UTC (interactive; Claude API queue, job 1 started)
- Claude API tested with the real key: works (smoke test $0.0002). Ledger notes/api-spend.tsv now committed.
- Job 1, whole-book hunts, 4 calls, $5.05 in all (whole OCR texts cost more than expected: ~150k-580k input tokens each;
  Littré alone $2.33). Results in data/api-hunts.json; every quoted line confirmed by grep in the OCR, NOT yet on images.
  - vol1-ch3 n111 Littré: found, 1864 ed. `augustecomteetla00litt` pp. 81-82 (Saint-Simon on the vortices, Comte adopts it).
  - vol1-ch3 n47 Helvétius: found, `delesprit02helvuoft` Disc. III ch. XXV pp. 124-126 (Ikrimach and the houris).
  - vol1-ch1 n126 Casaubon 1670: best candidate pp. ~171-172 (deniers "generally observed to be Atheists").
  - vol1-ch3 n125 Locke: confirmed NOT in the Two Treatises beyond §141 (Jupiter and Saturn as founders); likely
    "Stronger than the source".
  - Not attempted: Webster 1677 (n128): no usable OCR on archive.org.
- Next: write source pages for the three finds (normal workflow, images first). Cost lesson for later hunts: grep first to
  pick the volume, and send only the relevant chapter or volume unless keywords fail.

## 2026-12-01 21:00–22:10 UTC (interactive; sorting pass, batches, work queue)
The owner lifted the $8/day cap (budget: the $100 of credits, spent efficiently) and approved this plan.
- New tools: tools/claude_batch.py (Message Batches, half price; tested), tools/build_hunts.py (narrowed hunts: best
  ~40k characters of a book per note, not the whole book), tools/link_queue.py (the queue). claude_api.py: no daily cap
  by default, new --max-tokens. Lesson: one high-effort call spent all 32k output tokens thinking and returned nothing
  ($0.90 lost); split inputs and use medium effort.
- Sorting pass over all 222 unlinked notes (the 146 Muse found plus 76 it had parsed as citing nothing): 45 cite no
  work; 177 cite works; 122 have every cited work on archive.org with a text layer, 21 some, 24 only dead ends,
  8 nothing found. Result: data/link-queue.json (143 notes "todo"). Books for the owner: notes/owner-pdf-list.md.
- Hunts round 1 (batch, 101 requests, $3.66): 33 found, 17 partial, 51 not found; 49 of the 50 anchor lines confirmed
  in the OCR. 47 notes are now "hunted" (ready to write up). Round 2 (44 requests, new search terms, ~$2.6) submitted
  as msgbatch_0145RRfC6vx4qPpSYv3JsKAp; collect it next run.
- Spend so far: $12.92 of $100.
- The scheduled task's prompt could not be changed from this session (only its own conversation may). The new prompt
  is in notes/worker-prompt.md for the owner to install.
- NEXT RUN (02:43): follow the steps in notes/worker-prompt.md rather than the stored prompt's step 2: collect and
  merge batches, then write up notes from `python3 tools/link_queue.py next 10`, reading every passage on the image.

## 2026-12-02 02:43–03:20 UTC (scheduled run; followed notes/worker-prompt.md)
- Collected API batch msgbatch_0145RRfC6vx4qPpSYv3JsKAp (hunts round 2, 44 results, $2.79) and merged it into the queue
  (`pip install -r requirements.txt` was needed first: the anthropic package was missing after the container restart).
- New source pages from the queue, every passage read on the page image: des-mousseaux-moeurs-et-pratiques-des-demons (vol1-ch1 n19),
  selden-table-talk (n110; + "Church of Rome", vol1-ch4 n41), wesley-journal (n136, collated), collection-rare-curious-tracts-witchcraft
  (n116), bacon-advancement-of-learning (n109), tertullian-de-corona (n24), maimbourg-histoire-des-iconoclastes (vol1-ch3 n40),
  augsburg-confession (vol1-ch4 n11), sewell-christian-politics (vol2-ch5 n130), thierry-histoire-du-tiers-etat (vol2-ch6 n22).
  Also, before reading the queue instructions: scaligerana (vol1-ch3 n153). 12 notes linked.
- Transcription fixes checked on Lecky's pages: vol2-ch6 n22 "JEtat" -> "*Tiers Etat*".
- Findings:
  - Bury St Edmunds 1664: the report names only "Dr. Brown of Norwich" (the editor identifies him as Sir Thomas Browne) and says he
    "was desired to give his Opinion"; no oath, though Lecky says he "swore" (lecky-and-his-sources).
  - Des Mousseaux's Poissy sentence is itself a quotation, from "Jacobi, p. 132".
  - Maimbourg explains Baronius's error: the words "le culte de leurs pouppées" were the Centuriators', copied in by an assistant (curiosity).
  - Scaligerana: the slow-fire passage sits beside Scaliger's remark that since Trent no one is burnt alive at Rome; this 1695
    edition prints "16 ans", Lecky "seize", so his edition may differ.
- Curiosities: + Selden's "Buz", + Baronius's assistant.
- Not done: vol2-ch5 n130 has a stray "1" after the quotation in our text (probably a footnote mark from the OCR); not checked
  on Lecky's page. vol2-ch6 n165 (three works) left in the queue.
- API: next round NOT submitted. `build_hunts.py --round 3` ran past my 600 s timeout and was killed with a partial jobs file
  (24 lines), so nothing was sent. Next run: run it in the background without a timeout before starting write-ups.
- API spend this run: $2.79 (collected batch); all time $15.71. Muse not used.
- Linkcheck: 0 broken links.
- ALL: 640/850 linked; 136 unlinked notes cite a work
- Queue: Counter({'todo': 94, 'skip': 71, 'hunted': 45, 'done': 12})
- Questions for the owner: (1) still open: should digit slips and misread words in Lecky's quotations go on as-printed.md?
  (2) notes/worker-prompt.md is not yet installed as the scheduled task's prompt; this run followed it because the last run-log
  entry said to.


## 2026-12-02 14:44–15:20 UTC (scheduled run)
- Submitted hunts round 3 at the start (msgbatch_017uwCq4bCybxnB6uXBaK24t, 36 requests; build_hunts run in the background) and
  collected it at the end ($1.48) and merged it into the queue. build_hunts reported "no text" for vol1-ch3#98 (Athanasius):
  the owner's Montfaucon upload has no OCR text layer.
- New source pages, every passage read on the page image: michelet-origines-du-droit-francais (vol2-ch6 n68), jewel-sermons
  (vol1-ch1 n103, collated), wood-athenae-oxonienses (#wagstaffe n129, #crosse n120), toland-life-of-harrington (vol2-ch5 n39),
  chalmers-discourses-modern-astronomy (vol1-ch3 n107), littre-auguste-comte (vol1-ch3 n111),
  maine-de-biran-rapports-du-physique-et-du-moral (vol1-ch3 n174), hitchcock-religion-of-geology (vol1-ch3 n175),
  smollett-humphry-clinker (#york, #durham; vol1-ch3 n83). 10 notes linked.
- Findings:
  - Wood on Wagstaffe: "continual bibbing of strong and high tasted liquors"; Lecky's "whisky-punch" is not in Wood (sources page).
  - Wood on Crosse: Lecky's "made Glanvil and his Society ridiculous" puts Glanvill's name where Wood has "him".
  - Maine de Biran says Stahl's "physiologie animale"; Lecky says "psychology" (sources page).
  - Smollett: the round-2 hunt claimed the cathedral passage was about Bath. The scan shows the letter opens at York and the
    passage follows within it, so Lecky is right; the hunt was wrong. Treat hunt "location" claims as leads only.
  - Toland: the Lady Claypole anecdote (Harrington's manuscript and her child as a hostage) went into curiosities;
    Hitchcock's "heaven in the sun" too.
- Not done: vol1-ch3 n83 also cites Hutcheson, *Inquiry concerning Beauty*, secs. vi–vii (Lecky writes "Hutchinson").
- API spend this run: $1.48 (batch round 3); all time $17.19. Muse not used.
- Linkcheck: 0 broken links.
- ALL: 650/850 linked; 127 unlinked notes cite a work
- Queue: Counter({'todo': 91, 'skip': 71, 'hunted': 38, 'done': 22})
- Next run: submit round 4 (`build_hunts.py` in the background, no timeout) before starting write-ups.
- Questions for the owner: (1) still open: should digit slips and misread words in Lecky's quotations go on as-printed.md?
  (2) notes/worker-prompt.md is still not installed as the scheduled task's prompt. (3) The Montfaucon Athanasius upload
  has no text layer, so it cannot be hunted automatically. Could you upload a copy with OCR, or say which volume and page to read?

## 2026-12-03 02:44–03:15 UTC (scheduled run)
- Montfaucon upload: its text layer DOES exist, but the files are named after the PDF (`TU_EN_HAGIOIS_..._djvu.txt`), so
  build_hunts reported "no text". Fixed: `tools/build_hunts.py` now falls back to the archive.org file list. The OCR spaces
  out every letter; search it by stripping spaces (scratchpad mont_leaf.py idea: hocr_searchtext + hocr_pageindex give leaf numbers).
- New source pages, every passage read on the page image:
  - cosmas-topographia-christiana (Montfaucon, Collectio nova II; vol1-ch3 n94, 95, 96, 97, 98). Lecky's pages 126, 129 match.
  - glanvill-vanity-of-dogmatizing (1661, ch. XI p. 95; vol1-ch1 n119).
  - ouin-lacroix-corporations-rouen (Rouen 1850, p. 76; vol2-ch6 n165), with new sections on legrand-daussy (tome III,
    pp. 127, 129: #liqueurs-chaudes) and macpherson (vol. ii p. 447: #coffee-1652) for the same note.
  - baxter-certainty-world-of-spirits (1691, pp. 126–127; vol1-ch1 n10, the Baxter half; Luther's Colloquia not done).
  - whewell-history-of-scientific-ideas (1858 vol. II p. 249; vol1-ch3 n119).
  - warburton-divine-legation (1765 vol. I p. 5; vol1-ch3 n140, Warburton only; Whately not done).
  - sabatier-legislation-femmes-publiques (1828, pp. 17–18; vol1-ch3 n71).
  - sale-koran-preliminary-discourse (1838, p. 29; vol1-ch3 n47; Helvétius not done).
  - bouterwek-spanish-literature (1823 vol. I pp. 128–129; vol2-ch6 n127).
  13 notes linked.
- OCR fix checked on Lecky's page: vol2-ch6 n165 "Privee des Franqais" -> "Privée des Français".
- Findings:
  - Lecky's "mistranslated in the Septuagint" (Cosmas) comes from Montfaucon's preface p. v, which says the Isaiah and Job
    verses are from the LXX and the Hebrew differs. Montfaucon also argues the Holy Spirit kept quiet about the Antipodes so as
    not to distract readers (curiosity).
  - The Montfaucon tome II copy is dated MDCCVII (1707) on the Athanasius title; Lecky says 1706.
  - Cosmas note 98: Lecky prints "id nos quod fatemur gnari, scilicet ... credendum" for Montfaucon's "id nos quoque fatemur,
    gnari scilicet ... credendum esse" (checked on Lecky's page; collation table on the source page).
  - "Pierre Lacroix" (vol2-ch6 n165) is Charles Ouin-Lacroix, a Rouen guild history; Lecky's "first coffee-house at Marseilles
    in 1664" is from him, not from d'Aussy (who has Marseilles merchants bringing coffee home in 1644). Sources-page entry added.
  - The round-3 hunt for Glanvill picked the wrong chapter (XV); Lecky's text says the chapter is on the imagination = ch. XI.
- Not finished: vol1-ch1 n164 (Grotius to Cordesius on Bodin, in Epistolae 1687 `bub_gb_7cDeih1PbMkC`, OCR line ~22290; the
  OCR is very poor and leaves n139-n140 are pp. 124-125 of the 1634 letters, not this one; find the letter's leaf by its date).
- API: round 4 (msgbatch_01Qx77NsCKei33aQ3rUBA39b, 33 requests) submitted and collected this run, $1.43; all time $18.62.
  Muse not used.
- Linkcheck: 0 broken links.
- ALL: 663/850 linked; 117 unlinked notes cite a work
- Queue: Counter({'todo': 83, 'skip': 70, 'done': 35, 'hunted': 34})
- Questions for the owner: (1) still open: should digit slips and misread words in Lecky's quotations go on as-printed.md
  (e.g. Cosmas "quod" for "quoque")? (2) notes/worker-prompt.md is still not installed as the scheduled task's prompt.
  (The Montfaucon question from the last run is answered: the upload works.)

## 2026-12-03 14:27–14:55 UTC (scheduled run, fired early by the owner)
- Started hunts round 5 in the background at the start; submitted (msgbatch_01KkLJiLMA7LRLQkpQ9KDFFk, 34 requests),
  collected ($1.39) and merged within the run.
- Worked vol. II ch. VI (lowest linked share). New source pages, every passage read on the page image:
  - wade-middle-and-working-classes (1833 pp. 15–16; n87).
  - jacob-recueil-de-farces (1859 pp. 211, 215–216; n126). Curiosity: beggars cured by St Martin against their will.
  - colomb-de-batines-bibliografia-rappresentazioni (1852 p. 13; n122, the Bibliografia; Roscoe not done).
  - chevalier-probable-fall-in-the-value-of-gold (Cobden's preface p. vii; n156).
  - perin-richesse-societes-chretiennes (1861 preface p. vii; n186).
  - anderson-origin-of-commerce (1764 vol. I pp. 117, 144, 179, 193, 304; n50, n84, n86, n91). Lecky's pages match.
  - janet-materialisme-contemporain (1864 pp. 18–19; n189).
  - leroy-etudes-sur-les-mysteres (1837 pp. 5–6; n116, Leroy only).
  11 notes linked.
- Transcription fixes checked on Lecky's pages: n126 "La Moralite de VAveugle" -> "*La Moralité de l'Aveugle et du Boiteux*";
  n122 "SecoliXV." -> "Secoli XV."; n156 final comma -> full stop (the note really ends "is the principal."); n116 accents
  restored ("*Piété du Moyen Age*", "*Études sur les Mystères*").
- As printed: "Chevallier" for Chevalier (n156) added to as-printed.md (Spellings) with the line image. "Le Materialisme
  Contemporaine" (n189) is also as printed; not added to as-printed.md.
- Findings (sources page entries added):
  - Bruges 1301 (n86): Anderson's queen is "out of all Patience", not in tears, and says "above 600 more Queens in this City";
    Lecky's quotation is his own paraphrase.
  - "Eight laws against French fashions" (n84): Anderson p. 193 has eight sumptuary laws of 1363 against luxury by rank
    (food, cloth prices); the French fashions are on p. 179 (1348). Lecky has merged two pages.
  - Leroy "p. 41" (n116): in the 1837 edition the Hroswitha passage is on pp. 4–6; p. 41 is about the Puy of Valenciennes.
- Not finished:
  - vol1-ch3 n81 (bells invented by Paulinus of Nola): in the 1764 Anderson the passage is in VOL. I (djvu line 7179,
    "Pancirollus says, that about the Year 400, Bells were invented by Paulinus"), not vol. ii p. 36 as Lecky says; the
    scan has two runs of page numbers (leaf 96 = p. 36 of a later run, A.D. 808), image not located.
  - vol2-ch6 n84's Scottish part ("Ibid. vol. iii. pp. 280-281") and its text ("should i be abuilzied", "See, too, p. 179,
    More than a century") look garbled by OCR; not checked on Lecky's page.
- API this run: $1.39 (batch round 5) plus round 4 collected last run; all time $20.01. Muse not used.
- Linkcheck: 0 broken links.
- ALL: 674/850 linked; 108 unlinked notes cite a work
- Queue: Counter({'todo': 80, 'skip': 70, 'done': 46, 'hunted': 26})
- Questions for the owner: (1) still open: should slips inside Lecky's quotations go on as-printed.md? (2) worker-prompt.md
  still not installed. (3) This run was fired early at your request; the regular 14:43 run (Dublin) may follow straight after.

## 2026-12-03 14:52–15:15 UTC (scheduled 14:43 run, started right after the early run)
- Hunts round 6: built in the background, submitted (msgbatch_01J3AbH5B9LaXaSHpi5iHxwM, 31 requests), collected ($1.26), merged.
- New source pages, every passage read on the page image:
  - milton-comus (1645 Poems, last page of the mask; vol2-ch5 n122). Lecky "Mortals! who would follow me", Milton "that".
  - jerome-vita-hilarionis (Migne PL 23 col. 37, § 20, the chariot race at Gaza; vol1-ch1 n30).
  - renan-cantique-des-cantiques (1860 pp. 146–147, Niebuhr's remark via Bunsen; vol2-ch4 n67, our identification).
  - scaligerana: new section #hotomanni from the Cologne 1667 edition, p. 115 (vol2-ch5 n108).
  - de-maistre-du-pape (p. 304: Malthus and clerical celibacy; vol2-ch6 n89).
  - domat-loix-civiles (1777 p. 80; vol2-ch6 n36).
  - stafford-compendious-examination (Pamphleteer vol. 5, 1815, p. 247; vol2-ch6 n157). The hunt named the speaker as the
    Merchant; it is the Capper.
  - parnell-penal-laws (p. 450; vol2-ch4 n2, a general reference).
  8 notes linked.
- OCR fix checked on Lecky's page: vol2-ch6 n157 "W. S.1" -> "W. S.’".
- Findings: Renan's Niebuhr anecdote is almost certainly Lecky's source (same note mentions Renan); De Maistre credits papal
  celibacy, not monasteries, where Lecky's text credits monasteries.
- API this run: $1.26; all time $21.26. Muse not used.
- Linkcheck: 0 broken links.
- ALL: 682/850 linked; 100 unlinked notes cite a work
- Queue: Counter({'todo': 80, 'skip': 70, 'done': 54, 'hunted': 18})
- Questions for the owner: (1) still open: slips inside Lecky's quotations on as-printed.md? (2) worker-prompt.md not installed.

## 2026-12-04 02:43–03:05 UTC (scheduled run)
- API: NOT submitted. `build_hunts.py --round 7` produced 31 jobs for exactly the same 31 notes as round 6, 20 of them with
  identical prompts. The tool keeps re-choosing notes whose earlier hunts came back "no"/"partial"; re-sending would waste
  money. Question for the owner below. No API spend this run; all time $21.26. Muse not used.
- New source pages / sections, every passage read on the page image:
  - sabatier-legislation-femmes-publiques #avignon (pp. 103, 105–106: the 1347 statute, the Jew of Carpentras 1408; vol2-ch6 n67).
  - rio-de-lart-chretien #praxitele (1874 tome I, Introd. p. 20; vol1-ch3 n74, Rio only; O. Müller not done: the 1841 Paris
    translation `bub_gb_Q_94EKHinrIC` has the passage at p. 161, not Lecky's 156–157).
  - saintes-histoire-du-rationalisme (1841 p. 436 note: "la religion prussienne"; vol1-ch3 n86). Curiosity added.
  - schmidt-mysticisme-allemand (1847 pp. 4–5; vol1-ch3 n171). "Dianant" is Lecky's spelling (checked).
  - ennemoser-history-of-magic (Howitt 1854 vol. II p. 150; vol1-ch1 n61).
  - malebranche-recherche-de-la-verite (1688 tome I pp. 284–285; vol1-ch1 n96). Curiosity added.
  - ammianus-marcellinus-roman-history (Yonge 1862 p. 520, XXIX.2.25–28; vol1-ch1 n34). Sources entry: the executions are
    Festus's (proconsul of Asia), and the youth had "a pain in the stomach", not diarrhoea.
  7 notes linked.
- OCR fixes checked on Lecky's pages: vol2-ch6 n67 "(Euvres" -> "*Œuvres de St. Foix*", "Legislation" -> "Législation".
- Looked at, not linked (routes for next time):
  - vol1-ch3 n125 Locke: Two Treatises (1821 `twotreatisesofg00lockuoft`) has only First Treatise § 141 (nations deriving
    their origin from "Jupiter and Saturn"); no Euhemerist passage found. Maybe another work of Locke.
  - vol1-ch3 n184 Romilly: Memoirs 1840 vols 1–3 (`memoirsoflifeofs0[1-3]romi`) grep found no statistics page.
  - vol1-ch3 n128 Saintes on Lessing (pp. 97–103 OCR): no "clear statement" of the kind Lecky describes.
  - vol1-ch3 n29 Matter: 1843 tome I (`histoirecritique01matt`) does not fit Lecky's pp. 88–98; try the 1828 ed.
    (`histoirecritiqu09mattgoog`, `bub_gb_8BtAAAAAYAAJ`).
  - vol1-ch3 n19 Raoul-Rochette, Discours sur les types: not on archive.org under his name. Dead end.
  - vol1-ch1 n97 Voltaire: the quoted sentence is not in art. "Superstition" of the 1822 ed. (`dictionnairephil08volt`).
- Linkcheck: 0 broken links.
- ALL: 689/850 linked; 93 unlinked notes cite a work
- Queue: Counter({'todo': 76, 'skip': 70, 'done': 61, 'hunted': 15})
- Questions for the owner: (1) build_hunts re-picks the same unfound notes each round: should hunts stop for notes already
  hunted twice, or should I change the tool to skip them? (2) still open: slips inside Lecky's quotations on as-printed.md?
  (3) worker-prompt.md not installed.

## 2026-12-04 (owner session, not a scheduled run)
- Owner decisions: (1) hunts stop after two empty tries: tools/build_hunts.py now skips any work whose last two hunts found
  nothing and prints it as "exhausted" (`--force`/`--ids` override). A dry run of round 7 now writes 0 jobs: every unlinked
  note with an online scan is either exhausted (28 works, listed in notes/owner-pdf-list.md) or has no usable text (37).
  The API hunt pipeline has run dry; runs now work from `coverage.py --todo` by hand. (2) Slips inside Lecky's quotations and
  figures go on as-printed.md: new section "Inside his quotations and figures" (Cosmas, Smollett, Milton, Montalembert,
  Babbage, Fromondus). (3) notes/worker-prompt.md (revised for 1 and 2) is now INSTALLED as the scheduled task's prompt.

## 2026-12-04 14:43–15:01 UTC (scheduled run)
- No batches to collect; no owner uploads. Queue `next` empty of usable items (pipeline dry), so worked from `coverage.py --todo`.
- Pages added or extended:
  - chillingworth-religion-of-protestants #unbaptised-infants (1742 Works pp. 369–370; vol1-ch4 n18). Lecky condenses
    Chillingworth's wording.
  - edwards-original-sin (1758 text in `greatchristiando00edwa` p. 136; n14).
  - lavigerie-ecole-chretienne-dedesse (`essaihistoriques00laviuoft` pp. 101–102; n24).
  - biographie-universelle #fulgence (vol. XVI p. 162), #pomponace (vol. XXXV pp. 318–319), #glanvill (vol. XVII p. 490):
    notes n7, n15 and vol1-ch1 n117. Findings: Fulgentius born 463 (others 467; sources entry added); Pomponatius's death
    date differs between sources (1524/1526); Lecky's Glanvill quotation is his rendering of the French article.
  6 notes linked.
- Looked at, not linked:
  - vol1-ch4 n5, n6 Jerome: numbering of the cited letters uncertain; left.
  - vol2-ch5 n21 Berkeley Querist "No. 291, 1735": in the 1735 Part I scan (`bim_eighteenth-century_the-querist-containing-_berkeley-george_1735`)
    query 291 is about "Popish Recusants"; the college queries (186–191) do not contain the proposal to admit Catholics without
    chapel or divinity lectures, nor the Paris Jesuits. Probably in Part II/III (1736–37) or the 1750 renumbered edition. Route:
    find a 1750/1752 Querist scan.
- API spend this run: $0 (build_hunts writes 0 jobs; 28 works exhausted, listed in owner-pdf-list).
- Linkcheck: 0 broken links.
- ALL: 695/850 linked; 87 unlinked notes cite a work
- Queue: Counter({'todo': 74, 'skip': 67, 'done': 66, 'hunted': 15})
- Questions for the owner: none new. Note: the API hunt pipeline is dry; each run now links ~5–7 notes by hand.

## 2026-12-05 02:43–03:00 UTC (scheduled run)
- No batches to collect; no new owner uploads. Worked the `link_queue.py next` list (old partial hunts), reading every passage on the image.
- Pages added or extended (5 notes linked):
  - grotius-epistolae (new; 1687 `bub_gb_7cDeih1PbMkC` p. 129, letter 353 to Jean Cordes, 19 Sept 1634) and
    hallam-literature-and-constitutional-history #bodin-old-testament (1847 vol. II p. 52 note): vol1-ch1 n164. Grotius blames
    Bodin's friendships with learned Jews, not the Old Testament; the Old Testament point is Hallam's.
  - webster-displaying-supposed-witchcraft (new; 1677 McGill scan, pp. 127, 154, 171): vol1-ch1 n128. Lecky right on Pharaoh's
    magicians ("Juglers") and Endor ("a confederate knave"); "seven vices" is his gloss on "many devilish sinful courses", which
    Webster quotes from Beza and Ady. Poisoner and lunatics passages not read. Curiosity added (rod-into-serpent trick).
  - chartario-praxis-interrogandorum-reorum (new; 1618 p. 201, lib. IV c. I nn. 42–43, Lecky's edition): vol2-ch6 n35.
    OCR fix in the note "Serum" -> "Rerum" (checked on Lecky's page); Lecky's "Interrogandarum Rerum" for "interrogandorum
    reorum" added to as-printed.md (Others left as printed).
  - colomb-de-batines-bibliografia-rappresentazioni #contrasti (pp. 78–80): vol2-ch6 n124. OCR fix in the note ("< contrast!
    'in Italian, or' debats '" -> "‘contrasti’ in Italian, or ‘débats’ in French", checked on Lecky's page). Sources entry
    (Stronger than the source): De Batines says only "a similar piece in French", not "translated"; no French life/death piece.
  - whately-bacons-essays-annotations (new; 1857 p. 490, "Of Praise"; page_numbers.json 3 leaves off): vol1-ch3 n130. Partial
    fit, labelled our identification: Whately ranks the virtues but does not tie the highest to civilisation.
- Not done from the ready list: vol1-ch4 n5 (Jerome; hunt hit is lib. III, not Lecky's lib. ii ep. 18), vol2-ch5 n21 (Synge
  hit does not contain Berkeley's proposal), vol1-ch3 n128 (Saintes, rejected earlier).
- API spend this run: $0. build_hunts round 8 wrote 0 jobs (every online work exhausted or without text); nothing submitted. All-time API spend $21.26.
- Linkcheck: 0 broken links.
- ALL: 700/850 linked; 84 unlinked notes cite a work
- Queue: Counter({'todo': 74, 'done': 71, 'skip': 67, 'hunted': 10})
- Questions for the owner: none.

## 2026-12-05 14:43–14:56 UTC (scheduled run)
- No batches to collect; no new owner uploads. Worked the `link_queue.py next` list, reading every passage on the image.
- Pages added (3 notes linked):
  - carpenter-principles-of-human-physiology (London: Churchill 1853, `b24756994`, p. 808 = n843; Lecky's edition, his
    p. 808 matches): vol2-ch4 n100 (both Carpenter citations). Philadelphia 1853 has it at p. 782, London 1855 at p. 558 (OCR)
    with the languages changed to "Latin, Greek, and Hebrew, chiefly of the Rabbinical dialect"; 1864 p. 808 is embryology.
    Curiosity added. Hamilton, Laycock, Morell, Maury, Tissot, Saisset in the same note not covered.
  - pitra-spicilegium-solesmense-melito-clavis (tome II 1852, Prolegomena p. I = n16): vol1-ch3 n88 (the Clavis). Pitra calls it
    "the work of many centuries … under the name of one man"; Melito "apostolici viri" (perhaps the source of Lecky's early date,
    labelled our guess). The catalogue chapters (De avibus etc., OCR lines 71178ff.) not read. Beausobre and Barbeyrac not covered.
  - vitruvius-de-architectura (Teubner 1867, VII.5.3–4, pp. 172–173 = n190–n191): vol1-ch3 n73. Sources entry: Vitruvius
    blames "new fashions", says nothing of Indian dresses or a Greek model.
- Not done: vol2-ch4 n19 Libanius. The hunt's anchor (Foerster vol. II, Or. XIII §11, p. 67 = n77) was checked on the image and
  is wrong: §§11–13 have no sentence about a law forbidding converse with the gods on pain of death. Lecky's Latin is from the
  Morel edition of 1627 (vol. ii p. 11), not on archive.org; candidate for the owner's list. vol2-ch6 n55 (hunt hit is Pichler's
  Decisiones, not the Jus canonicum) and vol1-ch3 n134 (Lanzi, no match) left.
- Mistake fixed in-run: the Pitra page's YAML heading had an unquoted colon; one commit (b49730d) was pushed with the build failing
  for that page only; fixed in the next commit.
- API spend this run: $0. build_hunts not re-run: no new scans or hunts since round 8 (this morning) wrote 0 jobs.
- Linkcheck: 0 broken links.
- ALL: 703/850 linked; 82 unlinked notes cite a work
- Queue: Counter({'done': 74, 'todo': 74, 'skip': 67, 'hunted': 7})
- Questions for the owner: none.

## 2026-12-06 02:43–02:55 UTC (scheduled run)
- No batches; no owner uploads. The `link_queue.py next` list holds only items already rejected (Jerome, Berkeley/Synge,
  Saintes, Calvin, Lanzi, Libanius, Pichler), so worked from `coverage.py --todo`.
- Pages added or extended (3 notes linked):
  - taylor-liberty-of-prophesying #novatians (first edition 1647, `bub_gb_JcPqGLnoAyMC`, Epistle Dedicatory p. 25 = n28; the 1836
    printing lacks the Epistle): vol2-ch4 n25. Taylor's own claim ("till the time of Iustinian the Emperour, A.D. 525"); in the
    same sentence he dates a first persecution at Rome to Innocent I.
  - cudworth-true-intellectual-system #hobbes-ghosts (London: Tegg 1845, vol. I p. 116 = n169): vol1-ch1 n114. Lecky's Cudworth
    edition identified: 1845 three-volume edition with Mosheim's notes (vol. II p. 650 = the "hankering" passage, OCR). The page
    gives the atheist's case; Hobbes is named only in the editor's note.
  - muller-manuel-darcheologie (Nicard's French tr., Roret 1841, `bub_gb_Q_94EKHinrIC`, vol. I § 183, pp. 251–252 = n276–n277):
    vol2-ch5 n1. Close to Lecky; Müller says "political ambition".
- API spend: $0 (no new scans or hunts; build_hunts last wrote 0 jobs).
- Linkcheck: 0 broken links.
- ALL: 706/850 linked; 79 unlinked notes cite a work
- Queue: Counter({'done': 77, 'todo': 71, 'skip': 67, 'hunted': 7})
- Questions for the owner: none.

## 2026-12-06 14:43–14:52 UTC (scheduled run)
- No batches; no owner uploads; ready list holds only rejected items. Worked from `coverage.py --todo`.
- Page added (1 note linked):
  - grote-history-of-greece (London: Murray 1846, vol. II `grotegreece02`, ch. XX p. 123 = n144; Lecky's edition, page matches):
    vol2-ch6 n12. Grote says "the law of Athens", contrasting historical Athens with the Iliad's orphan; Lecky widens it to Greek
    legislation and sets it against Rome.
- Looked at, not linked (routes for next time):
  - vol2-ch6 n99 Sharon Turner vol. iv pp. 39–40 (Moorish learning, Roger Bacon): not in Middle Ages vol. IV 3rd ed. 1830
    (`TurnerSTheHistoryOfEnglandDuringTheMiddleAgesVolIV3rdEd1830`, pp. 39–40 = Henry VII) nor in the 1839 12-vol. set vol. IV
    (`historyofengland04turnuoft`, Spanish Moors at pp. 53–60). Try the 1814–23 first edition (quarto) or 1825 2nd ed. vol. IV.
  - vol2-ch6 n108 Neander vol. ii p. 370 (actors): Bohn/Clark vols give stage players at vol. i p. 368 (Cyprian; index of
    `a597562202neanuoft`); Boston vol. 2 p. 370 is the Arian controversy. Lecky's edition not identified.
  - vol2-ch6 n102 Murphy, Life of Garrick (Burke on Garrick's acting): "Burke" occurs in none of four 1801 scans
    (`lifedavidgarric00/01/02murpgoog`, `lifeofdavidgarri024505mbp`); OCR is poor, so not conclusive.
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 707/850 linked; 78 unlinked notes cite a work
- Queue: Counter({'done': 78, 'todo': 70, 'skip': 67, 'hunted': 7})
- Questions for the owner: none.

## 2026-12-07 02:43–02:50 UTC (scheduled run)
- No batches; no owner uploads; ready list holds only rejected items. Worked from `coverage.py --todo`.
- Section added (1 note linked):
  - wier-de-praestigiis-daemonum #pseudomonarchia (Basel 1583, Cornell scan
    `per_witchcraft-in-europe-and-america_wier-johann_1583_1066`, cols. 913–914 = n464, 931–932 = n473): vol1-ch1 n85.
    Finding (sources entry, "Dates, figures and names"): no total of 7,405,926 devils is printed in this edition; the list ends
    "Legio 6666". Scot 1665 (OCR) likewise leaves the counting to the reader. Number of spirits (Lecky: 72) not counted.
- Skipped as known dead ends: Hotman Franco-Gallia (n109), Jurieu (vol2-ch4 n62–63).
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 708/850 linked; 77 unlinked notes cite a work
- Queue: Counter({'done': 79, 'todo': 69, 'skip': 67, 'hunted': 7})
- Questions for the owner: none.

## 2026-12-07 14:43–14:50 UTC (scheduled run)
- No batches; no owner uploads; ready list holds only rejected items. Worked from `coverage.py --todo`.
- Pages added or extended (2 notes linked):
  - casaubon-of-credulity-and-incredulity (new; London: Garthwait 1668, `ofcredulityincre00casa`, p. 29 = n48): vol1-ch1 n126.
    "They that do not believe Witches … seldom believe that there be Devils, or Spirits"; "more charity" than to call them
    atheists: fits Lecky's "more moderate language". Lecky's "Dean of Canterbury" not checked.
  - scot-discovery-of-witchcraft #juggling (1665, Book XIII ch. XXII, p. 181 = n202): vol1-ch1 n142 ("passim"; example chosen).
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 710/850 linked; 75 unlinked notes cite a work
- Queue: Counter({'done': 81, 'todo': 67, 'skip': 67, 'hunted': 7})
- Questions for the owner: none.

## 2026-12-08 02:43 UTC (scheduled run): NOT RUN
- The trigger fired and was delivered, but the session ended without doing the run (no work, no commits). Noted at the 14:43 run.

## 2026-12-08 14:43–14:50 UTC (scheduled run)
- No batches; no owner uploads; ready list holds only rejected items. Worked from `coverage.py --todo`.
- Links and sections (4 notes linked):
  - vol1-ch1 n77 linked to the existing Malleus section #femina-65 (Pars I q. 6, "Cur foeminae superstitiosae").
  - jerome-vita-pauli #centaur-faun (Migne PL 23 cols. 22–23 = n12–n13): vol1-ch1 n75. Sources entry: Jerome doubts only the
    centaur (devil or desert beast); the faun calls itself "mortal" and asks Antony's prayers.
  - spina-quaestio-de-strigibus #clement-188 (Lyon 1620 vol. II pt 1, end of cap. XI, p. 188 = n167): vol1-ch1 n72 and n73.
    Spina: an angel stood in for Clement at Rome while he was carried bodily to Pisa (Lecky: "His body, or an angel").
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 714/850 linked; 71 unlinked notes cite a work
- Queue: Counter({'done': 85, 'skip': 67, 'todo': 63, 'hunted': 7})
- Questions for the owner: none.

## 2026-12-09 02:43–02:50 UTC (scheduled run)
- No batches; no owner uploads. Matched unlinked notes against existing source pages (cheap links), then one new section.
- Links to existing pages (4 notes; 5 linked in all this run): vol1-ch1 n18 (Augustine De civ. Dei XV.23 #incubi-467), vol2-ch5 n22 (Lecky's own
  Leaders of Public Opinion), vol2-ch6 n118 (Jubinal, Jacob, Leroy; work-level), vol2-ch6 n138 (Bouterwek; work-level).
- Section added: de-maistre-soirees-de-saint-petersbourg #physique-318 (1831 tome I p. 318 = n343): vol1-ch3 n110.
  OCR fix in the note: "quelle" -> "quel" (Lecky prints "je ne sais quel légère idée", checked with lecky_line.py);
  as-printed entry (Lecky also omits "y" before "attachaient"). Correction: the scan lessoiresdesa01mais is tome I, not
  "vol. 2" as the page said.
- Not linked: vol2-ch5 n136 "Thiers" is the historian (Revolution), not the Traité des superstitions; vol2-ch6 n76 Paramo
  (Jewish miracles) not covered by the existing Paramo page; vol1-ch3 n162 Laing is his book on Sweden, not the Notes of a
  Traveller page.
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 719/850 linked; 66 unlinked notes cite a work
- Queue: Counter({'done': 90, 'skip': 67, 'todo': 58, 'hunted': 7})
- Questions for the owner: none.

## 2026-12-09 14:43–14:48 UTC (scheduled run)
- No batches; no owner uploads.
- Page added (1 note linked): laing-tour-in-sweden (London: Longman 1839, `tourinswedenin1800lainuoft`, pp. 324–325 =
  n339–n340; p. 323 from the OCR): vol1-ch3 n162. Laing's "atonement … for the moral guilt" principle; 14 condemned to death
  or chains for life for "contempt of God" and 242 to chains for "mockery of the public service of God", 1830–36. Curiosity added.
- Left for later: vol2-ch6 n88 (Malthus and Senior, whole works, no passage named).
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 720/850 linked; 65 unlinked notes cite a work
- Queue: Counter({'done': 91, 'skip': 67, 'todo': 57, 'hunted': 7})
- Questions for the owner: none.

## 2026-12-10 02:43–02:48 UTC (scheduled run)
- No batches; no owner uploads.
- Page added (1 note linked): gregory-nazianzen-invectives-against-julian (King's English tr., Bell 1888,
  `julianemperor00king`, First Invective §§ 53–54, pp. 30–31 = n49–n50; not Lecky's edition; Greek not read): vol1-ch1 n31.
  Gregory himself is "wavering in my judgment" about the story; the cross is "enclosed within a garland" (Lecky: "surmounted
  by a crown"), which Julian's adviser read as the Christians "hemmed in". Lecky's "3rd Oration" numbering not verified.
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 721/850 linked; 64 unlinked notes cite a work
- Queue: Counter({'done': 92, 'skip': 67, 'todo': 56, 'hunted': 7})
- Questions for the owner: none.

## 2026-12-10 14:43–14:48 UTC (scheduled run)
- No batches; no owner uploads.
- Page added (2 notes linked): libanius-pro-templis (Lardner's English translation, appendix to "Arguments of Celsus, Porphyry
  and the Emperor Julian against the Christians", 1830, `argumentscelsus00libagoog`, pp. 75, 77–78 = n91, n93–n94; Greek not
  read): vol2-ch4 n24 and the Pro Templis half of n19. Lardner: Constantine "made no alteration in the legal worship"; "the
  temples are the soul of the country". Lecky's "very eye of nature … poetry of life" is his own colouring (on these pages).
  n19's other half (De vita sua, Morel 1627 vol. ii p. 11) remains unverified and on the owner's list.
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 723/850 linked; 62 unlinked notes cite a work
- Queue: Counter({'done': 94, 'skip': 67, 'todo': 55, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-11 02:43–02:49 UTC (scheduled run)
- No batches; no owner uploads.
- Page added (1 note linked): julian-edict-on-teachers (English, "An Edict, forbidding the Christians to teach the literature of
  the Heathens", in `argumentscelsus00libagoog` 1830, pp. 68–69 = n86–n87; pp. 70–71 missing from the scan): vol2-ch5 n16.
  Supports Lecky (teaching forbidden, on the ground that teachers must not "despise the gods whom they honoured"); the
  translation gives no addressee, so Lecky's "Epistle to Jamblichus" is unconfirmed.
- Correction: libanius-pro-templis now names Theodosius as the emperor addressed, from the translator's headnote (p. 72, read on
  the image).
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 724/850 linked; 61 unlinked notes cite a work
- Queue: Counter({'done': 95, 'skip': 67, 'todo': 54, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-11 14:43–14:48 UTC (scheduled run)
- No batches; no owner uploads.
- Gap filled on an existing page (no new notes linked): julian-edict-on-teachers #schools, pp. 70–71 read from a second scan of
  the 1830 book (`bub_gb_3IAEAAAAQAAJ`, n89–n90). The edict ends "let no youths be prevented from resorting to whatever schools
  they please … it is requisite to instruct, and not to punish the ignorant": this confirms Lecky's claim that Julian barred
  Christian teaching, not study.
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 724/850 linked; 61 unlinked notes cite a work
- Queue: Counter({'done': 95, 'skip': 67, 'todo': 54, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-12 02:43–02:47 UTC (scheduled run)
- No batches; no owner uploads.
- Page added (1 note linked): malthus-essay-on-population (6th ed., Murray 1826, vol. II `essayonprinciple02malt`, bk III ch. VI,
  pp. 81–82 = n88–n89; page_numbers.json is 13 off): vol2-ch6 n88 ("the great work of Malthus"; passage our choice). Senior and
  Filangieri in the same note not covered.
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 725/850 linked; 60 unlinked notes cite a work
- Queue: Counter({'done': 96, 'skip': 67, 'todo': 53, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-12 14:43–14:49 UTC (scheduled run)
- No batches; no owner uploads.
- Page added (1 note linked): chevalier-cours-economie-politique-monnaie (La Monnaie, Meline 1850, `bub_gb_31aJgT4CDn8C`,
  sec. V ch. I = n156): vol2-ch6 n24. Lecky's note closely paraphrases Chevalier's "deux mesures différentes" (supply and demand vs
  Ricardo's cost of production). OCR fix in the note: "Che\-allier" -> "Chevallier, *Econ. Polit.*" (checked with lecky_line.py).
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 726/850 linked; 59 unlinked notes cite a work
- Queue: Counter({'done': 97, 'skip': 67, 'todo': 52, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-13 02:43–02:51 UTC (scheduled run)
- No batches; no owner uploads.
- Sections added (2 notes linked):
  - anderson-origin-of-commerce #bells (1764 vol. I p. 17 = n76): vol1-ch3 n81 (bells invented by Paulinus of Nola, after
    Pancirollus). Lecky's "vol. ii. p. 36" does not fit the 1764 edition; passage our identification.
  - eymericus-directorium-inquisitorum #lateran-60 (Rome 1578, `bub_gb_flCg6iBRV6EC`, p. 60 = n90; Lecky's edition, page
    matches): vol2-ch4 n36. Eymericus gives it as Innocent III "in concilio generali" (a council canon), Lecky "the bull".
    OCR fixes in the note: "Hist, de VEglise … torn." -> "Hist. de l'Eglise … tom.", "Romas" -> "Romæ" (checked).
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 728/850 linked; 57 unlinked notes cite a work
- Queue: Counter({'done': 99, 'skip': 67, 'todo': 50, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-13 14:43–14:50 UTC (scheduled run)
- No batches; no owner uploads.
- vol2-ch6 n121 linked, both halves:
  - malone-historical-account-english-stage #feast-of-fools (1800, p. 9 = n14; Lecky's page): Feasts of Fools and of the Ass
    "instituted, although perhaps under other names, in the Greek Church, about the year 990" (inside a quotation).
  - monteil-histoire-des-francais (new; Paris: Lecou 1853, tome III, p. 342 = n353; Lecky's edition; page_numbers.json wrong):
    the Mère Sotte in the king's comic war with the pope "au commencement de ce siècle", in the XVIe-siècle section.
    FINDING (sources entry, "Dates, figures and names"): Lecky says "beginning of the tenth century" (checked on his page);
    Monteil means the sixteenth.
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 729/850 linked; 56 unlinked notes cite a work
- Queue: Counter({'done': 100, 'skip': 67, 'todo': 49, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-14 02:43–02:50 UTC (scheduled run)
- No batches; no owner uploads.
- Page added (completes an already-linked note): rohrbacher-histoire-eglise-catholique (Paris: Gaume 1850, tome XVII,
  `histoireunivers17rohr`, p. 220 = n229; Lecky's edition): vol2-ch4 n36, Council of Avignon 1209. Rohrbacher is quoting the
  Protestant Hurter approvingly to show Innocent III used force only after gentleness failed.
- Dead end: vol1-ch3 n29 Matter. 1828 tome I (`histoirecritiqu05mattgoog`) pp. 88–98 = Persian/Chaldean influence on Judaism,
  nothing on Isis or the Virgin; 1843 ed. also checked earlier. Lecky's passage not found; marking dead end.
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 729/850 linked; 56 unlinked notes cite a work
- Queue: Counter({'done': 100, 'skip': 67, 'todo': 49, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-14 14:43–14:48 UTC (scheduled run)
- No batches; no owner uploads.
- Page added (1 note linked): warden-consular-establishments (French tr., Paris: Dentu 1815, `deloriginedelan00wardgoog`,
  ch. III p. 22 = n58; English original not found online): vol2-ch6 n93. Passage our choice (Lecky cites the whole work).
- API spend: $0.
- Linkcheck: 0 broken links.
- ALL: 730/850 linked; 55 unlinked notes cite a work
- Queue: Counter({'done': 101, 'skip': 66, 'todo': 49, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-15 02:44–03:10 UTC (scheduled run)
- No batches; no owner uploads. link_queue `next` had only the 6 old hunted notes (all tried before); worked from coverage.py --todo.
- 6 notes linked (4 new pages, 2 new sections/links):
  - vol1-ch3 n125 Locke: new section locke-two-treatises #first-treatise-euhemerus (1821 `twotreatisesofg00lockuoft`, First
    Treatise ch. XI § 141, pp. 156–157 = n175–n176; our identification, the only passage found). FINDING (sources entry,
    "Stronger than the source"): Locke merely lists Jupiter and Saturn among nations' famous ancestors; "adopts very fully" overstates.
  - vol1-ch1 n97 Voltaire: voltaire-dictionnaire-philosophique-superstition (Paris 1822 tome VIII `dictionnairephil08volt`,
    "Superstition" section V, p. 208 = n211). Words exact; punctuation differs (collation table; not on as-printed). Curiosity added.
  - vol2-ch4 n99 "Cebes.": cebes-tablet (Parsons, Boston 1904 `cebestabletwithi00cebeiala`, ch. V–VI p. 24 = n27; ch. XIV
    p. 30 = n33). FINDING (sources entry): Lecky's poison that clings "for ever"; in Cebes the draught of Deceit stays only until
    True Education purges it.
  - vol1-ch3 n184 Romilly: romilly-memoirs (1840 vol. I `memoirsoflifeofs01romi`, pp. 88–89 = n121–n122: Madan's book,
    London executions 51 in 1783 → 97 in 1785). Lecky cites the whole work; passage our choice. Lecky's "230 capital offences"
    not found in the OCR of vols. I–III.
  - vol1-ch3 n39 Natalis Alexander: natalis-alexander-historia-ecclesiastica (1734 tome VI `bub_gb_GeVS7tqvfPIC`, saec. VIII
    Diss. VI §§ V–VI, p. 144 = n157 left column): Daillé's objection from the Libri Carolini, and Natalis concedes Charlemagne
    wrote them. Our identification.
  - vol1-ch1 n43 Diocletian: codex-justinianus-ix-18 (Krüger 1906 `BRes010806`, p. 379 = n408); "the Roman code I have reviewed"
    linked to codex-theodosianus-ix-16 (work level). Lecky's Latin differs from Krüger ("disci", "interest", adds "est et …
    omnino"); probably an older printed text, not checked, so NOT put on as-printed.
- Not done: vol2-ch5 n136 "Thiers" (the saying about the English and French revolutions; no source located).
- API spend: $0. Muse: $0. build_hunts round 7: 0 jobs (20 skipped, 15 exhausted, incl. Luther Tischreden n62, vol1-ch1 n95,
  Philo De vita contemplativa); nothing submitted.
- Linkcheck: 0 broken links.
- ALL: 736/850 linked; 49 unlinked notes cite a work
- Queue: Counter({'done': 107, 'skip': 66, 'todo': 43, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-15 14:44–15:15 UTC (scheduled run)
- No batches; no owner uploads. Worked from coverage.py --todo.
- 8 notes linked (6 new pages, 2 new sections):
  - vol2-ch6 n188 Mme de Staël: stael-de-lallemagne (Paris: Didot 1853 `delallesta00sta`, III.3 p. 402 = n409). Lecky prints
    "à des sensations" for Staël's "à nos sensations" → as-printed.md ("Inside his quotations").
  - vol2-ch6 n137 Vitet: new section vitet-etudes-sur-lhistoire-de-lart #orange-stage (vol. I 1864, p. 186 = n218).
    FINDING (sources, "Dates, figures and names"): Vitet's stage of Orange is 66 METRES wide by 12; Lecky says 66 yards.
  - vol2-ch6 n166 Fitzpatrick: fitzpatrick-life-of-doyle (vol. II 1861 `lifetimescorresp02fitzuoft`, pp. 176–178 = n183–n185):
    Doyle v. Cloncurry on holydays, 1829 ("Saint Monday"; curiosity added). Lecky's note prints "fasts" for holidays (left as is).
  - vol2-ch6 n38 Bossuet: bossuet-instruction-version-trevoux (Vivès 1862 t. III `uvrescompletesde0003boss`, p. 530 = n549).
    Lecky inserts "Mutuum date nihil inde sperantes" into Bossuet's sentence → as-printed.md; also "celle" for 1862 "celles".
  - vol1-ch3 n129 Kant: kant-religion-within-limits-of-reason (Vorländer, Meiner 1922 `diereligioninner00kantuoft`, III § VI,
    p. 126 = n223). Our identification.
  - vol1-ch1 n13 Herder: herder-outlines-philosophy-history-man (Churchill tr., London 1800 `b22010282`, VIII.2 pp. 198–199 =
    n219–n220; running head "Philosophy of History" = Lecky's title). Maury in the same note linked at work level.
  - vol2-ch6 n145 Desprez de Boissy: new section #te-deum (tom. I 1777, p. 124 = n165). FINDING (sources, "Stronger than the
    source"): Desprez tells of the Italian actors only, who got permission under a false name and were stopped by Harlay.
  - vol2-ch4 n80 Grattan: grattan-speeches (Speeches 1822 vol. IV `speechesofrighth04grat`, 13 May 1805, p. 67 = n80).
    Lecky's "restrains every other vice, becomes the prompter" vs "restrains other vices, becomes a prompter" → as-printed.md.
- Dead end: vol2-ch6 n8 Wright, Letter on the … English Peasantry (London 1843): not on archive.org by title (added to owner list).
- Not attempted: vol1-ch3 n170 "Schelling" (the 'sleeps in the stone' saying; no specific source).
- API spend: $0. Muse: $0. build_hunts round 7: 0 jobs (17 skipped, 14 exhausted); nothing submitted.
- Linkcheck: 0 broken links.
- ALL: 744/850 linked; 41 unlinked notes cite a work
- Queue: Counter({'done': 115, 'skip': 65, 'todo': 36, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-16 02:44–03:10 UTC (scheduled run)
- No batches; no owner uploads. Worked from coverage.py --todo.
- 5 notes linked, 5 new pages:
  - vol1-ch3 n117 Bayle: bayle-pensees-diverses-comete (Amsterdam 1749 t. I `pensesdiverse01bayl`, § CXXXIII p. 261 = n296:
    "L'Atheïsme ne conduit pas necessairement à la corruption des mœurs"; our choice). Dictionary and Commentaire linked at work level.
  - vol1-ch3 n127 Spinoza: spinoza-tractatus-theologico-politicus (Elwes tr., Routledge "Lubbock's Hundred Books" reprint
    `tractatustheolog00elweuoft`, ch. I p. 15 = n58; archive record wrongly says Willis 1862). Wall's Hebrew Interpolations not found.
  - vol1-ch1 n65 Calmeil: calmeil-de-la-folie (1845 vol. I `b21523745_0001`, Book III ch. I pp. 167–168 = n182–n183).
  - vol2-ch6 n101 Grævius: graevius-thesaurus-de-luxu-romanorum (Venice 1732 t. VIII `gri_33125016335768`, Kobierzycki's
    De luxu Romanorum, col. 1342 = n747; Bathyllus "Nilo debet suos lepores"). OCR fix in the note: "Grsevius" → "Grævius"
    (checked on Lecky's page).
  - vol2-ch6 n181 Bayle: bayle-nouvelles-lettres-critiques (Œuvres diverses 1737 t. II `BayleOeuvDiv1737t2`, letter XXI,
    p. 311 = n338): Siamese monks and hens, Syrian Christians. Curiosity added. Philo in the same note not linked.
- Tried, not done: vol2-ch6 n76 Páramo (1598 `bub_gb_mOToVY5wvVYC`): index entry "Judæorum de la Guardia duo flagitia nefanda
  … nu. 10, 116" (Lib. II tit. 2 cap. 6), but the OCR of the passage itself is too poor to find quickly; next run could fetch
  the images round p. 163–166 (image = page + 118) and read § 10 there.
- Not attempted: vol1-ch3 n170 Schelling; vol2-ch5 n136 Thiers (no specific source).
- API spend: $0. Muse: $0. build_hunts round 7: 0 jobs; nothing submitted.
- Linkcheck: 0 broken links.
- ALL: 749/850 linked; 36 unlinked notes cite a work
- Queue: Counter({'done': 120, 'skip': 65, 'todo': 31, 'hunted': 6})
- Questions for the owner: none.

## 2026-12-16 14:44–15:10 UTC (scheduled run)
- No batches; no owner uploads. Worked from coverage.py --todo, including several "[dead end?]" notes with new routes.
- 6 notes linked (3 new pages, 3 new sections):
  - vol2-ch6 n76 Páramo: new section paramo-de-origine-inquisitionis #la-guardia. P. 166 is MISSING from `bub_gb_mOToVY5wvVYC`;
    read in the second copy `bub_gb_867nf0ato7UC` (p. 166, misprinted "167", = n289): the Host and the crucified child of La Guardia,
    two "miracles" that moved the Catholic Kings to expel the Jews. Páramo gives two, as true; Lecky's "invented" is his own verdict.
  - vol2-ch4 n44 Mariana: mariana-historia-de-rebus-hispaniae (Spanish Historia general, Madrid 1819 t. XII `A276460`, lib. XXIV
    cap. XVII p. 343 = n384). FINDING (sources, "Stronger than the source"): the same sentence that gives 17,000 reconciled adds
    "dos mil personas fuéron quemadas"; Lecky quotes only the 17,000.
  - vol2-ch5 n21 Berkeley: new section berkeley-querist #catholics-in-college (1750 ed., query 191, p. 21 = n26). Lecky's
    "No. 291, published in 1735" does not match: 1735 Part I q. 291 is on popish recusants; 1750 numbers it 191.
  - vol2-ch5 n32, n4, n106 Avis aux réfugiez (previously "not online"): avis-aux-refugiez, from Bayle's Œuvres diverses t. II
    (1737) `BayleOeuvDiv1737t2`: pp. 568 (n595, Julian's invectives), 571 (n598, Mars Gallicus bishopric), 572 (n599, the
    "contract" of kings and subjects). All our identifications (Lecky's 1692 page numbers cannot be checked).
- OCR fix: vol2-ch6 n29 "Conferences sur T Usure" → "Conférences sur l'Usure" (checked on Lecky's page). The book is not on
  archive.org (title search).
- Dead ends this run: Rios, Estudios sobre los judíos (Spanish 1848 `estudioshistoric00amad`): the 1391 Seville riot (pp. 70–72)
  gives no number of victims; Lecky's p. 77 is the French translation. Melanchthon De anima (vol1-ch3 n173): Corpus Reformatorum
  XIII (`philippimelantho0013mela`) does not contain "Mares nascuntur … dextrâ parte" (the revised text; Lecky's earlier
  edition not online). Jurieu Droits des deux souverains: still not on archive.org.
- API spend: $0. Muse: $0. build_hunts round 7: 0 jobs; nothing submitted.
- Linkcheck: 0 broken links.
- ALL: 755/850 linked; 30 unlinked notes cite a work
- Queue: Counter({'done': 126, 'skip': 62, 'todo': 29, 'hunted': 5})
- Questions for the owner: none.

## 2026-12-17 02:44–03:00 UTC (scheduled run)
- No batches; no owner uploads. Worked through the remaining coverage list, most of it dead ends.
- 3 notes linked:
  - vol1-ch4 n33 Calvin: calvin-institutes-iii-23 (Allen tr., Philadelphia 1844, vol. II `institutesofchri02calv`, III.23.7,
    p. 170 = n173; "It is an awful decree, I confess"). Section our choice within Lecky's chs. 21–23. Edwards's Freedom of Will
    in the same note linked at work level. (Tholuck's Latin 1834 `ioanniscalviniin02calv` turned out to hold an English text.)
  - vol2-ch4 n62: Bayle's Contrains-les d'entrer linked at work level (bayle-commentaire-philosophique); Jurieu's
    Droits des deux souverains still not on archive.org.
  - vol1-ch3 n128: Saintes linked at work level; the Lessing passage is still not identified (pp. 97–103 have nothing like it).
- Dead ends confirmed: Hotman Franco-Gallia 1586 `bub_gb_U7lMre-TEfwC` ch. 9 = "De Regis domanio … apanagio", not Lecky's subject
  (n109; Lecky's edition numbers chapters differently); Concina Usura contractus trini not on archive.org (n48, n55); Jerome
  "Epist. lib. ii. ep. 18" / "Epist. 28" (vol1-ch4 n5–6) not attempted.
- API spend: $0. Muse: $0. build_hunts round 7: 0 jobs; nothing submitted.
- Linkcheck: 0 broken links.
- ALL: 758/850 linked; 27 unlinked notes cite a work
- Queue: Counter({'done': 129, 'skip': 62, 'todo': 28, 'hunted': 3})
- Questions for the owner: the remaining 27 unlinked notes are almost all books not on archive.org (list in
  notes/owner-pdf-list.md) or citations with no traceable passage. Further unattended runs will find little; would you like
  the scheduled runs reduced (e.g. once a day), or pointed at another task (e.g. checking existing pages, or the next volume)?

## 2026-12-17 14:44–15:00 UTC (scheduled run)
- No batches; no owner uploads.
- 2 notes linked, 2 new pages:
  - vol1-ch1 n62 (Luther + Stewart): luther-table-talk (Hazlitt tr., Bohn 1857 `tabletalkofmarti00luth`, no. DLXXXI,
    pp. 251–252 = n360–n361: "I would burn all of them"; our identification) and stewart-dissertation #erasmus (p. 57).
  - vol1-ch1 n165 Stewart: stewart-dissertation #scotch-witchcraft (Collected Works vol. I, Edinburgh: Constable 1854,
    `collectedworks01stewuoft`, p. 508 = n523: "the silent and slow influence of moral causes"). FINDING: both of Lecky's
    Stewart page numbers (57, 508) match this 1854 edition; the earlier dead end was from the 1824 printing.
- Dead ends confirmed: Murphy's Life of Garrick 1801 (vols. 1–2: `lifedavidgarric00murpgoog`, `10063391bsb`) has no Burke
  tribute (vol2-ch6 n102); Neander vol. ii p. 370 (earlier); Charron "p. iii" not identifiable (1836 ed. `delasagessetrois00charuoft`
  has the chapters on obedience but no edition matches Lecky's page).
- API spend: $0. Muse: $0. build_hunts round 7: 0 jobs; nothing submitted.
- Linkcheck: 0 broken links.
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Queue: Counter({'done': 131, 'skip': 61, 'todo': 27, 'hunted': 3})
- Questions for the owner: as last run (whether to reduce the schedule or give the runs another task).

## 2026-12-18 02:44–02:55 UTC (scheduled run)
- No batches; no owner uploads. No notes linked.
- Retried: Raoul-Rochette, Discours sur les types de l'art chrétien (vol1-ch3 n19): not among his works on archive.org (searched
  by author: Cours d'archéologie, Tableau des catacombes, Mémoires etc. only). Kellerus, Tyrannicidium (vol2-ch5 n69, n80): only the
  German 1611 translation `10521040bsb`. Both stay on the owner list.
- Checked: vol2-ch5 n69 text already reads "seu" (Lecky's page confirms); coverage.py shows "sen" from its own parse.
- API spend: $0. Muse: $0. build_hunts round 7: 0 jobs; nothing submitted.
- Linkcheck: 0 broken links.
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Queue: Counter({'done': 131, 'skip': 61, 'todo': 27, 'hunted': 3})
- Questions for the owner: the scheduled runs have nothing left to do without new scans (see last runs). Please decide whether to
  pause or reduce them, add archive.org ids under "Owner uploads", or set the runs a different task.

## 2026-12-18 14:44–14:50 UTC (scheduled run)
- No batches; no owner uploads. No notes linked.
- Retried Sharon Turner (vol2-ch6 n99, Roger Bacon and Arabian learning, "vol. iv. pp. 39-40"): the 1830 3rd-ed. Middle Ages vol. IV
  (`historyenglandf08turngoog`) and the 1839 twelve-volume set vol. VII (`historyengland01unkngoog`, same text) begin with
  Richard III and contain no Roger Bacon; Lecky's volume must be another edition (the 1823 set has only vols. 1–3 online, BSB).
  Still a dead end.
- API spend: $0. Muse: $0. build_hunts not run (it has written 0 jobs on every run since 15 Dec; nothing new to hunt).
- Linkcheck: not needed (no content changes).
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Queue: Counter({'done': 131, 'skip': 61, 'todo': 27, 'hunted': 3})
- Questions for the owner: as in the last four runs: the scheduled runs have nothing left to link without new scans. Please
  pause or reduce them, add scans under "Owner uploads", or give the runs another task.

## 2026-12-18 (attended session: owner's decision)
- The scheduled task is now "Lecky daily audit": once a day at 02:43 Europe/Dublin (was twice daily). Its prompt is the new
  notes/worker-prompt.md: audit existing source pages, newest first, 8 per run, via the new `tools/audit_queue.py`
  (queue in data/audit-queue.json, 348 pages). Footnote work resumes automatically for any book the owner adds under
  "Owner uploads" in notes/owner-pdf-list.md. CLAUDE.md "Scheduled runs" updated.

## 2026-12-19 02:44–03:00 UTC (scheduled run: first daily audit)
- No owner uploads. Audited 24 pages (three batches of 8, newest first): stewart-dissertation, luther-table-talk,
  calvin-institutes-iii-23, spinoza-tractatus-theologico-politicus, mariana-historia-de-rebus-hispaniae, graevius-thesaurus-de-luxu-romanorum,
  calmeil-de-la-folie, bayle-pensees-diverses-comete, bayle-nouvelles-lettres-critiques, avis-aux-refugiez, voltaire, romilly,
  natalis-alexander, kant-religion-within-limits-of-reason, stael-de-lallemagne, herder-outlines-philosophy-history-man,
  grattan-speeches, fitzpatrick-life-of-doyle, codex-justinianus-ix-18, cebes-tablet, bossuet-instruction-version-trevoux,
  warden-consular-establishments, rohrbacher-histoire-eglise-catholique, monteil-histoire-des-francais.
- Scan links: all correct (page headers checked on the images). Index passage counts and footnote anchors: all correct.
- Crops redone: calvin (now shows all of § VII), mariana (bottom extended), avis-aux-refugiez Julian (re-cut at the column
  gutter), natalis-alexander (widened); grattan and rohrbacher (half-cut last line trimmed).
- Unsupported facts removed or labelled: luther ("sayings recorded by his guests" removed; Hazlitt labelled as from the
  archive.org record), bayle-pensees ("which scandalised his age"), voltaire (life dates), romilly ("law reformer"),
  bayle-nouvelles-lettres ("second series of letters"; letter XXI now described as the scan shows it), mariana (Torquemada
  margin note labelled "read in the OCR").
- Transcription / OCR: Lecky prints "Refugiez" without an accent (checked on his pages, notes 4, 32, 106): 8 occurrences
  corrected in vol2-ch5.md and avis-aux-refugiez.md; vol1-ch1 n165 "Dissert," → "Dissert." (checked on his page).
- Claims about Lecky: kant abstract softened (his "however natural" goes a little beyond Kant); Monteil "tenth century"
  re-checked on Lecky's page (n352): as printed.
- Link added: vol1-ch1 n86 (Stewart, Dissertation pp. 52–54), work-level.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 24 done, 324 to do, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: none.

## 2026-12-20 02:43–02:50 UTC (scheduled run: daily audit)
- No new owner uploads (Montfaucon was dealt with on 1 Dec). Audited 8 pages: malthus-essay-on-population,
  chevalier-cours-economie-politique-monnaie, julian-edict-on-teachers, libanius-pro-templis,
  gregory-nazianzen-invectives-against-julian, laing-tour-in-sweden, casaubon-of-credulity-and-incredulity, muller-manuel-darcheologie.
- Scan links: all 17 correct (page numbers checked on the images). Footnote anchors: all correct.
- Index count: julian-edict-on-teachers has 2 passages, index said 1: fixed.
- Crops redone: libanius pp. 77–78 (first and last quoted lines were half cut; re-cut from n93/n94); half-cut stray lines
  trimmed on julian p. 69 and p. 70 and gregory p. 30.
- Unsupported or overstated facts: casaubon "son of Isaac Casaubon, as Lecky says" (Lecky says only "son of the great Greek
  scholar"; Isaac now rests on Wikipedia, fetched today); libanius "the Greek-Latin edition of 1627" → Lecky's own words
  "Libanii Opera (ed. 1627)".
- Finding about Lecky: he calls Meric Casaubon "the learned Dean of Canterbury" (checked on his page, vol. I scan image n158); Wikipedia
  says Casaubon held a prebendal stall at Canterbury, not the deanery. Noted on the Casaubon page's Author row only.
- Lecky's references re-checked: Müller "vol. i. pp. 251-2" and Chevalier "sec. v. c. 1" match the pages used.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 32 done, 316 to do, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: should "Dean of Canterbury" (Casaubon was a prebendary) also go on lecky-and-his-sources.md
  under "Dates, figures and names"? It is a small slip, so it was left on the source page only.

## 2026-12-21 02:44 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages: grote-history-of-greece, whately-bacons-essays-annotations,
  webster-displaying-supposed-witchcraft, vitruvius-de-architectura, pitra-spicilegium-solesmense-melito-clavis, grotius-epistolae,
  chartario-praxis-interrogandorum-reorum, carpenter-principles-of-human-physiology.
- Scan links: all 11 correct (page numbers or headings checked on the images). Index counts and footnote anchors: all correct.
- Facts: all supported. Whately "Archbishop of Dublin" (title page); Webster's dates, "cleric and physician" and the 1677 date
  (Wikipedia, fetched today, and the archive.org record); Grotius's dates and the Grote first edition (archive.org records).
- Crops: sliced fragments of neighbouring lines trimmed on grote p. 123, webster p. 127 and p. 171, chartario p. 201,
  carpenter p. 808. Faint descenders remain at the top of webster p. 171 and carpenter p. 808 where the scanned lines are
  skewed; cutting lower would clip quoted words.
- Transcriptions: at least four lines of each page compared with the image; no errors found.
- Finding re-checked on Lecky's page: "Praxis Interrogandarum Rerum (Romæ, 1618), p. 201" (vol. II, scan image n298), as recorded on
  as-printed.md.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 40 done, 308 to do, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: still open from 20 Dec: should Lecky's "Dean of Canterbury" (Casaubon was a prebendary) also go
  on lecky-and-his-sources.md?

## 2026-12-22 02:44 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages: schmidt-mysticisme-allemand, saintes-histoire-du-rationalisme,
  malebranche-recherche-de-la-verite, lavigerie-ecole-chretienne-dedesse, ennemoser-history-of-magic, edwards-original-sin,
  biographie-universelle, ammianus-marcellinus-roman-history.
- Scan links: all 14 correct (page numbers or running heads checked on the images). Index counts and footnote anchors: correct.
- Facts: these pages already label their imprints "per the archive.org record"; the records were re-fetched and agree
  (Lavigerie 1850, Ennemoser/Howitt, Bohn 1854). Schmidt: "Paris" was not in the record; the OCR of the title page has it
  ("Paris, Typographie de Firmin Didot frères", an extract from tome II of the Académie's Mémoires), so the row now cites that.
- Crops: Biographie universelle Pomponace (a, b) and Glanvill showed cut-off words from the neighbouring column; cropped at the
  column gutter. Thin slivers of adjacent lines at the top or bottom of several crops (Malebranche, Edwards, Ennemoser,
  Biographie, Ammianus) were left: cosmetic, no transcribed words affected.
- Transcriptions: compared on every page; no errors found.
- Finding re-checked on Lecky's page: "David de Dianant" (vol. I, scan image n404), as the Schmidt page says.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 48 done, 300 to do, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: still open from 20 Dec: should Lecky's "Dean of Canterbury" (Casaubon was a prebendary) also go
  on lecky-and-his-sources.md?

## 2026-12-23 02:44–02:50 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages: whewell-history-of-scientific-ideas, warburton-divine-legation,
  wade-middle-and-working-classes, stafford-compendious-examination, sale-koran-preliminary-discourse,
  sabatier-legislation-femmes-publiques, renan-cantique-des-cantiques, perin-richesse-societes-chretiennes.
- Method: this time each page was read whole and its claims compared with the OCR around the passage and with Lecky's full
  note, not only the front matter and sample lines. That is what turned up the three text errors below.
- Finding corrected: stafford gave the "general dearth" speech to the Capper and said the automatic hunt was wrong to name the
  Merchant. The hunt was right: "Marchaunt. So be the most parte of all the townes …" opens the speech at the foot of p. 246
  (image n251), and the p. 247 margin has "Complaynt of townes by marchauntmen". Corrected in the description, status and abstract;
  no other page repeated it.
- Claims about Lecky corrected: sabatier said Lecky gives no page; vol. II ch. VI note 67 gives pp. 103 and 105–106 (p. 103
  re-read on his page), and they match this printing.
- Translation corrected (sabatier): "la baillive" is the woman who ran the house ("l'abbesse ou baillive", art. III, p. 101, OCR),
  not "the bailiff"; "reine galante" is not "gallant queen".
- Abstract corrected (wade): the statute fixed wages at those of the 20th year of the reign, not "of five years before".
- Transcription: stafford "knives" → "kniues".
- Crops: warburton, wade (now runs further down the transcribed passage) and renan p. 146 re-cut from the page images; sliced lines
  trimmed on stafford, sale, sabatier p. 18 and p. 106.
- Scan links: all 15 correct. Index counts and footnote anchors: correct. Imprints agree with the archive.org records.
- Log corrected: in the 20, 21 and 22 Dec entries three scan-image numbers could be read as footnote numbers; now labelled.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 56 done, 292 to do, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: (1) the 48 pages audited on 19–22 Dec had a lighter check (sample lines, front matter, links). Should
  they go back to the end of the queue for a full read? (2) Still open from 20 Dec: should Lecky's "Dean of Canterbury"
  (Casaubon was a prebendary) also go on lecky-and-his-sources.md?

## 2026-12-24 02:44–02:50 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages, each read whole against Lecky's text and the scan: parnell-penal-laws,
  ouin-lacroix-corporations-rouen, milton-comus, leroy-etudes-sur-les-mysteres, jerome-vita-hilarionis,
  janet-materialisme-contemporain, jacob-recueil-de-farces, glanvill-vanity-of-dogmatizing. Milton and Janet needed nothing.
- Claims about Lecky corrected:
  - jerome: said Lecky took the miracle "from Beugnot" (he cites Jerome's Life and only adds that Beugnot relates it) and that
    Jerome has "every element" of his version. In Lecky the horses are sprinkled as the signal is given; in Jerome, before it.
  - ouin-lacroix: said Lecky's text gives all the page's dates; he does not use chocolate 1650 or coffee 1655.
  - leroy: quoted Lecky as "having assumed the dress …"; he wrote "assumed the dress …" (re-read on his page, vol. II image n349).
- Wrong page number: jacob, the preface begins on p. 213 (unnumbered; the next page is 214), not p. 211. The link was right.
- Edition detail: parnell, the scan is the second part of the Pamphleteer reprint ("Continued from No. XXXIX"), not "paginated 434 ff.".
- Transcription: glanvill p. 99 "Realities" → "Realties" (as printed). jerome: the sentence broken off at the end of col. 37 is
  completed from the first lines of col. 38 (same image), which hold the call for the magician's punishment and the conversions.
- Crops: leroy p. 5 and glanvill p. 99 re-cut to show all the transcribed lines; edges trimmed on leroy p. 6, ouin-lacroix, jerome.
- Scan links: all 13 correct. Index counts and footnote anchors: correct.
- New tool: `python3 tools/audit_quotes.py SLUG...` lists quotations in a page's front matter found neither in Lecky, nor in the
  page's transcription, nor in the OCR (translations are false alarms). It caught the Leroy misquotation. Use it in step 3b/3e.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 64 done, 284 to do, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner (both still open): (1) put the 48 pages audited lightly on 19–22 Dec back in the queue for a full read?
  (2) should Lecky's "Dean of Canterbury" (Casaubon was a prebendary) also go on lecky-and-his-sources.md?

## 2026-12-24 (attended: owner's decision)
- The 48 pages audited lightly on 19–22 Dec are back in the queue as "recheck": `audit_queue.py next` lists them after all "todo"
  pages. CLAUDE.md now tells the runs to read each page whole. Question (1) of 24 Dec is closed; the "Dean of Canterbury" one is open.

## 2026-12-25 02:44–02:50 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages, each read whole: domat-loix-civiles, de-maistre-du-pape, cosmas-topographia-christiana,
  colomb-de-batines-bibliografia-rappresentazioni, chevalier-probable-fall-in-the-value-of-gold, bouterwek-spanish-literature,
  baxter-certainty-world-of-spirits, anderson-origin-of-commerce.
- Text errors:
  - anderson: the abstract quoted "The Brotherhood of St. Thomas Becket" from p. 117; p. 117 has "stiled, of St. Thomas Becket"
    (the longer name is elsewhere in the volume). The usury remark on p. 304 stands under A.D. 1488, not 1487. The page still said
    vol. I ch. III note 81 "is not yet linked", though it is linked and has its own section.
  - colomb-de-batines: p. 79 now read on the image ("dell' Uomo", "dacchè"); the French "débat" of wine and water is given under the
    entry after no. VIII, a different piece on the same subject, which the transcription had run together with no. VIII.
  - vol1-ch3 note 98, our bracketed translation of Cosmas: "is joined to the earth" is not in the Latin; now as on the source page.
- Index counts: colomb-de-batines 1 → 2 passages, anderson 4 → 5.
- Crops: colomb p. 78 (its quoted line was missing), cosmas preface p. v (ended before the quoted text did) and p. 129 re-cut;
  edges trimmed on cosmas p. 126 and domat.
- Scan links: all 22 correct. Lecky re-read on his pages: "id nos quod fatemur gnari, scilicet … credendum" (Cosmas collation) and
  "600 ladies more queenly than herself" (Anderson collation): both as our tables say.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 24 done, 276 to do, 48 to re-read, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: still open: should Lecky's "Dean of Canterbury" (Casaubon was a prebendary) also go on
  lecky-and-his-sources.md?

## 2026-12-26 02:44–02:48 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages, each read whole: wood-athenae-oxonienses, wesley-journal, toland-life-of-harrington,
  thierry-histoire-du-tiers-etat, tertullian-de-corona, smollett-humphry-clinker, sewell-christian-politics, selden-table-talk.
- Text errors:
  - tertullian: the archive.org date "1800" cannot be right (the introduction, OCR, cites Oehler's edition of 1853 as recent); the
    page now says so and names the editor, G. Currey (title page, OCR). Translation: the soldiers "were being paid off" (sounds
    like discharge) → "were being paid their largess" (Currey's note on expungere). One quotation in the abstract now matches the text.
  - wesley: Lecky's quotation begins at "It is true likewise", a sentence earlier than the page showed; "seperate" as printed.
  - toland: the Wikipedia link for James Harrington went to a disambiguation page; now to the author's article.
  - sewell: "the quotation is exact" qualified (exact words; Lecky joins two sentences and drops the italics).
- Crops: toland (first line was cut; Cromwell's reply now included) and smollett p. 34 (first quoted words were cut) re-cut from the
  page images; edges trimmed on wood vol. IV, thierry, selden (Church of Rome) and wesley.
- Scan links: all 15 correct. Index counts and footnote anchors: correct. Transcriptions compared on the images.
- Lecky re-read on his page: "spread through the land" (vol. I, scan image n163), as the Wesley collation says.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 32 done, 268 to do, 48 to re-read, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: still open: should Lecky's "Dean of Canterbury" (Casaubon was a prebendary) also go on
  lecky-and-his-sources.md?

## 2026-12-27 02:44–02:49 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages, each read whole: scaligerana, michelet-origines-du-droit-francais,
  maine-de-biran-rapports-du-physique-et-du-moral, maimbourg-histoire-des-iconoclastes, littre-auguste-comte, jewel-sermons,
  hitchcock-religion-of-geology, des-mousseaux-moeurs-et-pratiques-des-demons.
- No wrong fact and no wrong finding about Lecky this time. Small text fixes:
  - quotations in the abstracts that did not match this edition's own translation further down: michelet, maine-de-biran, littre (two).
  - maimbourg: Lecky spells "Hinckmar" in the sentence quoted (re-read on his page, vol. I scan image n269).
  - scaligerana: the heading is printed "Herætici", not "Heretici".
  - jewel: collation table lacked Lecky's changed opening ("May it please your grace" for "it may please your grace").
- Crops: half-cut lines trimmed on scaligerana (both), jewel, hitchcock.
- Scan links: all 12 correct. Index counts and footnote anchors: correct. Wikipedia fetched for Hitchcock, Gougenot des Mousseaux
  and Maimbourg: the descriptions on the pages are supported.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 40 done, 260 to do, 48 to re-read, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: still open: should Lecky's "Dean of Canterbury" (Casaubon was a prebendary) also go on
  lecky-and-his-sources.md?

## 2026-12-28 02:44–02:47 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages, each read whole: collection-rare-curious-tracts-witchcraft,
  chalmers-discourses-modern-astronomy, bacon-advancement-of-learning, augsburg-confession, platina-lives-of-the-popes,
  locke-considerations-lowering-of-interest, gataker-nature-and-use-of-lots, brady-historical-treatise-of-cities.
- Text errors:
  - platina: the abstract applied "hopeful … for wit and learning" to the whole Academy; Platina says it of one man, Augustinus
    Campanus. "Some dying under it" understated him: "a great part died of their pains" (p. 288, OCR). Editor (W. Benham) and full
    imprint now given from the title page (OCR).
  - bacon: "Bacon's footnote" is a footnote of the 1861 edition.
  - gataker: the transcription said "spelling as printed" but had silently modernised most u/v and i/j; now said, and consistent.
  - chalmers: "travailed" → "travailled" (as printed). locke: "eat up" → "Eat up".
- Gaps closed: augsburg-confession, the translator Richard Taverner read on the title page (OCR); brady, Lecky's quotation
  compared with the source ("bondsman" for "Bond-Man", "a year and a day" for "a Year and Day"; first read on his page).
- Crops: locke re-cut (its last word was cut); half-cut lines trimmed on bacon, curious tracts and gataker.
- Scan links: all 13 correct. Index counts and footnote anchors: correct.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 48 done, 252 to do, 48 to re-read, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: still open: should Lecky's "Dean of Canterbury" (Casaubon was a prebendary) also go on
  lecky-and-his-sources.md?

## 2026-12-29 02:44–02:50 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages, each read whole: bodin-six-livres-de-la-republique, bertrand-magnetisme-animal-en-france,
  taylor-ductor-dubitantium, strutt-sports-and-pastimes, raxo-de-cometis, mone-lateinische-hymnen, marangoni-sancta-sanctorum,
  laplace-theorie-analytique-des-probabilites.
- Errors of ours:
  - strutt: the page and lecky-and-his-sources.md said the cock-stele skill was the child's, not More's. Strutt's "his" can be read
    either way; both now say so. "Accustomed to boast" is still Lecky's own (re-read on his page, vol. I, scan image n361).
  - marangoni: "canon of Rome" was unsupported; Wikipedia has a canon of Anagni and apostolic protonotary (the 1747 title page, OCR,
    has "già Canonico"). Also corrected on marangoni-cose-gentilesche.
  - Wikipedia link for Joseph Strutt went to a disambiguation page: corrected here and on strutt-manners-and-customs.
- Wording: bodin and raxo, abstract quotations made to match the pages' own translations. mone: heading of no. 460 is printed "Maria".
- Crops: bodin, taylor, mone 465 and marangoni p. 153–154 re-cut (transcribed words were cut off); mone 460, raxo and marangoni
  p. 235 trimmed.
- Scan links: all 21 correct (marangoni p. 154 added to the edition row). Index counts and footnote anchors: correct.
- New tool: tools/audit_kit.py (scans, contact sheets, crops), replacing helper scripts lost when the container was replaced.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 56 done, 244 to do, 48 to re-read, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: still open: should Lecky's "Dean of Canterbury" (Casaubon was a prebendary) also go on
  lecky-and-his-sources.md?

## 2026-12-29 (owner's reply)
- "Add it": Lecky's "Dean of Canterbury" (vol. I, scan image n158, read) added to lecky-and-his-sources.md, "Dates, figures and names".
  That question is closed; no questions are open.

## 2026-12-30 02:44–02:49 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages, each read whole: king-psalter-of-the-blessed-virgin, fromondus-ant-aristarchus,
  craig-theologiae-christianae-principia, collin-de-plancy-dictionnaire-infernal, tertullian-ad-nationes, taillandier-scot-erigene,
  smith-wealth-of-nations, say-traite-deconomie-politique.
- Finding corrected: tertullian. We faulted Lecky's "occasionally" because Tertullian says "often" (saepe). Saepe stands with Attis,
  not clearly with the Hercules burning, and the parallel in the Apologeticum (same volume, OCR) has aliquando. Removed from the source
  page and from lecky-and-his-sources.md; the other point (arena, no tragedy in the passage) stands.
- Unsupported facts removed: king, "Protestant clergyman of Dublin" (title page, OCR: "A.B., S.T.C.D."); taillandier, "doctoral"
  (the book calls itself a thesis, OCR). collin-de-plancy: the 1844 text is nearly, not exactly, the same.
- Transcription: fromondus "Carmelitani" (we had Carmelitano, also in the collation table); taillandier ἅδης (we had ᾅδης);
  say "là ou" as printed (we had silently corrected it to où).
- Quotations in abstracts made to match the pages' own translations: tertullian (also description and index), taillandier.
- Crops: half-cut lines trimmed on king, collin-de-plancy, tertullian, taillandier, smith, say (2).
- Scan links: all 12 correct. Index counts and footnote anchors: correct. Lecky's page re-read for "censuit dictos hic Copernicum"
  (vol. I, scan image n329) and "some early theologians" (n407): both as we print them.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 64 done, 236 to do, 48 to re-read, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: none.

## 2026-12-31 02:44–02:49 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages, each read whole: montalembert-moines-doccident, matthew-of-westminster-flores-historiarum,
  magnin-origines-du-theatre, loiseleur-crimes-et-peines, lemoine-vitalisme-de-stahl, legrand-daussy-vie-privee-des-francois,
  demosthenes-olynthiacs, bentham-defence-of-usury.
- Wording of ours corrected: lemoine, the French has "savants" (the learned), we said physicians (page and index), and Lecky does not
  follow it "almost word for word", only closely. demosthenes, the abstract joined two phrases into a quotation not in the text; the
  paraphrase in brackets is now the translator's own words (p. 54, OCR).
- Sources of facts: loiseleur, the scan's own record has no dates for him; the record of another of his books has (now linked).
  His p. 337 footnote and p. 92 paragraph, marked OCR, now read on the images.
- Transcription (spelling as printed): legrand-daussy "Négociants", "Evreux", "Ecole"; loiseleur "poëte".
- Index: legrand-daussy has 2 passages, not 1; note 165 added.
- Crops: re-cut demosthenes, bentham and legrand-daussy III p. 127 (lines were cut); half-lines trimmed on matthew (2), loiseleur (3),
  lemoine, legrand-daussy I p. 62.
- Scan links: 20 images fetched, all correct (matthew p. 497 = n510 has no link and was seen only in the crop). Footnote anchors: correct.
- Lecky's pages re-read: "184 monasteries" and "two millions of florins" (vol. II, scan image n412), "stolen a quail" (n270): as we say.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 72 done, 228 to do, 48 to re-read, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: none.

## 2027-01-01 02:44–02:48 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages, each read whole: babbage-economy-of-machinery, seneca-epistle-31, plato-phaedo, more-utopia,
  lessing-laokoon, justin-martyr-first-apology, heyne-opuscula-academica, denis-idees-morales.
- Claims of ours corrected: plato, "Ghosts in Plato do not scare anyone" was too sweeping (the editor's note on the page we cite points
  to Laws 865d, where a slain man's spirit terrifies his killer); now limited to this passage. babbage, the subtitle said two figures were
  transposed: one is (123 for 132), the other is simply different (51 for 52). justin, "Lecky's irony" was a guess: removed.
- Misquotations: heyne, title of the essay (read on p. 338); more, "leaue nothing stondynge" (p. 52, read on the image).
- Facts: babbage, the scan has the preface to the third edition (OCR); denis, "classical scholar" replaced by what his title page says.
- Quotations in abstracts made to match the pages' own translations: seneca (also curiosities.md), plato, lessing, heyne.
- Crops: re-cut babbage, heyne, denis p. 18, more (2) (transcribed lines were cut); trimmed seneca, plato, denis p. 105.
- Scan links: all 13 correct. Index counts and footnote anchors: correct.
- Lecky's pages re-read: "fifty-one" and "123 per cent." (vol. II, scan image n397); "Deus nudus est" (vol. I, n280), Heyne "p. 339 …
  very doubtful" (n283), "eyes and nose" (n238): as we say.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 80 done, 220 to do, 48 to re-read, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: none.

## 2027-01-02 02:44–02:47 UTC (scheduled run: daily audit)
- No new owner uploads. Audited 8 pages, each read whole: augustine-de-genesi-contra-manichaeos, zosimus-new-history,
  wright-narratives-of-sorcery-and-magic, wier-de-praestigiis-daemonum, wall-history-of-infant-baptism,
  voltaire-lettres-philosophiques-xiv, voltaire-dictionnaire-philosophique-patrie, vives-de-anima.
- Finding corrected: augustine. We said the "bone of his bone" gloss in II.13 was "not for Christ and the Church". II.13 § 19 itself
  goes on to Christ and the Church (Ephesians 5) and to chastity, and II.24 is headed "Adam Christus, Eva Ecclesia" (both read on the
  images). Lecky's fault is the chapter number only. Corrected on the page and on lecky-and-his-sources.md.
- Wrong fact: vives, the 1555 printing is Lyon (title page read: "Lugduni, apud Ioannem Frellonium"), not Basel; also in the index.
- Unsupported or wrong statements: augustine "first commentary"; wier "the most important sixteenth-century attack"; zosimus "usually
  read as a pun" (now our reading) and the link to a disambiguation page; wall born 1647 (Wikipedia), Oxford title page now used.
- Page numbers read: zosimus p. 110, voltaire-lettres p. 4. Transcription: wall "Rhemes", and an omission now marked.
- Index: wier has 2 passages, not 1.
- Crops: re-cut vives; half-lines trimmed on augustine (4), zosimus (2), wier.
- Scan links: all 24 correct. Footnote anchors: correct. Patrie compared again with French Wikisource: text and order as we say.
- Lecky's pages re-read: "Bone of his bone" (vol. I, scan image n320), "ad ludum et perniciem simpli-" (n110): as we say.
- API spend: $0. Muse: $0. Linkcheck: 0 broken links.
- audit: 88 done, 212 to do, 48 to re-read, 348 pages
- ALL: 760/850 linked; 25 unlinked notes cite a work
- Questions for the owner: none.
