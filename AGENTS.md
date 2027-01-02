# Beadles Family Atlas

## One permanent site

- Treat [jackbeadles/Beadles-Family-Atlas](https://github.com/jackbeadles/Beadles-Family-Atlas) and its latest `main` as the source of truth for the website. Check the remote URL, fetch, inspect the branch tip and working tree, and read any narrower instructions before editing. Preserve unrelated local edits.
- Start incremental work on a feature branch based on the latest `origin/main`. Compare older exports or prototypes against the repository before carrying forward specific missing work. Never replace newer files with an old standalone build. Avoid unrelated rewrites or reformatting of large embedded data.
- Keep root `index.html` as the entry point for the free, publicly viewable, read-only GitHub Pages site. Support project subpaths, desktop and mobile. Keep assets static, preserve existing offline behavior and avoid paid services, unnecessary dependencies, tracking or public edit tools.
- Preserve existing research, verified information, citations, relationships, photographs, record images, attribution, design and functionality unless the owner requests changes. Keep private originals outside this public repository. Public changes must respect the privacy rules below.

## Public and private information

- Before staging anything, review living and possibly living relatives. Obtain explicit approval for the specific sensitive information before making it public. The owner approved retaining the existing presentation of living people in revision `006bd55`. That decision covers the existing version only. Check with the owner before adding or expanding sensitive material, even if a public record mentions it. Treat uncertain cases as private.
- Protect the entire public artifact, including embedded JSON, alternate names, locations and coordinates, timelines, stories, citations, scans, photograph metadata, search indexes, filenames, comments and tests. Hiding fields in the interface is insufficient. Inspect links and cross-references for inadvertent disclosures.
- Keep raw GEDCOM files, source ZIPs, private fieldbooks, unreviewed photos, identifying test fixtures and backups outside the public repository. Branches, commit messages, diffs and PRs may all be public. Do not include private details there. A new version does not erase earlier history.
- If an exposure is found, notify the owner privately. Do not rewrite history, force-push, change visibility or change Pages settings without explicit authorization.

## Genealogy and design

- Check claims independently against historical records. Compare ages, dates, places, household members, relatives and spelling variants. A matching name, an imported tree, or copies of one source cannot prove identity. Ask focused questions when family knowledge could resolve a gap.
- Cite each factual addition with a traceable source and locator when available. Distinguish records, family recollections, inferences, conflicts and unreviewed leads. Rate parent links individually and preserve unresolved alternatives. Do not infer parentage solely from a spouse in the household. Never merge uncertain identities or invent relatives, dates, occupations, routes or exact origins.
- Write each Story as a short introduction for a reader who has never met the person. Draw on specific places, relationships, occupations and moments that the evidence supports. Keep citations, source commentary and research questions in Sources and the citation view. Preserve important uncertainty in the prose. For an unverified family-file entry, keep a clearly marked tentative sketch and a separate research lead. Never fill gaps with invented biography.
- Continue to look for well-supported biographical details during revisions. Public posts and professional profiles may provide leads. Verify identity independently, respect privacy and cite a stable source when possible.
- Keep the parents’ stories at a professional and personal level. Omit specific congregations, employers and studio brands from the narrative and map. Keep school names, use life stages for undated moves and distinguish a documented presence in a town from an arrival date.
- Include supported military service in individual stories. Identify the evidence in Sources. A draft registration, civilian job on a base or surname match cannot establish service. Check ranks, awards and deployments separately.
- Keep the title “The Beadles Family”, the rustic atlas style and the fan without a compass. Center the full circle on Baby Beadles with Jack’s family above and Paige’s below. Retain the side selectors and the individual ancestor fans. Use soft, distinct, labeled washes for Beadles, Covalt, Voth, Ledbetter, Anderson, Hartshorn and Thompson. Carry branch colors through profiles, family lists and Origins. Keep evidence ratings independent of branch colors. Preserve sibling-only links when parentage is uncertain.
- Maintain the interactive tree, supported-path filter, all-generation list, search, person profiles with Story, Family and Sources, timeline, playable Origins map, artifact viewer and research questions. Mark approximate locations and uncertain crossings. Distinguish multigenerational stops from an individual journey.

## Tests and review

- Inspect the diff, run `git diff --check` and run `python3 tests/check_atlas.py` from the repository root. Validate embedded data, unique identifiers, person links, relationship statuses, source references and images. Check that changes leave unrelated records and assets intact.
- Serve locally from a parent directory under the project path. Test desktop and narrow mobile widths. Exercise the fan, keyboard selection, centering, zoom and filters, search, profile tabs, timelines, every Origins route and playback controls, gallery and research notes. Check for errors, overflow, broken links and unexpected network calls. Repeat privacy review on the actual files to be pushed.
- Re-fetch before submitting. Integrate newer work carefully and retest if the base moved. Stage only intended files, use descriptive commits, push the feature branch and prepare a pull request into `main`.

## Publishing requested revisions

- The owner authorizes the full publishing process for atlas changes requested in their prompts. After testing and privacy review, merge the tested pull request into `main` without asking for routine approval. Honor instructions to preview, draft or hold a revision. This permission applies only to the requested edits and preserves the privacy rules above.
- Confirm the pull request contains only the intended work and merge using the tested head SHA. Respect required reviews and checks. If the branch changes, review and retest before merging. Never bypass repository protections or automatically merge unrelated contributions.
- Verify GitHub Pages serves the merged revision at [the permanent family link](https://jackbeadles.github.io/Beadles-Family-Atlas/). Return that link with the test and publication results, any uncertainties and privacy limitations. If blocked, distinguish what was committed, merged and verified live.
