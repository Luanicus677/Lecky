# Books for the owner to fetch

These books are cited by Lecky but are not readable from the Claude machine: not on archive.org, or only on
Google Books / Gallica / HathiTrust, which block it. Your browser can reach them. A PDF uploaded to archive.org
becomes readable by the scheduled runs within about a day.

Ranked by how many unlinked footnotes each book unlocks. Built 1 Dec 2026 from data/link-queue.json.

## How to do it (about 10 minutes per book)

1. **Find it.** Try, in this order:
   - Google Books: https://books.google.com, search the title. In the left-hand filter choose "Full view"
     (sometimes under "Any view" or "Tools"). Open the book; the **Download PDF** link is in the menu at the
     top left of the reader (sometimes behind a gear or three-dot icon).
   - Gallica (French books): https://gallica.bnf.fr. The download button is the downward-arrow icon in the
     reader's toolbar; choose "Document complet".
   - HathiTrust: https://babel.hathitrust.org. Outside a member university, whole-book download is often
     blocked; if so, skip it and tell me the link instead.
2. **Check the edition** against the "Lecky's edition" column where one is given: Lecky's page numbers only
   match his edition.
3. **Upload to archive.org.** Make a free account at https://archive.org (top right, "Sign up"). Then click
   the **Upload** icon (an upward arrow, top right), drag in the PDF, and fill in: Title, Author (Creator),
   Date, Language. Under "Licence", choose public domain (CC0 / "No known copyright"). Collection: leave as
   "Community texts". Click "Upload and create your item".
4. **Tell me the address** of the new item (https://archive.org/details/SOMETHING): paste it in a session or
   add it under "Owner uploads" at the end of this file. Archive.org makes the text layer in a few hours.

## Tier 1: known dead ends, several notes each (best value)

| Book | Lecky's edition | Notes it unlocks | Where to look |
|---|---|---|---|
| DONE (uploaded 1 Dec): Montfaucon (ed.), *Collectio nova patrum et scriptorum graecorum*, tome II (contains Cosmas Indicopleustes, *Topographia Christiana*) | Paris 1706 | 5: vol1-ch3 n94, 95, 96, 98, 110 | Google Books; Gallica |
| NOT NEEDED (1 Dec: the 1764 scan on archive.org fits): Adam Anderson, *An Historical and Chronological Deduction of the Origin of Commerce* | unknown: his pages match none of the 1764, 1787 and 1801 scans. Look for any other edition (e.g. 1789-1790 Dublin, 4 vols) | 5: vol1-ch3 n81; vol2-ch6 n50, 84, 86, 91 | Google Books; HathiTrust |
| [Bayle, attrib.], *Avis important aux réfugiez sur leur prochain retour en France* | 1692 | 4: vol2-ch5 n4, 32, 106, 135 | Google Books; Gallica |
| Isaac de Beausobre, *Histoire critique de Manichée et du manichéisme*, tome I | Amsterdam 1734 | 3: vol1-ch3 n88, 93, 144 | Google Books ids already known: vol. 1 `ticVAAAAQAAJ` (https://books.google.com/books?id=ticVAAAAQAAJ) |

## Tier 2: dead ends, one or two notes each

| Book | Lecky's edition | Notes | Where to look |
|---|---|---|---|
| Daniele Concina, *Usura contractus trini dissertationibus historico-theologicis demonstrata* | 1746/1748 | 2: vol2-ch6 n48, 55 | Google Books |
| [Le Semelier], *Conférences ecclésiastiques de Paris sur l'usure et la restitution*, tome I | | 2: vol2-ch6 n29, 36 | Google Books; Gallica |
| Pierre Jurieu, *Des droits des deux souverains en matière de religion* | Rotterdam 1687 | 2: vol2-ch4 n62, 63 | Gallica; Google Books (previously thought library-only) |
| Jacob Keller, *Tyrannicidium* (Latin) | 1611 | 2: vol2-ch5 n69, 80 | Google Books; MDZ (digitale-sammlungen.de) |
| José Amador de los Ríos, *Études historiques, politiques et littéraires sur les Juifs d'Espagne* (French tr.) | Paris 1861 | 2: vol2-ch6 n67, 72 | Google Books; Gallica |
| François Hotman, *Franco-Gallia* | edition with lib. i c. 9 matching Lecky | 2: vol2-ch5 n108, 109 | Google Books |
| Dugald Stewart, *Dissertation exhibiting the Progress of Metaphysical, Ethical and Political Philosophy* | an edition with p. 57 on Erasmus and witchcraft, p. 508 for the other note (not the 1824 printing) | 2: vol1-ch1 n62, 165 | Google Books; HathiTrust |
| Pierre Charron, *De la sagesse* (an edition with clean type) and *Les trois vérités* | | 2: vol2-ch5 n134; vol1-ch4 n15 | Gallica |
| Gonzalo Suárez de Paz, *Praxis ecclesiastica et saecularis* | | 1: vol1-ch3 n154 | Google Books |
| Philipp Melanchthon, *Liber de anima* | an edition with p. 420 | 1: vol1-ch3 n173 | Google Books; MDZ |
| Juan de Mariana, *Historiae de rebus Hispaniae*, lib. XXIV (clean scan) | | 1: vol2-ch4 n44 | Google Books |
| Libert Froidmont (Fromondus), *Vesta, sive Ant-Aristarchus vindex* | Antwerp 1634 | 1: vol1-ch3 n100 | Google Books |

## Tier 3: not found by automatic search; wait for the next API round before looking

The automatic search can miss books with odd catalogue entries. The scheduled runs retry these first; this
list is updated if they stay missing.

Raoul-Rochette, *Discours sur ... l'art du christianisme* (1834; vol1-ch3 n19) · Allemand-Lavigerie,
*Essai historique sur l'école chrétienne d'Édesse* (1850; vol1-ch4 n24) · Martonne, *La piété du moyen âge*
(vol2-ch6 n116) · Bayle, *Nouvelles lettres de l'auteur de la Critique générale* (vol2-ch6 n181) · Littré's
preface to Comte's *Cours*, 2nd ed. 1864 (vol2-ch6 n189) · Thomas Wright, *On the Political Condition of the
English Peasantry* (vol2-ch6 n8) · Warden, *On ... Consular Establishments* (vol2-ch6 n93) · Beza, tr.
Hopkinson, *A Display of Popish Practices, or Patched Pelagianism* (1578; vol1-ch4 n33) · Sessa, *Tractatus de
Judaeis* (vol2-ch6 n67) · Augustine's letters in a pre-Maurist edition (vol1-ch4 n6).

## Exhausted by API hunts (4 Dec 2026)

Two hunts each found nothing in the scan on archive.org (wrong edition, wrong volume, or poor OCR). A better copy, or the right volume, would unlock them; otherwise they need a search by hand.

- vol1-ch1#13 Johann Gottfried Herder, Ideen zur Philosophie der Geschichte der Menschheit
- vol2-ch6#108 August Neander, General History of the Christian Religion and Church
- vol2-ch6#121 Amans-Alexis Monteil, Histoire des Français des divers états
- vol1-ch1#18 Tertullian, De cultu feminarum
- vol1-ch1#90 Michel de Montaigne, Essais, livre III, chap. 11 (Des boiteux)
- vol1-ch2#17 David Friedrich Strauss, Das Leben Jesu, kritisch bearbeitet
- vol1-ch3#39 Natalis Alexander (Noël Alexandre), Historia ecclesiastica Veteris Novique Testamenti
- vol1-ch3#54 Johann Joachim Winckelmann, Geschichte der Kunst des Alterthums
- vol1-ch4#15 Jacques Matter, Histoire des doctrines morales et politiques des trois derni
- vol1-ch4#15 Pierre Bayle, Réponse aux questions d'un provincial
- vol1-ch4#15 Gottfried Wilhelm Leibniz, Discours de la conformité de la foi avec la raison (Essais d
- vol1-ch4#15 Félicité de Lamennais, Essai sur l'indifférence en matière de religion
- vol2-ch4#80 Henry Grattan, The Speeches of the Right Honourable Henry Grattan
- vol2-ch5#1 Karl Otfried Müller, Manuel d'archéologie de l'art (tr. Nicard)
- vol2-ch5#16 Julian the Emperor, Epistulae (Ep. 42, rescript on Christian teachers)
- vol2-ch6#101 Johannes Meursius, De luxu Romanorum (in Graevius, Thesaurus Antiquitatum Roman
- vol2-ch6#102 Arthur Murphy, The Life of David Garrick
- vol2-ch6#12 George Grote, A History of Greece
- vol2-ch6#138 Friedrich Bouterwek, History of Spanish and Portuguese Literature
- vol2-ch6#166 William John Fitzpatrick, The Life, Times, and Correspondence of the Right Rev. Dr. Do
- vol2-ch6#38 Jacques-Bénigne Bossuet, Seconde instruction sur les passages particuliers de la vers
- vol2-ch6#99 Sharon Turner, The History of England during the Middle Ages
- vol1-ch1#31 Gregory of Nazianzus, Oratio IV (Contra Julianum I)
- vol1-ch1#62 Martin Luther, Colloquia mensalia (Tischreden)
- vol1-ch1#95 ?, ? (same as preceding note 94; possibly Garinet, Histoire de
- vol1-ch3#81 Adam Anderson, An Historical and Chronological Deduction of the Origin of C
- vol2-ch4#36 René François Rohrbacher, Histoire universelle de l'Église catholique
- vol2-ch6#181 Philo of Alexandria, De vita contemplativa

- Libanius, Opera, ed. F. Morel, Paris 1627, vol. II (Greek-Latin; Lecky vol2-ch4 n19 "vol. ii. p. 11", De vita sua). Not on archive.org (5 Dec 2026).

- Thomas Wright, A Letter on the Political Condition of the English Peasantry during the Middle Ages (London, 1843) (Lecky vol2-ch6 n8; the theows passage). Not on archive.org (15 Dec 2026).

## Owner uploads

(add archive.org addresses here)

- 1 Dec 2026: Montfaucon, Collectio nova, tomus II = https://archive.org/details/tu-en-hagiois-patros-mon-athanasiou-ta-d (added to the queue; vol1-ch3 n94, 95, 96, 98, 110)
