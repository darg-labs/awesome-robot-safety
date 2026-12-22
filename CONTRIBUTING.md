# Contribution guidelines

Thank you for helping to improve this list. Please read these guidelines before opening a pull request.

## What belongs on the list

An entry must meet all of the following:

1. **Open.** It is open source software under a licence approved by the OSI (or a public-domain dedication), an open dataset, or a freely readable paper. Projects with source-available or non-commercial licences, or research code without a licence file, may be added only if the entry says so.
2. **Relevant.** It helps people make robots or embodied agents provably or measurably safe: safe reinforcement learning, control barrier functions and reachability, neural-network verification, runtime monitoring and runtime assurance, formal specification and synthesis, symbolic and neurosymbolic planning, guardrails and red-teaming for language-driven robots, scenario-based testing, ROS 2 safety and security, and openly readable standards, guidance and papers about them.
3. **Active or important.** The repository has been updated in roughly the last twenty-four months, or it is a reference work or benchmark that others build on. Archived repositories are added only as reference works and are marked "(archived)".
4. **Substantive.** It links to code, a dataset or a paper, not to a marketing page, a waitlist or a hosted-only product.

## Entry format

```markdown
- [Name](https://link) - One factual sentence ending with a period.
```

- Use the project's own name and link to its canonical home (usually the repository).
- Keep the description to one sentence. Say what it is and what it does in plain language.
- Use neutral, factual wording. Avoid superlatives, benchmark claims, marketing terms and pricing.
- Do not add badges, emoji or star counts.

## Ordering

Entries are ordered alphabetically by name within each section, ignoring case. Place your entry in the right position; do not append it to the end of a section.

## Where to start

- **No code needed.** Issues labelled [`good first issue`](https://github.com/darg-labs/awesome-robot-safety/issues?q=is%3Aopen+label%3A%22good+first+issue%22) are small curation tasks: add a named set of entries to one section, add the papers behind existing entries, or check licences. Each issue says which section to edit and which candidates to check first.
- **Bigger curation tasks** are labelled [`help wanted`](https://github.com/darg-labs/awesome-robot-safety/issues?q=is%3Aopen+label%3A%22help+wanted%22): a new section, or an audit across a whole section.
- Every issue in this repository carries the [`track: curation`](https://github.com/darg-labs/awesome-robot-safety/issues?q=is%3Aopen+label%3A%22track%3A+curation%22) label, the no-code track that runs across all Darg Labs repositories, and is on the [Darg Labs roadmap](https://github.com/orgs/darg-labs/projects/1) with its size and priority.
- Claim an issue by commenting on it, so two people do not do the same work.

## Suggest an entry without a pull request

If you don't want to open a pull request, use the [New entry](https://github.com/darg-labs/awesome-robot-safety/issues/new?template=new-entry.yml) issue form: give the name, link, licence, last activity and why it fits. Issues labelled [`good first issue`](https://github.com/darg-labs/awesome-robot-safety/issues?q=is%3Aopen+label%3A%22good+first+issue%22) and [`help wanted`](https://github.com/darg-labs/awesome-robot-safety/issues?q=is%3Aopen+label%3A%22help+wanted%22) are review and curation tasks that need no code; they are also on the [Darg Labs roadmap](https://github.com/orgs/darg-labs/projects/1).

## Pull requests

- **One entry per pull request.** This keeps review focused. Fixes to several existing entries (for example several broken links) may be grouped.
- Use a title of the form `Add <Name> to <Section>`.
- In the description, say why the item meets the criteria above and link to evidence of recent activity (for example a recent commit or release).
- If no section fits your entry, explain in the pull request; new sections need at least three entries.

## Disclose affiliation

If you maintain, work for, or are otherwise affiliated with the project you are adding, say so in the pull request. Affiliated entries are welcome and are judged by the same criteria. Projects by the list maintainers are marked "(maintained by the list authors)".

## AI-assisted contributions

Pull requests written with the help of AI tools are fine. The human opening the pull request is responsible for it and must have opened every link and checked that each description is accurate. If you used AI, say so in the pull request.

## Link check

Every pull request runs an automated link check (`.github/workflows/links.yml`). It must pass before a pull request can be merged. The same check also runs weekly, and dead links found there are fixed or removed.

## Corpus

`scripts/build_corpus.py` parses the entries in `README.md` and writes `data/corpus.csv` with repository metadata from the GitHub API. It needs Python 3 and an authenticated [`gh`](https://cli.github.com/) CLI. Please re-run it when you add or change an entry and include the updated CSV in your pull request.

## License

By contributing, you agree that your contribution is released under [CC0-1.0](https://creativecommons.org/publicdomain/zero/1.0/).
