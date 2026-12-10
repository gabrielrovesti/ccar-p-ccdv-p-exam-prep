# Claude Certified Architect – Professional (CCAR-P) Study Repository

Benvenuto nel repository di studio completo per la certificazione **Claude Certified Architect – Professional (CCAR-P)**. Questo archivio è organizzato in modo modulare per guidarti dalla teoria dell'Exam Guide fino alla pratica con gli esami di simulazione.

---

## 📁 Struttura del Repository

```
ccar-p-study-repository/
├── README.md                                   # Guida all'uso del repository
├── 01-official-guide-and-domains/              # Guida Ufficiale e Domini di Esame
│   ├── official-exam-guide.md                  # Guida Ufficiale Anthropic CCAR-P
│   ├── cheat-sheet.md                          # Cheat Sheet dei concetti chiave
│   ├── 95-coverage-map.md                      # Mappa di copertura degli argomenti
│   ├── 96-glossary.md                          # Glossario dei termini tecnici
│   ├── domain-1-architecture-framing.md        # Dominio 1: Inquadramento e Scoping
│   ├── domain-2-context-and-prompts.md         # Dominio 2: Gestione Contesto e Prompts
│   ├── domain-3-retrieval-and-rag.md           # Dominio 3: Retrieval e Architetture RAG
│   ├── domain-4-observability-and-evals.md     # Dominio 4: Osservabilità e Valutazioni
│   ├── domain-5-safety-and-guardrails.md       # Dominio 5: Safety Stack & Guardrails
│   ├── domain-6-human-in-the-loop.md           # Dominio 6: Delega e Review Umana
│   └── domain-7-production-readiness.md        # Dominio 7: SLA, Costi e Prontezza Produttiva
├── 02-deep-dive-modules/                       # 22 Moduli di Approfondimento (00-21)
│   ├── 00-preface.md
│   ├── 01-what-you-are-being-asked-to-decide.md
│   ├── 02-discovery-is-elicitation.md
│   ├── 03-sizing-scoping-feasibility.md
│   ├── 04-augmented-call-workflow-agent.md
│   ├── 05-when-a-second-agent-is-a-liability.md
│   ├── 06-reference-architectures-and-live-state.md
│   ├── 07-model-context-window-context-strategy.md
│   ├── 08-prompts-as-architecture.md
│   ├── 09-chunking-indexing-retrieval.md
│   ├── 10-entry-points-routes-integration.md
│   ├── 11-the-numbers-before-you-build.md
│   ├── 12-observability-at-scale.md
│   ├── 13-evals-as-acceptance-criteria.md
│   ├── 14-ab-shadow-and-not-overclaiming.md
│   ├── 15-the-safety-stack-and-guardrail-placement.md
│   ├── 16-human-review-by-stakes.md
│   ├── 17-proving-it-to-someone-who-was-not-there.md
│   ├── 18-defending-the-design.md
│   ├── 19-feedback-loops-and-slas.md
│   ├── 20-documentation-that-survives.md
│   └── 21-team-enablement-and-debugging.md
├── 03-practice-exams-and-mocks/                # Simulazioni d'Esame e Question Bank
│   ├── full-70q-mock-exam-with-solutions.md    # Esame Completo da 70 Domande con Soluzioni
│   ├── mock-exam-set-1.md
│   ├── mock-exam-set-2.md
│   ├── mock-exam-set-3.md
│   ├── exam-1-questions.md
│   ├── exam-1-answers.md
│   ├── exam-2-questions.md
│   ├── exam-2-answers.md
│   ├── exam-3-answers.md
│   └── practice-questions-bank.md
└── 04-cheatsheets-and-notes/                   # Note Architetturali & Riferimenti
    ├── architectural-notes.md
    └── exact-web-reference.txt
```

---

## 🎯 Come Utilizzare Questo Repository per lo Studio

1. **Fase 1: Riferimento Principale (Cartella `01-official-guide-and-domains`)**
   - Inizia da `official-exam-guide.md` e `cheat-sheet.md` per assimilare la struttura dei 7 domini di certificazione e le percentuali relative.
   - Leggi i file `domain-1.md` ... `domain-7.md` per comprendere le metriche e le decisioni di design per ciascun dominio.

2. **Fase 2: Studio dei Moduli Tecnico-Architetturali (Cartella `02-deep-dive-modules`)**
   - Approfondisci i 22 moduli tematici. Particolarmente critici per l'esame:
     - `04` e `05`: Architetture Agentiche (Single vs Multi-Agent).
     - `07` e `08`: Context Window, Prompt Caching e Prompts come Architettura.
     - `09`: Estrattori RAG, Chunking e Strategie di Retrieval.
     - `15` e `16`: Safety Stack, Guardrails e Delega Umana basata sulla Posta in Gioco (*Stakes*).

3. **Fase 3: Simulazione Pratica d'Esame (Cartella `03-practice-exams-and-mocks`)**
   - Esegui la simulazione completa `full-70q-mock-exam-with-solutions.md`: 70 domande basate su scenari reali, bilanciate al 100% rispetto al blueprint ufficiale Anthropic.
   - Analizza la seconda parte del file per comprendere i *rationales* sia delle risposte corrette che dei distrattori errati.

4. **Fase 4: Ripasso Finale (Cartella `04-cheatsheets-and-notes`)**
   - Utilizza `architectural-notes.md` e `96-glossary.md` per un ripasso veloce delle formule di costo (token economics), metriche di valutazione (precision/recall/pass@k) e SLA.
