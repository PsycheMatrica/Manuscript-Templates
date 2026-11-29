# Manuscript Templates

Manuscript Templates is a collection of Microsoft Word templates developed by PsycheMatrica Lab to streamline academic manuscript preparation. The templates provide predefined document structures, formatting styles, automated numbering, and cross-referencing features. The collection begins with APA 7 for methodological research and can expand to other publication guidelines and journal-specific requirements.

**Author:** GyeongCheol Cho  
**Organization:** PsycheMatrica Lab  
**Contact:** [g.cho@psychematrica.org](mailto:g.cho@psychematrica.org)  
**Project website:** [PsycheMatrica Lab — Manuscript Templates](https://psychematrica.org/software/manuscript-templates/)

## Citation policy

**No citation or acknowledgment is required merely for using these templates to prepare a manuscript.** The license’s attribution requirements apply when sharing the licensed template or other licensed project materials, including adaptations, not simply when using a template to prepare an original manuscript.

## Templates

### APA 7 — Methodological Paper

A macro-free Microsoft Word template (.dotx) tailored to methodological research, with Method, Simulation, Illustration, and Discussion sections. It includes APA 7 styles, numbered equations, tables, figures and appendices, and in-text cross-references. The illustrated English and Korean guides cover desktop Word for Windows. Always adapt the manuscript to the target journal's instructions.

**Version:** v1.0.0. [Download the latest package](https://github.com/PsycheMatrica/Manuscript-Templates/releases/latest/download/APA7_Methodological_Paper.zip) or browse the [release history](https://github.com/PsycheMatrica/Manuscript-Templates/releases). The package contains the macro-free Word template, English and Korean PDF guides, license, and rights notice.

[Template and guides](templates/APA7/Methodological-Paper/README.md) · [English guide](templates/APA7/Methodological-Paper/docs/README.en.md) · [한국어 안내서](templates/APA7/Methodological-Paper/docs/README.ko.md)

## Complementary tool

[EquWord](https://psychematrica.org/software/equword/) assists with mathematical equation conversion and formatting in Microsoft Word. It is a separate, optional tool, not a dependency.

## AI-use disclosure

OpenAI’s ChatGPT was used to assist with implementing the Word template, drafting and translating the user guides, and preparing and checking the distribution files. GyeongCheol Cho directed the project and is responsible for its contents.

## Acknowledgment and rights

The v1.0.0 template is independently implemented in a newly constructed OOXML package using public APA Style guidance. Earlier working versions referred to the Bow Valley College formatting resource; the College's template file and content are not distributed. The guides use eleven original instructional schematics in place of Microsoft screenshots. See [RIGHTS-REVIEW.md](RIGHTS-REVIEW.md) for provenance and scope. This project is not affiliated with or endorsed by the American Psychological Association or Microsoft.

## License

Original project materials for which the author holds the necessary rights are licensed under [CC BY-NC-SA 4.0](https://creativecommons.org/licenses/by-nc-sa/4.0/) (Attribution–NonCommercial–ShareAlike), consistent with EquWord. See [LICENSE.txt](LICENSE.txt) for the scope and full legal text. Third-party material is excluded unless separately licensed. Using a template does not by itself subject a researcher's original manuscript to this license.

## Version and archiving

This public repository is the single source of truth for development and distribution. It maintains the editable template, Markdown guides, original SVG illustrations, PDF guides, and build sources. The reviewed ZIP is also stored under `dist/` so it is included in the tagged source archive preserved by Zenodo. GitHub Releases provides the primary ready-to-use download.

Bibliographic metadata and persistent identifiers are provided for version identification and long-term preservation. Zenodo has preserved the v1.0.0 tagged repository, including the exact distribution ZIP. All versions: [10.5281/zenodo.24665216](https://doi.org/10.5281/zenodo.24665216). Version 1.0.0: [10.5281/zenodo.24665217](https://doi.org/10.5281/zenodo.24665217). The GitHub release remains the primary download source. See [archive verification](ARCHIVING.md). See [CHANGELOG.md](CHANGELOG.md) for changes and [RELEASING.md](RELEASING.md) for the release workflow.

## Rebuilding

`build_template.py` constructs the Word package without reading an existing template (Python 3 with lxml). `build_guides.cjs` prints the Markdown and SVG guide sources to PDF (Node.js with marked and Playwright Chromium). PDF generation also requires fonts covering Korean, such as Malgun Gothic on Windows. The committed guides were rendered and visually checked on Windows. The template was opened in desktop Microsoft Word, its fields updated, and its PDF output inspected. See [validation.json](validation.json).
