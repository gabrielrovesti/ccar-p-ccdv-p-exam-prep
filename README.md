# Claude Professional certification prep

Unofficial study materials for Anthropic's two professional exams.

| Exam | Start here | Heaviest domains |
| --- | --- | --- |
| **CCAR-P**: Claude Certified Architect – Professional | [ccar-p/](./ccar-p/) | Integration 21%, Solution Design 18%, Evaluation 17% |
| **CCDV-P**: Claude Certified Developer – Professional | [ccdv-p/](./ccdv-p/) | Production Integration 20%, Agent Architecture 17% |

Both exams have 70 items (60 scored), last 120 minutes and pass at a scaled 720.

## Layout

```text
ccar-p/ and ccdv-p/
├── 1-guide/      official exam guide and blueprint
├── 2-domains/    one file per official domain, same numbering
├── 3-practice/   mocks and question banks
└── 4-review/     cheat sheet, notes, mind map, Italian review guides
ccar-p/deep-dives/   22 longer chapters on architecture decisions
original-mocks/      new questions for both exams, timed pages, prompts
foundations/         CCAR-F mock exams (a different exam)
resources/           third-party guides, credits and licences
```

## How to study

1. Read the blueprint in `1-guide/` and rate yourself on each skill.
2. Work through `2-domains/`, heaviest domains first.
3. Take a mock under time, for example from [original mocks](./original-mocks/), following the [pacing plan](./pacing-plan.md).
4. For each miss, reread the domain file and check [scenario patterns](./scenario-patterns.md) and [decision rules](./decision-rules.md).
5. In the last days, use only `4-review/` and the scenario patterns.

## External practice

- [CertSafari](https://www.certsafari.com/anthropic)
- [AICertificates developer simulations](https://aicertificates.study/developers)
- [Timo practice tests](https://www.timolabs.dev/mock-exams/ccdv-p)
- [Utkarsh Agarwal's CCAR-P mocks](https://github.com/utkarsh1agarwal/claude-architect-exam-guide/tree/HEAD/professional/mock-exam)
- [Simulator by foundersbr](https://foundersbr.github.io/anthropic-simulate-exame/) ([source, MIT](https://github.com/foundersbr/anthropic-simulate-exame)): 500 CCDV-P questions, plus CCAR-P
- [Certification trainer by cjsharp1](https://github.com/cjsharp1/anthropic-certification-trainer) (MIT): offline app for both exams
- [How to read scenario questions, by Kevin Pahlke](https://github.com/KevinPahlke/ccdv-p-study-guide/blob/HEAD/how-to-read-scenario-questions.md): a short method, with sample questions
- [CCDV-P guide by vkorost](https://github.com/vkorost/claude-certified-developer-professional-guide): 26 chapters to read online
- [Preporato's CCAR-P and CCDV-P guides](https://github.com/preporato/claude-certification-guide)

## Credits and disclaimer

Several files come from other authors: see [credits](./resources/CREDITS.md).

This repository is not affiliated with or endorsed by Anthropic. Much of it was written with AI tools, so check facts against the official documentation. Practice questions are unofficial; please report anything that looks like live exam content.
