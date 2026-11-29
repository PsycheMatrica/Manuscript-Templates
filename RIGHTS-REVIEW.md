# Rights review for v1.0.0

Review date: November 29, 2026. Scope: the release tree and distribution ZIP for Manuscript Templates v1.0.0.

## Source packages reviewed

The latest two ZIPs were downloaded from the originating APA7 template conversation and inspected locally:

| Input | SHA256 |
| --- | --- |
| Manuscript_Templates_Source_Review.zip | 86cb04d80b9088ff513d0c57a8ad3c5a37d6d1fe9a772c806cb243ccc0c18212 |
| APA7_Methodological_Paper.zip candidate | 8145604b4085f7f573b5680bddbd783d6892d57fed5a0f090209abea90603fc6 |

These historical candidates are not the published release. The unreviewed packages and screenshots remain outside the public repository.

## Bow Valley College template

The inspected Bow Valley College pages explain how to download and use the College's template but did not establish permission to redistribute the adaptation. No permission from the College is claimed.

The release replaces the previous Word package with an independent implementation. `build_template.py` creates document, style, field, bookmark, header, settings, relationship, and metadata parts without reading the College's template or candidate Word file. Sample prose and model content were newly written. Functional requirements from the source review—styles, section structure, sequence fields, and cross-references—were retained as a specification. Public APA Style guidance informed formatting; no APA sample paper or proprietary template file is bundled.

## Microsoft screenshots

Microsoft's published screenshot conditions restrict alteration and use of portions. The candidate guides contained cropped and redacted screenshots, so none are included. All eleven figures were replaced with original instructional SVG schematics, labeled as schematics rather than Microsoft Word screenshots. Microsoft icons, logos, interface artwork, and font files are not distributed.

## License and review outcome

The replacement template, original guide text, original diagrams, and build sources are distributed under CC BY-NC-SA 4.0. Linked third-party resources retain their own rights. Application names identify compatibility and do not imply endorsement.

No citation or acknowledgment is required merely for using these templates to prepare a manuscript. Attribution and other license conditions continue to apply to redistribution of licensed materials or adaptations. The license does not claim the researcher's independent manuscript.

The replacement approach removes the identified source-template and screenshot reuse dependencies. This is a documented project review, not a claim that either third party granted permission. The template was checked structurally, opened in desktop Microsoft Word, its fields updated, and all seven rendered pages inspected. All eight pages of each English and Korean PDF guide were also rendered and visually reviewed. See `validation.json` and the template's `THIRD_PARTY_NOTICES.txt`.

## Sources consulted

- https://bowvalleycollege.libguides.com/apa7/formatting
- https://bowvalleycollege.libanswers.com/faq/202831
- https://www.microsoft.com/en-us/legal/intellectualproperty/copyright/permissions
- https://apastyle.apa.org/style-grammar-guidelines/paper-format
- https://apastyle.apa.org/style-grammar-guidelines/paper-format/headings
- https://apastyle.apa.org/style-grammar-guidelines/tables-figures
