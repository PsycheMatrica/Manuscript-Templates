# Release workflow

Use this single public repository for version-controlled development materials and distribution. A separate private development repository is not required. GitHub Releases provides downloadable packages, and the lab website points users to the latest release.

Do not commit unreviewed third-party content, sensitive screenshots, private manuscript drafts, or other non-public material to this repository (including working branches). Keep such materials locally until they are cleared.

## Repository layout

For each template, maintain its rights-cleared editable Word file and guide sources together. The source layout for the initial template is:

```text
templates/
└── APA7/
    └── Methodological-Paper/
        ├── README.md
        ├── APA7_Methodological_Paper.dotx
        └── docs/
            ├── README.en.md
            ├── README.ko.md
            └── images/
```

The Markdown guides and their images are the documentation source of truth. Generate English and Korean PDFs from them for distribution. PDFs may be included in the repository when useful for direct reading, but the editable sources remain authoritative. Keep any local developer backup ZIP out of the release assets; the repository itself preserves the reviewed development files.

## Citation policy in release materials

No citation or acknowledgment is required merely for using these templates to prepare a manuscript. The license’s attribution requirements apply when sharing the licensed template or other licensed project materials, including adaptations, not simply when using a template to prepare an original manuscript.

Use this policy consistently in both English and Korean Markdown/PDF guides, GitHub Release notes, the website, and any editable Zenodo description. Korean wording: 이 템플릿을 이용하여 논문을 작성하는 것만으로는 인용이나 감사의 글을 작성할 의무가 없습니다. 다만 라이선스가 적용되는 템플릿 또는 수정본 자체를 공유할 때에는 해당 라이선스의 저작자 표시 등 이용 조건을 준수해야 합니다.

## Publishing a release

1. Complete [RIGHTS-REVIEW.md](RIGHTS-REVIEW.md) and approve the exact source and distribution files.
2. Commit the reviewed Word template, English/Korean Markdown guides, rights-cleared images, and any necessary third-party notices under the appropriate template directory.
3. The owner reports that this repository is already enabled in [Zenodo's GitHub integration](https://zenodo.org/account/settings/vcs/github/). Verify that existing integration when account access is available; do not enable any other repository. Maintain the archival metadata and CC BY-NC-SA 4.0 license in .zenodo.json and CITATION.cff. When both files exist, Zenodo uses .zenodo.json. Generate the two PDF guides. Confirm version and archival metadata, apply CC BY-NC-SA 4.0 only to rights-cleared original project material, and include LICENSE.txt and any required third-party notices in the distribution ZIP. Verify the Word template, PDF guides, links, and archive contents.
4. Update the changelog and archival metadata. Publish the first GitHub release with tag `v1.0.0` and attach the distribution ZIP under the stable asset filename `APA7_Methodological_Paper.zip`. The ZIP should contain the Word template, the two PDF guides, the license, and any necessary third-party notices. Do not attach the developer source ZIP. For future templates use distinct stable filenames; include all currently supported templates with each collection-wide release so latest-release asset links continue to work.
5. Verify that the public release's stable latest-release download URL retrieves a valid ZIP named `APA7_Methodological_Paper.zip`, and compare its contents or checksum with the reviewed package. Complete the Zenodo verification in Step 6 before adding a DOI or setting `download_pending=false` in `PsycheMatrica/LabPage/content/software/manuscript-templates.json`. Keep the DOI empty and downloads pending until both checks pass. Then update the website record and verify its build and live page.
6. Verify the automatic Zenodo archive of the tagged release, its creator, license, version, archived files, and both the all-version Concept DOI and version-specific DOI. Zenodo's GitHub integration archives the tagged repository; do not assume separate release assets are included. If the distribution ZIP is not archived and it is needed for preservation, include the reviewed ZIP or its contents in the tagged source tree before release. Record the verified Concept DOI and version-specific DOI in the project documentation and archival metadata, and use the verified Concept DOI for the website. Describe these identifiers as preservation and version-identification metadata, without recommending citation. Never guess identifiers.

## Scholarly archiving

Zenodo is part of the planned release workflow. Keep the existing integration for this repository enabled for subsequent releases. See the [official integration guide](https://help.zenodo.org/docs/github/enable-repository/) and [release archiving guide](https://help.zenodo.org/docs/github/archive-software/github-upload/).

Proposed first release asset URL (will work only after a matching public release is published):

https://github.com/PsycheMatrica/Manuscript-Templates/releases/latest/download/APA7_Methodological_Paper.zip
