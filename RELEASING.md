# Release workflow

Use this single public repository for version-controlled development materials and distribution. A separate private development repository is not required. GitHub Releases provides downloadable packages, and the lab website points users to the latest release.

Do not commit unreviewed third-party content, sensitive screenshots, private manuscript drafts, or other non-public material to this repository (including working branches). Keep such materials locally until they are cleared.

## Repository layout

For each template, maintain its rights-cleared editable Word file and guide sources together. The planned layout for the initial template is:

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

## Publishing a release

1. Complete [RIGHTS-REVIEW.md](RIGHTS-REVIEW.md) and approve the exact source and distribution files.
2. Commit the reviewed Word template, English/Korean Markdown guides, rights-cleared images, and any necessary third-party notices under the appropriate template directory.
3. Generate the two PDF guides. Confirm version and citation metadata, apply CC BY-NC-SA 4.0 only to rights-cleared original project material, and include LICENSE.txt and any required third-party notices in the distribution ZIP. Verify the Word template, PDF guides, links, and archive contents.
4. Update the changelog and citation metadata. Publish the first GitHub release with tag `v1.0.0` and attach the distribution ZIP under the stable asset filename `APA7_Methodological_Paper.zip`. The ZIP should contain the Word template, the two PDF guides, the license, and any necessary third-party notices. Do not attach the developer source ZIP. For future templates use distinct stable filenames; include all currently supported templates with each collection-wide release so latest-release asset links continue to work.
5. Verify the public release and download; update the Manuscript Templates record in `PsycheMatrica/LabPage` with the stable download URL, release links, and version-specific citation information. A GitHub release URL is sufficient; no DOI is required.

## Optional scholarly archiving

Zenodo registration is deferred. It is not a prerequisite for a GitHub release or website distribution. Reconsider it if long-term scholarly preservation or DOI-based citation becomes useful. If a DOI is issued in the future, verify the archived files and record the actual identifiers.

Proposed first release asset URL (will work only after a matching public release is published):

https://github.com/PsycheMatrica/Manuscript-Templates/releases/latest/download/APA7_Methodological_Paper.zip
