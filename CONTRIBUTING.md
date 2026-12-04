# Contributing

Thank you for helping keep this course accurate and useful. Three kinds of contribution help most.

## 1. Report a citation error or a claim that does not match its page

Open an issue with the **Report a citation error** form. Give the file, the statement or citation, what the source actually says or shows, and where you checked. Confirmed corrections to citation details go into [`bibliography/errata.md`](bibliography/errata.md); corrections to lessons are logged in the [changelog](CHANGELOG.md).

## 2. Suggest a source

Open an issue with the **Suggest a source** form. Include:

- the full citation, with DOI or a stable link;
- where you checked it (publisher page, repository record or Crossref);
- which bibliography section it belongs in, and one sentence on what it is for;
- whether a free, lawful copy exists, and where.

A source is added only after its details are confirmed at source. The lessons cite a page only from sources the course has read in a lawful copy; other sources are listed and marked as not read. The Applications section will list published Process Tracing evaluations as references only; the course does not score or grade them.

## 3. Propose a change to the content

Open an issue with the **Propose a content change** form first for anything larger than a typo, so the change can be agreed before you write it. Then:

1. Fork the repository and make your change on a new branch.
2. For the bibliography, edit `bibliography/build_bibliography.py` and run `python3 bibliography/build_bibliography.py`. Do not edit the generated files (`annotated-bibliography.md`, `references.bib`, `sources.csv`, `verification-queue.md`) by hand.
3. Open a pull request using the template.

## Response times

Issues and pull requests get a first reply within seven days. A confirmed citation error is corrected within fourteen days of confirmation and logged in the [changelog](CHANGELOG.md). If a week passes without a reply, add a comment to the issue to bring it back to the top. Rights holders: If you hold rights in any quoted material and want it changed, open an issue or write privately to atungyetiresias@yahoo.com. The passage will be shortened, paraphrased or removed within seven days, and the change logged in the changelog.

## Standards every change must meet

- **Verified at source.** No source enters the bibliography on the strength of someone else's reference list.
- **Page-cited.** Any statement about what an author says carries a page number, or a section number for a source whose pages differ from the published version.
- **Read before cited.** A page is cited only from a source read in a lawful copy. A work not read is reported, if at all, through a source that was read, and the text says so.
- **Exact quotations.** A quotation is word for word; otherwise paraphrase without quotation marks.
- **Short quotations only.** Quote only where the exact wording matters, keep it short, put it in quotation marks and give the page. Paraphrase everything else in your own words, not by changing a few words of the original.
- **Numbers computed, not estimated.** Every number in a worked example is computed and checked.
- **Published views reported as published.** Critiques and debates are reported with their sources, without taking a side.
- **Plain writing.** Short, direct sentences.
- **No copies of copyrighted documents.** Never add a PDF, scan or excerpt-length copy of a book, article or report. Link to the publisher, the DOI, or a copy the author or publisher has posted, never to a file-sharing or unofficial copy.
- **Nothing confidential.** No unpublished material shared in confidence, no private correspondence, no evaluation reports that are not public.

## Code of conduct

Everyone taking part is expected to follow the [code of conduct](CODE_OF_CONDUCT.md). Conduct reports go privately to atungyetiresias@yahoo.com.

## Licensing of contributions

By contributing, you agree that written contributions are licensed under [CC BY 4.0](LICENSE) and code under [MIT](LICENSE-CODE), the same as the rest of the repository.
