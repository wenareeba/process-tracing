# SPDX-License-Identifier: MIT
"""Build the Process Tracing bibliography from one data table.

Edit SOURCES below, then run:
    python3 bibliography/build_bibliography.py
It writes sources.csv, references.bib, annotated-bibliography.md and verification-queue.md so they never drift apart.

Status codes:
  V  verified: title, authors, year, container, volume, issue, pages and DOI confirmed on the Crossref record,
     the publisher or repository page, or in the document itself, December 2026. Only V sources are published.
  L  listed but not yet confirmed at source. Held back in verification-queue.md until confirmed; change to V
     and rebuild.

Authors are stored with initials only, so no unconfirmed first name is ever published.
Notes make a claim about a source's content only where the course has read a lawful copy of it, and then give
the page. Other notes say what the source is for and that the course has not read it.
"""
import csv
import os

HERE = os.path.dirname(os.path.abspath(__file__))

NOT_READ = "Not read for this course: no lawful copy was available to it."

# key, bibtype, authors (BibTeX "and" form), year, title, container, volume, issue, pages, doi, url, status, section, note
SOURCES = [
    # 1. Foundations in political science
    ('collier2011', 'article', 'Collier, D.', '2011', 'Understanding process tracing', 'PS: Political Science and Politics', '44', '4', '823--830', '10.1017/S1049096511001429', '', 'V', '1',
     'Offers a framework for understanding, applying and teaching process tracing, as its abstract states. An author copy with a 2019 addendum is posted on the University of California eScholarship site. ' + NOT_READ),
    ('bennettcheckel2015', 'book', 'Bennett, A. and Checkel, J. T.', '2015', 'Process tracing: From metaphor to analytic tool', 'Cambridge University Press, Cambridge. Strategies for Social Inquiry series. Edited volume', '', '', '', '10.1017/CBO9781139858472', '', 'V', '1',
     'The edited volume whose definition of process tracing and ten best practices Bennett (2022) quotes (p. 199) and restates (pp. 201 to 202). Copyright 2015; see errata. ' + NOT_READ),
    ('beachpedersen2019', 'book', 'Beach, D. and Pedersen, R. B.', '2019', 'Process-tracing methods: Foundations and guidelines', 'University of Michigan Press, Ann Arbor. Second edition', '', '', '', '10.3998/mpub.10072208', '', 'V', '1',
     'A book-length guide to process tracing as a method for studying causal mechanisms, as the publisher describes it. Revised from the 2013 first edition. Page numbers differ between editions; see errata. ' + NOT_READ),
    # 2. Tests, rival explanations and Bayesian reasoning
    ('mahoney2012', 'article', 'Mahoney, J.', '2012', 'The logic of process tracing tests in the social sciences', 'Sociological Methods and Research', '41', '4', '570--597', '10.1177/0049124112437709', '', 'V', '2',
     'Uses ideas about necessary and sufficient conditions to judge how strong each process tracing test is, as its abstract states. ' + NOT_READ),
    ('zaks2017', 'article', 'Zaks, S.', '2017', 'Relationships among rivals (RAR): A framework for analyzing contending hypotheses in process tracing', 'Political Analysis', '25', '3', '344--362', '10.1017/pan.2017.12', '', 'V', '2',
     'Argues that rival hypotheses are not always mutually exclusive and sets out other ways they can relate, as its abstract states. ' + NOT_READ),
    ('fairfieldcharman2017', 'article', 'Fairfield, T. and Charman, A. E.', '2017', 'Explicit Bayesian analysis for process tracing: Guidelines, opportunities, and caveats', 'Political Analysis', '25', '3', '363--380', '10.1017/pan.2017.14', '', 'V', '2',
     'Step-by-step guidelines for explicit Bayesian process tracing, summed up in its Table 3, with an empirical example and the limits of assigning numbers. The course reads the free accepted manuscript on LSE Research Online and cites it by section, because its pages differ from the journal\'s; see errata.'),
    ('humphreysjacobs2015', 'article', 'Humphreys, M. and Jacobs, A. M.', '2015', 'Mixing methods: A Bayesian approach', 'American Political Science Review', '109', '4', '653--673', '10.1017/S0003055415000453', '', 'V', '2',
     'Further reading on a Bayesian approach to mixing methods, as its title indicates. ' + NOT_READ),
    ('fairfieldcharman2022', 'book', 'Fairfield, T. and Charman, A. E.', '2022', 'Social inquiry and Bayesian inference: Rethinking qualitative research', 'Cambridge University Press, Cambridge. Strategies for Social Inquiry series', '', '', '', '10.1017/9781108377522', '', 'V', '2',
     'The authors\' book-length treatment of Bayesian reasoning for qualitative research. Further reading. ' + NOT_READ),
    # 3. Process Tracing in evaluation
    ('puntonwelle2015', 'techreport', 'Punton, M. and Welle, K.', '2015', 'Straws-in-the-wind, hoops and smoking guns: What can process tracing offer to impact evaluation?', 'Institute of Development Studies, Brighton. CDI Practice Paper 10, April 2015', '', '', '', '', 'https://opendocs.ids.ac.uk/opendocs/handle/20.500.12413/5997', 'V', '3',
     'Start here. An eight-page introduction for evaluators. It draws on two early applications, Oxfam GB\'s contribution to universal health care in Ghana and the Hunger and Nutrition Commitment Index in Tanzania (p. 1), and sets out the four tests with a worked example (p. 3). Open access.'),
    ('puntonwelle2015annex', 'techreport', 'Punton, M. and Welle, K.', '2015', 'Applying process tracing in five steps', 'Institute of Development Studies, Brighton. CDI Practice Paper 10 Annex, April 2015', '', '', '', '', 'https://opendocs.ids.ac.uk/opendocs/handle/20.500.12413/5997', 'V', '3',
     'The companion annex. Adapts the main steps from the 2013 edition of Beach and Pedersen (p. 1) and sets them out as five steps, from developing a hypothesised causal mechanism to drawing conclusions (pp. 4 to 7). Open access.'),
    ('bennett2022', 'incollection', 'Bennett, A.', '2022', 'Process tracing for program evaluation', 'The case for case studies: Methods and applications in international development (J. Widner, M. Woolcock and D. Ortega Nieto, Eds.), Cambridge University Press', '', '', '195--218', '10.1017/9781108688253.010', '', 'V', '3',
     'A chapter on process tracing for evaluators: a definition (p. 199), ten best practices (p. 202), a standard list of confounding explanations for programme outcomes (p. 203) and the basics of Bayesian reasoning, including why the likelihood ratio is what matters (p. 213). Free on Cambridge Core.'),
    ('befanistedmanbryce2017', 'article', 'Befani, B. and Stedman-Bryce, G.', '2017', 'Process tracing and Bayesian updating for impact evaluation', 'Evaluation', '23', '1', '42--60', '10.1177/1356389016654584', '', 'V', '3',
     'Introduces Contribution Tracing, an approach inspired by process tracing and Bayesian updating, demonstrated on an impact evaluation of the Universal Health Care campaign in Ghana, as its abstract states. Online July 2016; see errata. ' + NOT_READ),
    ('befani2020a', 'article', 'Befani, B.', '2020', 'Quality of quality: A diagnostic approach to qualitative evaluation', 'Evaluation', '26', '3', '333--349', '10.1177/1356389019898223', '', 'V', '3',
     'Argues for a diagnostic, formally Bayesian approach to qualitative evaluation and links it to process tracing, as its abstract states. ' + NOT_READ),
    ('befani2020b', 'article', 'Befani, B.', '2020', 'Diagnostic evaluation and Bayesian updating: Practical solutions to common problems', 'Evaluation', '26', '4', '499--515', '10.1177/1356389020958213', '', 'V', '3',
     'Practical problems in applying Bayesian updating in theory-based evaluation, set out over three iterative steps, including the ways evaluators fall victim to confirmation bias and conservatism (p. 499). Open access on UEA ePrints under CC BY-NC.'),
    ('wautersbeach2018', 'article', 'Wauters, B. and Beach, D.', '2018', 'Process tracing and congruence analysis to support theory-based impact evaluation', 'Evaluation', '24', '3', '284--305', '10.1177/1356389018786081', '', 'V', '3',
     'On process tracing and congruence analysis in theory-based impact evaluation, as its title indicates. ' + NOT_READ),
    ('schmittbeach2015', 'article', 'Schmitt, J. and Beach, D.', '2015', 'The contribution of process tracing to theory-based evaluations of complex aid instruments', 'Evaluation', '21', '4', '429--447', '10.1177/1356389015607739', '', 'V', '3',
     'On what process tracing contributes to theory-based evaluation of complex aid instruments, as its title indicates. ' + NOT_READ),
    ('befani2021', 'techreport', 'Befani, B.', '2021', 'Credible explanations of development outcomes: Improving quality and rigour with Bayesian theory-based evaluation', 'Expert Group for Aid Studies (EBA), Stockholm. Report 2021:03', '', '', '', '', 'https://eba.se/wp-content/uploads/2021/10/EBA-report-2021_03_webb_tillganp.pdf', 'V', '3',
     'On Bayesian theory-based evaluation of development outcomes, as its title indicates. Free from EBA. ' + NOT_READ),
    # 5. Critiques and debate
    ('zaks2021', 'article', 'Zaks, S.', '2021', 'Updating Bayesian(s): A critical evaluation of Bayesian process tracing', 'Political Analysis', '29', '1', '58--74', '10.1017/pan.2020.10', '', 'V', '5',
     'Evaluates the promises, trade-offs and limitations of Bayesian process tracing, as its abstract states. Online May 2020; see errata. ' + NOT_READ),
    # 6. Related approaches
    ('befanimayne2014', 'article', 'Befani, B. and Mayne, J.', '2014', 'Process tracing and contribution analysis: A combined approach to generative causal inference for impact evaluation', 'IDS Bulletin', '45', '6', '17--36', '10.1111/1759-5436.12110', '', 'V', '6',
     'Combines process tracing with contribution analysis and tests the combination on a teaching programme for girls, as its abstract states. The bridge between this course and the Contribution Analysis course. Free in the IDS Bulletin archive. ' + NOT_READ),
    ('mayne2019', 'article', 'Mayne, J.', '2019', 'Revisiting contribution analysis', 'Canadian Journal of Program Evaluation', '34', '2', '171--191', '10.3138/cjpe.68004', '', 'V', '6',
     'On Contribution Analysis, the method taught in the companion course. ' + NOT_READ),
    ('wilsongrau2019', 'book', 'Wilson-Grau, R.', '2019', 'Outcome harvesting: Principles, steps, and evaluation applications', 'Information Age Publishing, Charlotte, NC. Evaluation and Society series', '', '', '', '10.1108/978-1-64113-394-4', '', 'V', '6',
     'On Outcome Harvesting, the method taught in the companion course. Copyright 2019; see errata. ' + NOT_READ),
    # Queue
    ('iied2017', 'techreport', 'IIED', '2017', 'Process tracing with Bayesian updating', 'International Institute for Environment and Development, London. Better Evidence in Action series, March 2017', '', '', '', '', 'https://pubs.iied.org/17402IIED', 'L', '3',
     'A short practice note on process tracing with Bayesian updating.'),
    ('ieg2020', 'book', 'World Bank Independent Evaluation Group', '', 'Process-tracing methods in program evaluation', 'World Bank, Washington, DC', '', '', '', '10.1596/ieg200978', '', 'L', '3',
     'A methods note from the World Bank Independent Evaluation Group.'),
    ('georgebennett2005', 'book', 'George, A. L. and Bennett, A.', '2005', 'Case studies and theory development in the social sciences', 'MIT Press, Cambridge, MA', '', '', '', '', '', 'L', '1',
     'A text on case study methods that includes a treatment of process tracing.'),
]

# What each queued source still needs before it can be published.
NEEDED = {
    'iied2017': 'Authors, and the full record on the IIED publications page',
    'ieg2020': 'Authors, year and series from the Crossref record or the World Bank page',
    'georgebennett2005': 'Publisher record for title, year and place',
}

SECTIONS = {
    "1": ("Foundations in political science", "Where process tracing was developed as a method. Only Collier (2011) has a free copy, posted by its author."),
    "2": ("Tests, rival explanations and Bayesian reasoning", "How evidence is weighed, how rival explanations relate, and how Bayesian updating works."),
    "3": ("Process Tracing in evaluation", "Guides and arguments written for evaluators. Most of the course's page citations come from here."),
    "4": ("Applications", "Published process tracing evaluations. None listed yet; suggestions are welcome through the issue form."),
    "5": ("Critiques and debate", "Published criticism of the method. A small literature so far."),
    "6": ("Related approaches", "Contribution Analysis and Outcome Harvesting, the methods in the two companion courses."),
}

FIELDS = ["key", "bibtype", "authors", "year", "title", "container", "volume", "issue", "pages", "doi", "url", "status", "section", "note"]


def apa_authors(a):
    names = [n.strip() for n in a.split(" and ")]
    out = []
    for n in names:
        if "," in n:
            last, first = [x.strip() for x in n.split(",", 1)]
            initials = " ".join(p[0] + "." for p in first.replace("-", " ").replace(".", " ").split() if p[0].isalpha())
            out.append(f"{last}, {initials}")
        else:
            out.append(n)
    if len(out) == 1:
        return out[0]
    return ", ".join(out[:-1]) + ", and " + out[-1]


def end(t):
    return t if t.endswith(("?", "!", ".")) else t + "."


def apa(r):
    year = r.get("yeardisp", r["year"]) or "n.d."
    s = f"{apa_authors(r['authors'])} ({year}). "
    if r["bibtype"] == "article":
        s += f"{end(r['title'])} *{r['container']}*"
        if r["volume"]:
            s += f", {r['volume']}"
        if r["issue"]:
            s += f"({r['issue']})"
        if r["pages"]:
            s += f", {r['pages'].replace('--', ' to ')}"
        s += "."
    elif r["bibtype"] == "incollection":
        s += f"{end(r['title'])} In *{r['container']}*"
        if r["pages"]:
            s += f" (pp. {r['pages'].replace('--', ' to ')})"
        s += "."
    else:
        s += f"*{r['title']}*{'' if r['title'].endswith(('?', '!')) else '.'} {r['container']}."
    if r["doi"]:
        s += f" https://doi.org/{r['doi']}"
    elif r["url"]:
        s += f" {r['url']}"
    return s


def bib(r):
    f = [f"  author = {{{r['authors']}}}", f"  title = {{{r['title']}}}", f"  year = {{{r['year']}}}"]
    t = r["bibtype"]
    field = {"article": "journal", "book": "publisher", "incollection": "booktitle"}.get(t, "institution" if t == "techreport" else "howpublished")
    f.append(f"  {field} = {{{r['container']}}}")
    for k, name in (("volume", "volume"), ("issue", "number"), ("pages", "pages"), ("doi", "doi"), ("url", "url")):
        if r[k]:
            f.append(f"  {name} = {{{r[k]}}}")
    return f"@{t}{{{r['key']},\n" + ",\n".join(f) + "\n}\n"


def main():
    rows = [dict(zip(FIELDS, s)) for s in SOURCES]
    from collections import defaultdict
    groups = defaultdict(list)
    for r in rows:
        if r["status"] == "V":
            groups[(r["authors"], r["year"])].append(r)
    for g in groups.values():
        if len(g) > 1:
            for i, r in enumerate(g):
                r["yeardisp"] = r["year"] + "abcdefgh"[i]
    keys = [r["key"] for r in rows]
    assert len(keys) == len(set(keys)), "duplicate keys"
    assert all(r["section"] in SECTIONS for r in rows), "unknown section"
    assert set(NEEDED) == {r["key"] for r in rows if r["status"] != "V"}, "every queued source needs a NEEDED entry"
    with open(os.path.join(HERE, "sources.csv"), "w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=FIELDS, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)
    queue = [r for r in rows if r["status"] != "V"]
    rows = [r for r in rows if r["status"] == "V"]
    with open(os.path.join(HERE, "references.bib"), "w", encoding="utf-8") as fh:
        fh.write("% Process Tracing bibliography: verified sources only.\n% Generated by build_bibliography.py; edit the script, not this file.\n\n")
        fh.write("\n".join(bib(r) for r in rows))
    v = len(rows)
    md = ["# Annotated bibliography", "",
          f"{v} sources on Process Tracing, grouped by use. Every one was verified at source in December 2026: the title, authors, year, journal or publisher, volume, issue, pages and DOI were confirmed on the Crossref record, the publisher or repository page, or in the document itself. Notes that give a page come from a lawful copy the course has read. Notes on sources the course has not read draw only on the source's abstract, title or publisher description, and say so. Sources not yet verified are held back in the [verification queue](verification-queue.md).", "",
          "Generated from `build_bibliography.py`, which also writes `references.bib` (BibTeX) and `sources.csv`. Citation details that differ between sources are in [`errata.md`](errata.md).", "",
          "## Where to start", "",
          "1. Punton and Welle (2015a), *Straws-in-the-wind, hoops and smoking guns*. Eight pages for evaluators. Free.",
          "2. Punton and Welle (2015b), *Applying process tracing in five steps*. The companion annex. Free.",
          "3. Bennett (2022), \"Process tracing for program evaluation\". One chapter covering the method, best practices and Bayesian reasoning. Free.",
          "4. Befani (2020b), \"Diagnostic evaluation and Bayesian updating\". Practical problems and how to handle them. Free.",
          "5. Fairfield and Charman (2017), \"Explicit Bayesian analysis for process tracing\". Guidelines for doing it formally. Accepted manuscript free.", ""]
    for sec, (title, blurb) in SECTIONS.items():
        md += [f"## {sec}. {title}", "", blurb, ""]
        for r in [r for r in rows if r["section"] == sec]:
            md.append(f"- {apa(r)}  ")
            md.append(f"  {r['note']}")
        md.append("")
    with open(os.path.join(HERE, "annotated-bibliography.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(md))
    q = ["# Verification queue", "",
         "Sources found in published listings but not yet confirmed at source. They are **not** in the bibliography or `references.bib` until confirmed.", "",
         "To clear one: confirm the citation details on the Crossref record, the publisher or repository page, or in the document, set its status to `V` in `build_bibliography.py`, remove its line from `NEEDED`, and rerun the script.", "",
         "| Source | Note | Still needed |", "|---|---|---|"]
    for r in queue:
        q.append(f"| {apa(r)} | {r['note']} | {NEEDED[r['key']]} |")
    with open(os.path.join(HERE, "verification-queue.md"), "w", encoding="utf-8") as fh:
        fh.write("\n".join(q) + "\n")
    print(f"{v} published, {len(queue)} queued")


if __name__ == "__main__":
    main()
