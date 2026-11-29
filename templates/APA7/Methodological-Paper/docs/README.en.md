# APA 7 Word Template for Methodological Papers

[한국어 안내서](README.ko.md)  |  GyeongCheol Cho · PsycheMatrica Lab · [g.cho@psychematrica.org](mailto:g.cho@psychematrica.org)

This reusable Microsoft Word template is designed for methodological research papers, particularly in quantitative psychology, psychometrics, and related disciplines. It provides predefined APA 7 professional-paper formatting so that researchers can focus on writing rather than repeatedly formatting their manuscripts.

**Template:** [APA7_Methodological_Paper.dotx](../APA7_Methodological_Paper.dotx)

The template includes:

- Times New Roman, 12 pt, double spacing, 1-inch margins, and automatic first-line paragraph indentation.
- APA 7 heading styles (Levels 1–5), reference-list formatting, and professional-paper title page and running head.
- Dedicated styles, sequential numbering, and cross-references for tables, figures, displayed equations, and appendices.
- A default manuscript structure: introduction, Method, Simulation, Illustration, Discussion, References, Appendix A, and Appendix B, with an abstract and keywords preceding the main text.

The section sequence is a convention for methodological papers, not a requirement of APA 7. Adapt the structure and formatting to the target journal's instructions when necessary.

## Installation and use

The following instructions apply to desktop Microsoft Word for Windows. Menu names may differ across versions and interface languages. All figures are original instructional schematics by GyeongCheol Cho. They explain workflows and document structure; they are not Microsoft screenshots or exact interface reproductions.

### 1. Configure the personal templates folder

1. Open Microsoft Word.
2. Go to **File → Options → Save**.
3. Locate **Default personal templates location**.
4. If the field is empty, specify a folder where you want to store your templates. A typical location is:

   ```text
   C:\Users\YourName\Documents\Custom Office Templates
   ```

   Replace `YourName` with your Windows user name. Create the folder in File Explorer if it does not already exist. If your Documents folder is redirected to OneDrive or another location, use the actual full folder path instead. If Word already has a personal templates folder configured, you can keep that location.
5. Click **OK**.

![Choosing the personal templates folder.](images/word-template-location.svg)

*Figure 1. Choosing the personal templates folder. Original schematic.*

### 2. Install the APA 7 template

1. Extract the downloaded ZIP archive.
2. Open the personal templates folder configured in Step 1.
3. Copy `APA7_Methodological_Paper.dotx` into that folder.

You may rename the template to a more descriptive name, such as `APA 7 - Methodological Paper.dotx`. Retain the `.dotx` extension. There is no need to modify Word's default `Normal.dotm` template.

### 3. Create a new manuscript

1. Close and reopen Word if necessary.
2. Go to **File → New**.
3. Select **Personal** (or **Custom**, depending on your Word version).
4. Select the APA 7 methodological paper template to create a new document.
5. Save the new manuscript as a regular Word document (`.docx`).

![A template creates a separate manuscript file.](images/word-new-personal-template.svg)

*Figure 2. A template creates a separate manuscript file. Original schematic.*

The new manuscript inherits the template's styles and sample structure without modifying the original template. You can also create a new document by double-clicking the `.dotx` file in File Explorer; registering the template in Word is optional.

### 4. Modify the template itself

To make a change that should apply to future manuscripts, open the template itself rather than a new document created from it.

1. In Word, go to **File → Open → Browse**.
2. Navigate to the personal templates folder and open the `.dotx` file.
3. Modify the styles or sample content as needed, then save and close the template.

Existing manuscripts are not automatically rewritten when you edit the template.

| File extension | Purpose |
| --- | --- |
| `.dotx` | Reusable Word template without macros |
| `.docx` | Individual Word manuscript created from the template |
| `.dotm` | Word template that can contain VBA macros |

## Writing with the template

Apply the predefined styles using **Home → Styles**, rather than manually formatting each heading or caption. Use `Normal` for body paragraphs and `Reference Entry` for individual references. For APA Level 4 and Level 5 run-in headings, apply the linked heading style to the heading text only, leaving the following paragraph text in the Normal style.

![Styles connect document elements with consistent formatting.](images/word-styles.svg)

*Figure 3. Styles connect document elements with consistent formatting. Original schematic.*

Replace the placeholder content with your own manuscript. The template already includes working examples of five cross-references. These use Word's fields, not manually typed numbers or links. Keep the relevant fields and bookmarks when editing the examples.

### 1. Numbered equations

The example equation is an editable Word equation in a borderless, one-row, two-column table. The left cell contains the equation; the right cell contains its parenthesized number. The layout centers the equation on the text area while aligning its number with the right margin. This is a practical Word layout convention inspired by EquWord, not an APA requirement to use a table.

![The equation number and its in-text reference are fields.](images/equation-example.svg)

*Figure 4. The equation number and its in-text reference are fields. Original schematic.*

![The equation and number occupy separate cells.](images/equation-table-layout.svg)

*Figure 5. The equation and number occupy separate cells. Original schematic.*

To add another equation:

1. Copy the entire equation table and paste it at the desired location. Replace only the mathematical expression; use **Insert → Equation** if you need a new editable equation. Keep the number's `SEQ Equation` field in the right cell. The table's style is `Equation Layout`. For unusually wide equations, adjust the column widths and the left paragraph indentation to suit the equation.
2. Select the new equation's complete parenthesized number (including its parentheses), then choose **Insert → Bookmark**. Give it a unique name without spaces, for example `Eq_Model2`, and click **Add**. Do not reuse an existing bookmark name.
3. In the main text, type `Equation `, then choose **References → Cross-reference** (also available from the Insert tab in some Word versions). Set **Reference type** to **Bookmark**, select **Bookmark text** as the insertion option, and choose the new bookmark. Enable **Insert as hyperlink** if desired, then insert it. The resulting reference will look like `Equation (2)`.

The sample `Equation (1)` in the Method section is already linked to the example number. You do not need to install EquWord or enable macros.

**Optional research tool for the Method section: [EquWord](https://psychematrica.org/software/equword/).** EquWord is a macro-enabled template for desktop Microsoft Word (Windows and Mac). It converts supported LaTeX into editable Word equations and helps maintain consistent mathematical notation, formatting, and equation layout. It is particularly useful when drafting a Method section with many mathematical expressions. Visit the official page for downloads, documentation, and compatibility details. EquWord is optional and is distributed separately from this APA 7 template.

### 2. Tables and figures

The examples use Word's standard `Caption` style for the bold number line and separate `Table Title` and `Figure Title` styles for the italic title on the next line. The captions contain independent `SEQ Table` and `SEQ Figure` fields. Captions and titles appear above their objects.

![A caption number and a separate italic title precede the object.](images/table-figure-example.svg)

*Figure 6. A caption number and a separate italic title precede the object. Original schematic.*

To add a new table or figure:

1. Insert the table or figure and use **References → Insert Caption**. Choose the label **Table** or **Figure** and the position **Above selected item**. Insert only the label and number, such as `Table 2`; do not include the title in this line.
2. Add the title on the next line using `Table Title` or `Figure Title`. Apply the appropriate body or note style as needed. If Word creates the caption immediately adjacent to the object, place the title paragraph between the caption and the object.
3. To refer to the object in the main text, choose **References → Cross-reference**. Select **Table** or **Figure** as the reference type and **Only label and number** as the insertion option. Choose the intended caption and insert the reference. If the caption is not listed, select its label and number, create a uniquely named bookmark, and insert a bookmark-text cross-reference instead.

![Caption insertion workflow.](images/table-caption.svg)

*Figure 7. Caption insertion workflow. Original schematic.*

![Cross-reference choices depend on the target type.](images/cross-reference.svg)

*Figure 8. Cross-reference choices depend on the target type. Original schematic.*

The Simulation section contains linked examples of `Table 1` and `Figure 1`.

### 3. Appendices

The template contains Appendix A and Appendix B after the reference list. Each appendix begins on a new page, with a centered, bold label and a separate centered, bold title. The appendix letters are sequential fields (`SEQ Appendix` with uppercase alphabetic formatting). The `Appendix Label` and `Appendix Title` styles control the two lines.

![Appendix references follow their bookmarked labels.](images/appendix-reference-example.svg)

*Figure 9. Appendix references follow their bookmarked labels. Original schematic.*

![Appendix A label, title, and body.](images/appendix-a-example.svg)

*Figure 10. Appendix A label, title, and body. Original schematic.*

![Appendix B continues the sequence on a new page.](images/appendix-b-example.svg)

*Figure 11. Appendix B continues the sequence on a new page. Original schematic.*

To add an appendix, copy the label and title paragraphs, replace the title, and create a new, uniquely named bookmark around the label (for example, `Appendix_C`). Insert its reference using **References → Cross-reference → Bookmark → Bookmark text**, as for equations. If you retain only one appendix, APA uses the unlettered label `Appendix`; modify its label and cross-references accordingly. If you add tables, figures, or equations within an appendix, adapt their numbering to the applicable APA and journal requirements (e.g., Table A1).

### 4. Refresh all numbering and cross-references

After inserting, moving, or deleting a numbered item, click in a main-text paragraph and press `Ctrl+A`, followed by `F9` (or `Fn+F9` on some keyboards). Repeat the update if a cross-reference precedes its target. If a number in an equation table remains stale, select that table and update its fields separately, then update the main document again. Use `Alt+F9` to toggle field codes and displayed results. A cross-reference can also be refreshed by right-clicking it and choosing **Update Field**.

The example fields remain editable and are designed to update on demand; they are not macros or live calculations. Copying an item does not automatically create a new cross-reference target. Create unique bookmarks for new equations and appendices, and new cross-references for any copied objects. If you delete an example, also remove or replace its in-text reference. Before submission, confirm that the displayed numbers match their targets and that there are no missing-bookmark errors.

The template controls document formatting; it does not generate or validate APA citations, reference content, or journal-specific requirements.

## Troubleshooting

If the template does not appear under **File → New**:

- Check that the `.dotx` file has been extracted from the ZIP and copied into the exact folder specified under **Default personal templates location**.
- Make sure the file is a `.dotx` template rather than a `.docx` document, and restart Word.
- If Word's template gallery is unavailable, double-click the `.dotx` file in File Explorer to create a new manuscript directly.

The setup procedure described here is for Word on Windows; Word for Mac and Word for the web have different template workflows.

## Implementation and resources

This release was independently implemented in a newly constructed Word package using public APA Style guidance. It does not distribute the Bow Valley College source file or Microsoft screenshots. It is not an official APA or Microsoft product.

- [APA Style: Paper Format](https://apastyle.apa.org/style-grammar-guidelines/paper-format)
- [APA Style: Headings](https://apastyle.apa.org/style-grammar-guidelines/paper-format/headings)
- [APA Style: Tables and Figures](https://apastyle.apa.org/style-grammar-guidelines/tables-figures)
- [Microsoft Support: Where are my custom templates?](https://support.microsoft.com/en-us/office/foundations-experiences/where-are-my-custom-templates)
- [Microsoft Support: Save a Word document as a template](https://support.microsoft.com/en-us/word/save-a-word-document-as-a-template)

- [Microsoft Support: Add, format, or delete captions in Word](https://support.microsoft.com/en-gb/word/add-format-or-delete-captions-in-word)
- [Microsoft Support: Create a cross-reference](https://support.microsoft.com/en-us/word/create-a-cross-reference)
- [Microsoft Support: Update fields](https://support.microsoft.com/en-us/word/update-fields)

## License and use

No citation or acknowledgment is required merely for using these templates to prepare a manuscript.

The templates, original guide text, and original instructional diagrams are licensed under [CC BY-NC-SA 4.0](../../../../LICENSE.txt). When redistributing these materials or adaptations, retain the required attribution, identify changes, observe the noncommercial condition, and share adaptations under the same license. Using the template does not itself place your original manuscript under this license. Persistent identifiers and bibliographic metadata support archiving and version identification.

## AI-use disclosure

OpenAI’s ChatGPT was used to assist with implementing the Word template, drafting and translating the user guides, and preparing and checking the distribution files. GyeongCheol Cho directed the project and is responsible for its contents.
