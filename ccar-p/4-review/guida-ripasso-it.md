### Guida Definitiva di Ripasso Quotidiano CCAR-P (Claude Certified Architect - Professional)
Questa guida rappresenta il riferimento sintetico e completo per il ripasso quotidiano in preparazione all'esame di certificazione  **Claude Certified Architect – Professional (CCAR-P)** , aggiornata al blueprint  **v1.1 (in vigore dal 7 dicembre 2026)** . Il documento trasforma le linee guida ufficiali Anthropic, i principi architetturali, i modelli di calcolo e i casi d'esame in un quadro operativo di riferimento.
#### 1. Framework Decisionale e Specifiche dell'Esame CCAR-P (v1.1)
##### Struttura Ufficiale dell'Esame
*   **Numero di quesiti** : 70 domande complessive (60 domande con punteggio e 10 domande pilota non identificate e non valutate).
*   **Durata** : 120 minuti di tempo limite (~103 secondi per domanda).
*   **Soglia di superamento** : Punteggio scalato di  **720 su 1.000**  (scala da 100 a 1.000).
*   **Formato** : Domande a risposta multipla basate su scenari architetturali enterprise.  **Nessun punteggio parziale** : nelle domande "Select TWO" o "Select THREE", tutte le opzioni corrette devono essere individuate.
*   **Periodo di validità** : 12 mesi con percorso di rinnovo gratuito non proctored prima della scadenza.
##### Mappa dei Pesi Ufficiali dei 7 Domini (v1.1)
Come documentato dalla revisione del blueprint, la distribuzione dei punti privilegia l'Integrazione e il Design Architetturale:
| Dominio d'Esame | Peso v1.1 | Quesiti Stimati | Focus Architetturale Primario |
| ------ | ------ | ------ | ------ |
| **Dominio 3: Integration** | **21%** | ~13 | Minimo privilegio, OAuth 2.1, RAG contestuale, MCP, idoneità retries/idempotenza. |
| **Dominio 1: Solution Design and Architecture** | **18%** | ~11 | Confini di delega, pattern architetturali, scomposizione agentica, superfici cloud e runtime. |
| **Dominio 4: Evaluation, Testing, and Optimization** | **17%** | ~10 | Grader deterministici/LLM, 4 bias del giudice, evals  $pass^k$ , root-cause da trace. |
| **Dominio 5: Governance, Safety, and Risk Management** | **16%** | ~10 | Guardrail su 5 superfici, injection da dati non fidati, HITL prima delle azioni irreversibili. |
| **Dominio 2: Claude Models, Prompting, and Context Eng.** | **13%** | ~8 | Selezione modelli per costo/task, Prompt Caching, token economics, context editing. |
| **Dominio 7: Developer Productivity and Operational Enablement** | **8%** | ~5 | Plugins, managed settings, 6 permission modes, accountability del codice I.A. |
| **Dominio 6: Stakeholder Communication & Lifecycle Mgmt** | **7%** | ~4 | SLA con error budget, ADR con rischi residui, handoff operativo e runbook. |

#### 2. Dominio 1: Solution Design & Architecture (Peso: 18%)
##### 1.1 I Tre Proprietari del Lavoro e i Confini di Delega
L'architettura stabilisce chi esegue ogni fase del processo aziendale basandosi su tre criteri vincolanti:
1.  **Reversibilità (**  ***Reversibility***  **)** : Facilità ed economicità con cui un errore può essere annullato.
2.  **Posta in gioco (**  ***Stakes***  **)** : Impatto finanziario, operativo o umano derivante da un fallimento del modello.
3.  **Responsabilità (**  ***Accountability***  **)** : Obbligo normativo o contrattuale per cui un funzionario umano identificato deve rispondere dell'atto.
| Livello di Rischio e Reversibilità | Modello di Delega | Esempio Architetturale (Assicurativo / Bancario) |
| ------ | ------ | ------ |
| **Basso rischio / Altamente reversibile** | **Automazione completa** | Estrazione dati da documenti d'identità, classificazione ticket. |
| **Medio rischio / Basato su regole rigide** | **Automazione + Audit Log** | Verifica requisiti di idoneità su regole deterministiche aziendali. |
| **Medio rischio / Richiede giudizio** | **Assistenza (I.A. bozza, Umano decide)** | Stesura della bozza di una perizia o di una proposta di credito. |
| **Alto rischio / Irreversibile / Legale** | **Solo Umano (Human Gate)** | Diniego finale di un sinistro, revoca fido, invio notifica esterna. |

##### 1.2 Selezione del Pattern Architetturale Minimo
Come evidenziato dai manuali di architettura Anthropic, è fondamentale applicare sempre il pattern più semplice che soddisfi i requisiti. Ogni gradino di autonomia in più aumenta costi, latenza e superficie di guasto.
*   **Augmented LLM** : Modello singolo integrato con retrieval, tool o memoria. Da preferire quando una chiamata ben strutturata risolve il problema.
*   **Workflow (Prompt Chaining, Routing, Parallelization, Orchestrator-Workers, Evaluator-Optimizer)** : Sequenza deterministica definita dal codice. Da scegliere quando i passaggi sono noti a priori e la prevedibilità o l'auditabilità sono vincolanti.
*   **Agentic Loop** : Ciclo guidato dal modello in cui Claude seleziona autonomamente i tool e le iterazioni fino a un criterio di arresto. Da utilizzare esclusivamente quando il percorso operativo non può essere enumerato in anticipo.
*   **Skills-based Pattern** : Procedure riutilizzabili e versate in pacchetti caricati via progressive disclosure sopra i pattern sottostanti.
##### 1.3 Decomposizione Orchestrator e Subagenti
La scomposizione in subagenti è giustificata unicamente in presenza di:
1.  **Istruzioni o tool reciprocamente incompatibili**  (es. isolare un agente che legge dati non fidati da un agente che esegue modifiche a DB).
2.  **Sotto-task genuinamente eseguibili in parallelo**  senza dipendenza dai risultati intermedi.
3.  **Saturazione della capacità decisionale sui tool** : quando la presenza di troppi tool degrada l'accuratezza di selezione del modello principale.
Ogni subagente deve ricevere un contesto esplicito, uno schema di input/output rigoroso e un budget token dedicato. I risultati devono tornare all'orchestratore sotto forma di sintesi strutturata corredata da trace ID.
##### 1.4 I 5 Pilastri del Valore Aziendale
Ogni scelta architetturale deve essere giustificata rispetto a uno dei 5 pilastri del valore:
1.  **Efficienza (**  ***Efficiency***  **)** : Riduzione del costo unitario per transazione.
2.  **Produttività (**  ***Productivity***  **)** : Aumento del volume gestito a parità di risorse umane.
3.  **Costo (**  ***Cost***  **)** : Rispetto del budget cap rigido e contenimento dell'infrastruttura.
4.  **Trasformazione (**  ***Transformation***  **)** : Abilitazione di nuovi servizi precedentemente impossibili.
5.  **SLA e Prestazioni (**  ***Performance/SLA***  **)** : Garanzia dei tempi di risposta p95 e throughput.
##### 1.5 Superfici di Deployment e Runtimes
È necessario distinguere l'infrastruttura di hosting dal runtime di esecuzione:
*   **Hosting Cloud** : Anthropic API, Amazon Bedrock, Google Vertex AI, Microsoft Azure/Foundry. La scelta è determinata dai vincoli di  **Residenza dei Dati**  e dalle policy di compliance aziendali.
*   **Runtime dell'Agente** : Messages API loop (custom), Agent SDK self-hosted, Claude Code headless, Claude Managed Agents.
*   **Trappola vincolante d'esame** : La  **Zero Data Retention (ZDR)**  disciplina esclusivamente le tempistiche di conservazione dei log da parte del provider, ma  **NON soddisfa i vincoli di Residenza dei Dati** , che richiedono invece l'elaborazione dei token all'interno del confine geografico del cloud tenant autorizzato.
#### 3. Dominio 2: Claude Models, Prompting & Context Engineering (Peso: 13%)
##### 2.1 Selezione del Modello per Costo per Operazione Completata
Non valutare i modelli sul costo nominale del singolo token di input, ma sul  **costo per operazione completata con successo (**  ***cost per successful task***  **)** . Un modello più economico che fallisce nel 30% dei casi e richiede retry o correzioni umane risulta complessivamente più costoso di un modello di fascia alta che completa il task al primo tentativo.
##### 2.2 System Prompts, Formattazione e Guardrails
*   **Ruolo del System Prompt** : Contiene l'identità dell'agente, le direttive persistenti, i vincoli operativi e il contratto di output. I dati specifici della richiesta e le variabili vanno posti nel messaggio utente all'interno di tag XML (es. <contract_text>{{text}}</contract_text>).
*   **Regola di spiegazione nei Prompt** : Spiegare la  **motivazione aziendale o tecnica (**  ***why***  **)**  di una regola permette al modello di generalizzare correttamente, superando la fragilità delle istruzioni categoriche in maiuscolo.
*   **Deprecazione del Prefill dell'Assistant (Claude 4.6+)** : A partire dalla versione Claude 4.6, il prefill dell'ultimo turno dell'assistant ("messages": [{"role": "assistant", "content": "{"}]) restituisce un errore  **HTTP 400** . Per garantire output JSON rigidi, l'unica soluzione architetturale corretta è l'uso degli  **Structured Outputs**  o della definizione formale dello schema dei tool.
##### 2.3 Token Economics e Prompt Caching
Il Prompt Caching memorizza la rappresentazione elaborata di un prefisso di contesto statico, riducendo la latenza al primo token (TTFT) e tagliando i costi.
###### Struttura Rigida del Payload Cachable
Il calcolo dello hash della cache segue una sequenza byte-per-byte accumulata da sinistra verso destra:
1. Tools (Fisso)
2. System Prompt (Fisso)
3. Message History (Crescente)
4. Dynamic Request / Query (Variabile) -> MAI prima del breakpoint (cache_control)!
###### Dati Economici e Regole del Caching
*   **Ordine vincolante** :  *Stable content first, volatile content last* . Qualsiasi modifica a un livello invalida quel livello e tutti i successivi. Modificare la lista dei tools azzera l'intera cache dell'applicazione.
*   **Moltiplicatori di Prezzo** :
    *  Scrittura in cache 5 minuti (default):  **1.25×**  il prezzo base di input (rientra del costo dal  **2° utilizzo** ).
    *  Scrittura in cache 1 ora:  **2.0×**  il prezzo base di input (rientra del costo dal  **3° utilizzo** ; ideale per batch job).
    *  Lettura da cache ( *Cache Read* ):  **0.1×**  del prezzo base di input sulla maggior parte dei modelli; **0.05×** su Opus/Sonnet 5.5 e 5.6, **0.025×** su Fable 5.1 e 5.2.
*   **Soglia minima di Token** :  **512 token**  sui modelli correnti. I prefissi inferiori a 512 token vengono elaborati normalmente senza segnalare errori, ma i campi cache_creation_input_tokens e cache_read_input_tokens rimarranno a zero.
*   **Limite Breakpoint** : Massimo  **4 breakpoint espliciti**  ("cache_control": {"type": "ephemeral"}) per singola API request.
*   **Regola d'oro del Contesto** :  **Il Prompt Caching NON riduce l'occupazione della Context Window.**  I token in cache contano al 100% ai fini del raggiungimento del limite massimo della finestra di contesto del modello.
###### I "Cache Breakers" Tipici negli Scenari d'Esame
1.  **Inserimento di timestamp o ID utente**  all'inizio del System Prompt.
2.  **Serializzazione JSON non deterministica** : mappe/dizionari in linguaggi come Go o Swift che modificano l'ordine delle chiavi a ogni chiamata.
3.  **Variazione dinamica dei Tool** : rimozione o aggiunta di tool tra chiamate consecutive nella medesima sessione.
4.  **Richieste parallele senza pre-warming** : invio simultaneo di decine di richieste prima che la prima scrittura in cache sia stata completata.
##### 2.4 Lifecycle del Contesto ed Esecuzione a Lungo Termine
Per agenti attivi su sessioni prolungate, la gestione del contesto si avvale di tre strumenti:
*   **Context Editing** : Rimozione automatica o selettiva di turni di messaggi obsoleti o di output di tool di grande dimensione.
*   **Compaction** : Riassunto periodico dello stato della conversazione versato in un blocco compatto.
*   **Memory Tool** : Scrittura di dati chiave in uno storage esterno persistente fuori dalla context window.
*   **Posizionamento nei Contesti Lunghi (20k+ token)** : Inserire i documenti di riferimento e il materiale di contesto  **in alto**  nel prompt e posizionare la query specifica  **in fondo**  migliora la qualità di risposta fino al 30% (riducendo l'effetto "lost in the middle").
#### 4. Dominio 3: Integration (Peso: 21% — Il Dominio più Pesante)
##### 3.1 Minimo Privilegio e Sicurezza nei Tool
*   **Blast Radius** : Ogni tool fornito all'agente ne estende la superficie d'impatto in caso di guasto o attacco.
*   **Separazione dei Tool** : Separare nettamente i tool di sola lettura da quelli di scrittura/modifica.
*   **Sicurezza Deterministica vs Prompt** : Le regole di sicurezza (access control, restrizioni di rete, filtraggio PII)  **devono essere applicate in codice**  tramite middleware, proxy o hooks. Chiedere al prompt di "non mostrare record riservati" costituisce un difetto architetturale.
*   **Precedenza dei Permessi** : La valutazione dei permessi segue l'ordine rigido deny > ask > allow. Una regola di deny prevale sempre su qualsiasi regola di autorizzazione.
##### 3.2 Protocolli di Autenticazione MCP (Model Context Protocol)
*   **OAuth 2.1 Audience-Bound** : L'autenticazione verso i server MCP deve utilizzare token di accesso emessi specificamente per quel server MCP.
*   **Divieto di MCP Token Passthrough** : Un server MCP  **non deve mai inoltrare direttamente il token dell'utente**  alle API downstream. Questa pratica espone il sistema ad attacchi di tipo  *confused deputy* . Il server MCP deve autenticarsi ed richiedere un proprio token con gli scope strettamente necessari.
##### 3.3 Selezione dell'Architettura di Retrieval (RAG)
L'architettura di retrieval deve essere selezionata in base alle caratteristiche del corpus e alla tipologia delle query:
| Tipologia di Corpus e Query | Architettura Consigliata | Rationale Tecnico |
| ------ | ------ | ------ |
| **Corpus < 200k token (~500 pag.)** | **Full-Corpus Context + Caching** | Elimina la complessità della pipeline RAG (Skip-RAG threshold). Massimo recupero informativo a basso costo grazie al caching. |
| **Ricerca di SKU, ID esatti o Part Number** | **Ricerca Ibrida (BM25 + Vettoriale)** | La ricerca vettoriale pura perde la corrispondenza superficiale sui codici alfanumerici esatti; BM25 garantisce il match lessicale. |
| **Documenti lunghi e frammentati** | **Contextual Retrieval** | Previene la perdita del contesto dei singoli chunk durante l'indicizzazione. |

###### Specifiche del Contextual Retrieval (Anthropic 2024)
Prima dell'indicizzazione, un modello sintetizza un contesto di  **50–100 token**  che spiega la collocazione del singolo chunk all'interno dell'intero documento. Tale contesto viene anteposto al chunk sia per la generazione dei vettori che per l'indice BM25.
*  Impatto sulla riduzione dei fallimenti di retrieval (top-20):
    *  Solo Contextual Embeddings:  **−35%**  di fallimenti.
    *  Contextual Embeddings + Contextual BM25:  **−49%**  di fallimenti.
    *  Contextual Embeddings + Contextual BM25 + Reranking:  **−67%**  di fallimenti.
##### 3.4 Meccanismi di Connessione e Performance
*   **MCP (Model Context Protocol)** : Trasporti ufficiali  **stdio**  (per esecuzione locale) e  **Streamable HTTP**  (per integrazioni remote; sostituisce l'obsoleto SSE).
*   **Tool Search (**  **defer_loading: true**  **)** : Da attivare quando il numero di tool supera le 10 unità o quando le definizioni dei tool occupano più di 10k token, caricando dinamicamente le definizioni solo al momento del bisogno.
*   **Code Execution over MCP** : Riduce drasticamente il consumo di token (es. da 150k token di dati grezzi a 2k token di risultato) eseguendo l'elaborazione dati all'interno di una sandbox anziché fare il dump dei dati nella context window.
##### 3.5 Controllo delle Riprovazioni e Idempotenza in Produzione
*   **Gestione degli Errori di Rete** : Distinguere l'errore 429 (Rate Limit - richiede retry rispettando l'intestazione retry-after) dall'errore 529 (Overloaded).
*   **Idempotenza Obbligatoria per Side-Effects** : Qualsiasi retry automatico eseguito su chiamate a tool con effetti collaterali (scrittura su DB, invio di pagamenti, invio di email)  **deve includere una chiave di idempotenza univoca (**  ***idempotency key***  **)** . In assenza di idempotenza, un retry dovuto a un timeout di rete rischia di duplicare l'azione transazionale.
#### 5. Dominio 4: Evaluation, Testing & Optimization (Peso: 17%)
##### 4.1 Derivazione degli Evals dai Requisiti di Business
La costruzione della suite di valutazione deve precedere qualsiasi intervento di ottimizzazione dei prompt o dei modelli. Le metriche devono misurare gli esiti di business ( *outcomes* ).
###### Metriche di Affidabilità per Agenti
*   **$ext{pass}^k**$ : Percentuale di casi in cui  **tutte le**  **$k**$  **esecuzioni indipendenti**  dello stesso task hanno successo. È la metrica vincolante per processi ad alto rischio o regolamentati (es. compliance, finanziario).
*   **$ext{pass}@k**$ : Percentuale di casi in cui  **almeno 1 delle**  **$k**$  **esecuzioni**  produce il risultato corretto. Indicato per compiti creativi o di esplorazione.
*   **Grading degli Agenti** : Valutare sempre il  **risultato finale (**  ***outcome***  **)** , mai la sequenza esatta delle chiamate ai tool. Penalizzare un agente perché ha seguito un percorso valido ma non previsto costituisce un difetto dell'eval.
##### 4.2 La Gerarchia dei Grader
Per contenere costi e latenza, applicare la gerarchia dei validatori in ordine di priorità:
1.  **Grader basati su Codice** : Validazione di schemi JSON, corrispondenza di campi obbligatori, tempi di risposta SLA. Veloci, deterministici e gratuiti.
2.  **LLM-as-a-Judge** : Valutazione di qualità aperte, tono, coerenza e aderenza ai fatti tramite rubriche JSON ben definite.
3.  **Revisione Umana** : Utilizzata primariamente per  **calibrare gli LLM judge**  e validare i casi dubbi. La revisione umana del 100% delle risposte non scala e causa affaticamento.
##### 4.3 I 4 Bias del Giudice LLM e Correzioni Architetturali
Quando le valutazioni di un giudice LLM discordano dai giudizi umani, si tratta di un bias strutturale risolvibile unicamente con modifiche all'infrastruttura di test:
| Bias del Giudice | Sintomo Riscontrato | Correzione Architetturale Obbligatoria |
| ------ | ------ | ------ |
| **Position Bias** | Il giudice favorisce sistematicamente la prima (o la seconda) opzione presentata nelle valutazioni A/B. | **Randomizzare l'ordine**  dei candidati ad ogni test, oppure valutare entrambi gli ordini ( $A/B$  e  $B/A$ ) registrando il punto solo se coerente. |
| **Verbosity Bias** | Il giudice assegna punteggi più alti a risposte più lunghe ed verbose a prescindere dalla qualità. | Inserire nella rubrica la regola esplicita che  **la lunghezza non assegna punteggio**  e valutare rispetto a una lista di punti chiave. |
| **Self-Preference Bias** | Il giudice favorisce gli output generati dalla propria famiglia di modelli. | Utilizzare come giudice un  **modello appartenente a una famiglia differente**  da quello sotto test, oppure un pannello multi-modello. |
| **Judge Drift** | L'accordo tra i giudizi del modello e le etichette umane degrada progressivamente nel tempo. | Programmare  **ricalibrazioni periodiche su campioni etichettati da umani** , trattando i cali di accordo come guasti dello strumento. |

##### 4.4 Isolamento delle Cause Radice e Migrazione dei Modelli
Di fronte al fallimento di una risposta in produzione, seguire la diagnostica sistematica:
1.  *Informazione assente nel contesto*
   $ightarrow$  Difetto di  **Retrieval**  o di indicizzazione.
2.  *Informazione presente ma risposta inventata*
   $ightarrow$  Difetto di  **Grounding**  (impostare cita-prima-di-rispondere o "non so").
3.  *Istruzioni della rubrica ignorate*
   $ightarrow$  Difetto di  **Prompting**  o formato mancante (passare a Structured Outputs).
4.  *Incapacità di ragionare su passaggi complessi*
   $ightarrow$  Scalare verso un  **Modello di fascia superiore** .
###### Ciclo di Vita della Deprecazione dei Modelli
Anthropic garantisce un preavviso minimo di  **60 giorni**  per la deprecazione dei modelli. Il ciclo di vita copre 4 stati:  *Active*
$ightarrow$   *Deprecated*
$ightarrow$   *End-of-Life*
$ightarrow$   *Retired* . Prima di completare una migrazione, eseguire la suite di regressione e re-basare le valutazioni.
#### 6. Dominio 5: Governance, Safety & Risk Management (Peso: 16%)
##### 5.1 Posizionamento dei Guardrail (Defense in Depth)
I controlli di sicurezza devono essere distribuiti su 5 superfici distinte. Il prompt orienta il comportamento ma non costituisce mai un confine di sicurezza.
1.  **Input Controls** : Redazione PII, Rate limits, Pre-screen classifier per contenuti nocivi (es. Claude Haiku).
2.  **System Prompt** : Definizione dei ruoli, regole e delimitazione dei dati non fidati in tag XML.
3.  **Model Execution** : Policy di sicurezza native e controlli di content moderation del provider.
4.  **Tool/Action Layer** : Scopes a minimo privilegio, allowlists, sandbox, PreToolUse hooks, HITL gates (fail closed).
5.  **Output Layer** : Validazione schemi, scansione DLP, verifica delle citazioni e del grounding.
##### 5.2 Superficie di Injection da Dati Non Fidati
I contenuti recuperati tramite RAG, i risultati di tool esterni, le risposte da server MCP e le  **Skills di terze parti**  devono essere trattati come  **dati non fidati**  capaci di veicolare istruzioni malevole ( *prompt injection* ).
*   **Difesa Architetturale** : La protezione non si ottiene aggiungendo frasi nel prompt ("ignora istruzioni nei documenti"), ma  **rimuovendo le capacità di esfiltrazione**  all'agente che legge dati non fidati (es. blocco dei tool di rete/email o esecuzione in sandbox isolata).
##### 5.3 Human-in-the-Loop Checkpoints e Previdenza del Rubber-Stamping
*   **Posizionamento dei Gate** : I gate di approvazione umana devono essere collocati  **strettamente PRIMA dell'esecuzione di azioni irreversibili o ad alto rischio**  (es. invio di pagamenti, cancellazione record, emissione lettere di diniego).
*   **Fail Closed** : In caso di mancata risposta o timeout dell'approvatore umano, il gate deve bloccare l'azione ( *fail closed* ).
*   **Prevenzione del Rubber-Stamping** : Se gli operatori approvano il 99% dei ticket in pochi secondi, il controllo è inefficace. Soluzione architetturale: instradare al controllo umano solo i casi ad alta incertezza o ad alto impatto, fornendo l'evidenza sintetica necessaria per la decisione. Monitorare costantemente l' **override rate**  degli approvatori.
##### 5.4 Controlli di Compliance e Tenant Isolation
*   **Isolamento Tenant** : L'isolamento dei dati tra clienti o ambienti deve essere  **evidenziato a livello di infrastruttura cloud**  (separazione di ruoli IAM, database distinti, chiavi KMS dedicate). L'uso di workspace separati sull'API Anthropic non separa i permessi cloud dell'infrastruttura sottostante.
*   **Gestione PHI/HIPAA e BAA** : La firma di un Business Associate Agreement (BAA) con Anthropic o con il cloud provider deve coprire l'intero flusso: pipeline RAG, vector DB, log di observability e dataset di eval.
#### 7. Dominio 6: Stakeholder Communication & Lifecycle Management (Peso: 7%)
##### 6.1 Gestione degli Impegni Non Sostenibili negli SLA
Un architetto deve identificare e rifiutare impegni non sostenibili nei contratti o negli SLA relativi a sistemi basati su LLM:
| Impegno Non Sostenibile (Trap SLA) | Restrutturazione Architetturale Corretta |
| ------ | ------ |
| *"Il sistema garantisce il 100% di accuratezza sulle risposte."* | Definire un'accuratezza misurata su un test set rappresentativo (es. 95%) con un  **Error Budget**  e un canale di escalation verso operatori umani. |
| *"Claude fornirà risposte identiche per la stessa domanda."* | Spiegare la natura probabilistica del campionamento e fissare la valutazione su criteri di coerenza semantica. |
| *"La soluzione azzera completamente le allucinazioni."* | Implementare la citazione vincolante dei contesti con fallback su "Dato non presente nelle fonti". |

##### 6.2 Architecture Decision Records (ADRs)
Un ADR completo per un sistema Claude deve contenere:
1.  **Contesto e Vincoli** : Le esigenze di business e i vincoli vincolanti di sicurezza/costo.
2.  **Decisione Presa** : Il pattern architetturale, i modelli e la superficie di deployment scelti.
3.  **Alternative Scartate** : Le opzioni valutate e i motivi specifici del loro scarto.
4.  **Trade-off e Rischi Residui** : L'impatto accettato in termini di latenza, costo o autonomia, e chi si assume la responsabilità del rischio residuo.
##### 6.3 Handoff Operativo Completo
La consegna di una soluzione I.A. al team di operations richiede:
*  Definizione esplicita dell'ID modello esatto ed eventuale strategia di  *pinning* .
*  Runbook di gestione degli errori HTTP 429 e 529.
*  Baseline delle suite di eval e procedure di monitoraggio della qualità.
*  Tracciamento delle dipendenze dei server MCP e delle credenziali di accesso.
#### 8. Dominio 7: Developer Productivity & Operational Enablement (Peso: 8%)
##### 7.1 Packaging e Distribuzione Workflows
*   **Plugin Claude Code** : Pacchetto di capabilities che raggruppa Skills, Hooks, Subagenti, comandi e configurazioni MCP all'interno del manifesto .claude-plugin/plugin.json.
*   **Internal Marketplace** : Meccanismo centralizzato per distribuire e aggiornare i plugin aziendali approvati.
*   **Managed Settings** : Impostazioni distribuite centralmente dall'IT che gli sviluppatori locali non possono sovrascrivere. Utilizzate per applicare i controlli di sicurezza non negoziabili (es. strictKnownMarketplaces, permissions.deny).
##### 7.2 Configurazione Claude Code e Agent SDK
###### Le 6 Permission Modes in Claude Code
1. default: Chiede conferma per le azioni potenzialmente distruttive.
2. acceptEdits: Approva automaticamente le modifiche ai file di codice, chiedendo conferma per i comandi di terminale.
3. plan: Modalità di sola pianificazione; non esegue modifiche o comandi.
4. auto: Utilizza un classificatore di sicurezza per approvare le azioni ritenute sicure.
5. dontAsk: Non mostra prompt di conferma; nega automaticamente le operazioni non pre-approvate.
6. bypassPermissions: Approva tutte le operazioni senza alcuna conferma (da utilizzare  **esclusivamente all'interno di ambienti CI completamente isolati in container** ).
###### Hooks e Regole di Permesso
*   **PreToolUse Hook** : Eseguito prima della chiamata al tool. Può bloccare l'azione restituendo un  **exit code 2**  (il codice 1 viene interpretato come generico errore di script).
*   **Precedenza delle Regole** : Le regole di permissions.deny  **prevalgono sempre**  su qualsiasi regola di allow o configurazione di progetto.
##### 7.3 Responsabilità Umana per il Codice Generato
*   **Controllo Vincolante** : L'adozione dell'I.A. nello sviluppo richiede che  **un revisore umano identificato approvi e risponda personalmente per ogni commit**  integrato nel ramo principale.
*   **Divieto di Auto-Approvazione** : Una sessione I.A. o un agente non può approvare le proprie pull request o i propri commit.
*   **Preservazione dell'Attribution** : I log di commit e le PR devono registrare in modo trasparente la paternità del codice e l'approvazione del revisore umano.
#### 9. Matrice di Ripasso Rapido: Le 12 Trap Answers e le Regole Always/Never
##### Le 12 Trap Answers dell'Esame CCAR-P
Riconoscere immediatamente gli schemi di risposta errati nei quesiti a risposta multipla:
1.  **Flagship-everywhere** : Selezionare sempre Opus o il modello più grande senza giustificare il vincolo di costo e latenza.
2.  **Agentic-by-default** : Scegliere un agente autonomo quando le fasi del processo sono note e codificabili in un Workflow.
3.  **No-trade-off** : Scegliere un'opzione che promette il 100% delle prestazioni senza alcun impatto su costi, latenza o complessità.
4.  **ZDR-as-residency** : Trattare la Zero Data Retention come se fosse un controllo di residenza geografica dei dati.
5.  **Prompt-guarantee** : Affidare la garanzia di controlli di sicurezza o compliance a istruzioni scritte nel prompt.
6.  **Context-stuffing** : Caricare l'intero database nella context window invece di strutturare una strategia di retrieval mirata.
7.  **Mega-agent** : Fornire decine di tool a un unico agente degradando l'accuratezza della scelta dei tool.
8.  **Retry-without-idempotency** : Eseguire riprove automatiche su chiamate con effetti collaterali senza chiavi di idempotenza.
9.  **Confidence-gate** : Usare la confidenza autovalutata dal modello per autorizzare un'azione irreversibile ad alto rischio.
10.  **Aggregate-metric** : Valutare le prestazioni del sistema su un'unica media aggregata nascondendo fallimenti su segmenti critici.
11.  **One-run-per-case** : Valutare una modifica al prompt o al modello basandosi su un singolo tentativo per caso anziché su trial multipli.
12.  **Promise-perfection** : Promettere il 100% di accuratezza o zero allucinazioni negli SLA contrattuali.
##### Regole Tassative "ALWAYS" vs. "NEVER"
| Regola | Principio Architetturale Vincolante |
| ------ | ------ |
| **ALWAYS 1** | Posiziona il contenuto statico prima del contenuto volatile per attivare il Prompt Caching. |
| **ALWAYS 2** | Applica le regole di accesso e sicurezza in codice deterministico, mai nel prompt. |
| **ALWAYS 3** | Applica un gate umano PRIMA di eseguire azioni irreversibili o ad alto rischio (fail closed). |
| **ALWAYS 4** | Usa chiavi di idempotenza per qualsiasi retry di chiamate con effetti collaterali. |
| **ALWAYS 5** | Randomizza l'ordine delle opzioni per correggere il Position Bias del giudice LLM. |
| **ALWAYS 6** | Associa ogni commit generato da I.A. alla responsabilità di un revisore umano identificato. |
| **NEVER 1** | MAI fare il passthrough dei token utente nei server MCP (usare OAuth 2.1 audience-bound). |
| **NEVER 2** | MAI usare il prefill dell'ultimo turno dell'assistant da Claude 4.6+ (restituisce HTTP 400). |
| **NEVER 3** | MAI posizionare timestamp o variabili dinamiche all'inizio del System Prompt. |
| **NEVER 4** | MAI considerare la Zero Data Retention (ZDR) come sostituto della Residenza dei Dati. |
| **NEVER 5** | MAI permettere a una sessione I.A. di approvare il proprio codice o le proprie PR. |
| **NEVER 6** | MAI promettere il 100% di accuratezza o l'assenza di allucinazioni negli SLA contrattuali. |

