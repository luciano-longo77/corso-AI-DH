# Verifica di link e citazioni (dicembre 2026)

Resoconti dei controlli, modulo per modulo. Le pagine non raggiungibili dalla sessione sono state verificate tramite indice di ricerca.

# Verifica link e citazioni: moduli 01 e 02

Metodo: WebSearch (WebFetch non utilizzabile: tutti gli host richiesti, cioè 3blue1brown.com, developers.google.com, web.stanford.edu e distill.pub, non risolvono in questa sessione). I link sono stati verificati tramite risultati di ricerca che indicizzano la pagina esatta o la sua copia canonica. I fatti sul ms. A 31 e sul repository del protocollo sono stati esclusi, come da istruzioni.

## 01-1-funzione-con-manopole.md: 9 voci verificate, 0 correzioni
Voci: Mitchell 1997 (McGraw-Hill, cap. 1, definizione T/E/P); Goodfellow-Bengio-Courville (GBC) 2016 §5.1 «Learning Algorithms»; Sutton, *The Bitter Lesson*, 2019 (esempi: scacchi, Go, parlato, visione); GPT-3 con 175 miliardi di parametri (2020); 3Blue1Brown, cap. 1 *But what is a neural network?*; URL 3blue1brown.com/topics/neural-networks (esiste, https://3blue1brown.com/topics/neural-networks); MLCC modulo «Linear regression»; URL developers.google.com/machine-learning/crash-course; GBC §5.1 nel percorso.
Esito: tutto corretto.

## 01-2-la-perdita.md: 8 voci verificate, 0 correzioni
Voci: GBC §5.5 «Maximum Likelihood Estimation»; McCoy, Yao, Friedman, Hardy, Griffiths, *Embers of Autoregression*, 2023, e la tesi loro attribuita; Huber 1964, «Annals of Mathematical Statistics»; Goodhart e la riformulazione di Strathern; MLCC «Linear regression», sezione sulla perdita (L1/L2, valori anomali); Jurafsky e Martin, SLP3, capitolo sulla regressione logistica con la sezione «The cross-entropy loss function» (il numero di capitolo varia fra le bozze: 5 nel 2024, 4 nella bozza dell'agosto 2025; la lezione non lo indica, quindi va bene); URL web.stanford.edu/~jurafsky/slp3/ (pagina ufficiale delle bozze); URL MLCC.
Esito: tutto corretto.

## 01-3-discesa-del-gradiente.md: 8 voci verificate, 0 correzioni
Voci: Cauchy 1847, *Méthode générale…*, C. R. Acad. Sci. 25:536-538 (il contesto astronomico, cioè le orbite, è confermato da Lemaréchal, *Cauchy and the Gradient Method*); Legendre 1805 e Gauss; GBC §4.3 «Gradient-Based Optimization» (fig. 4.1 con la parabola); Karpathy, *building micrograd*, 2022; 3Blue1Brown, cap. 2 *Gradient descent, how neural networks learn*; URL 3blue1brown; MLCC, sezione sulla discesa del gradiente; GBC §4.3 nel percorso.
Esito: tutto corretto.

## 01-4-passo-scala-rumore.md: 10 voci verificate, 0 correzioni
Voci: Kingma e Ba 2014 (arXiv) / ICLR 2015; Robbins e Monro 1951; Keskar e altri 2017 (minimi aguzzi con lotti grandi); Dauphin e altri, NeurIPS 2014 (titolo corretto); Goh, *Why Momentum Really Works*, Distill 2017; URL distill.pub/2017/momentum/ (esiste: https://distill.pub/2017/momentum/); MLCC, sezione sugli iperparametri; GBC §§8.1-8.3; Karpathy, *Building makemore Part 3: Activations & Gradients, BatchNorm*, 2022 (titolo esatto, 4 ottobre 2022); «migliaia di miliardi di token».
Esito: tutto corretto.

## 01-5-generalizzare.md: 10 voci verificate, 0 correzioni
Voci: James, Witten, Hastie, Tibshirani, ISLR §2.2 e la figura con tre modelli di flessibilità diversa; Zhang, Bengio, Hardt, Recht, Vinyals, ICLR 2017; Belkin e altri 2019 (doppia discesa); Recht, Roelofs, Schmidt, Shankar, ICML 2019, fig. 1; Carlini e altri, USENIX Security 2021 (GPT-2, dati personali); GBC §§5.2-5.3 (l'insieme di validazione si ricava dai dati di addestramento); MLCC modulo «Datasets, generalization, and overfitting» (esiste); URL MLCC.
Esito: tutto corretto.

## 01-6-che-cosa-si-porta-dietro.md: 7 voci verificate, 1 correzione
Voci: Kandpal e altri, ICML 2023; Feldman, STOC 2020; Kalai e Vempala, STOC 2024; Carlini e altri, ICLR 2023 (tre fattori: dimensione del modello, duplicazione, lunghezza del contesto); 3Blue1Brown, *Bayes theorem, the geometry of changing beliefs* (esiste, 2019); McCoy e altri 2023; Kandpal, figura principale.
Correzione:
- Kalai e Vempala, formulazione del risultato.
  - Prima: «deve produrre con una certa frequenza affermazioni false su fatti che compaiono una volta sola nei dati.»
  - Dopo: «deve produrre affermazioni false su fatti arbitrari con una frequenza vicina alla quota di fatti che nei dati compaiono una volta sola.»
  - Motivo: il teorema lega il tasso di allucinazione alla frazione dei fatti visti una volta sola (stima di Good-Turing) e riguarda i fatti arbitrari. Non dice che le affermazioni false vertano sui fatti visti una volta sola.
  - Fonte: https://arxiv.org/abs/2311.14648

## 02-1-il-limite-della-retta.md: 10 voci verificate, 0 correzioni
Voci: Rosenblatt 1958, «Psychological Review», titolo esatto; teorema di convergenza del percettrone (primi anni Sessanta); Minsky e Papert 1969, ed. ampliata 1988 con l'epilogo; Cover 1965; GBC §6.1 «Example: Learning XOR» (fig. 6.1); Olazaran 1996, «Social Studies of Science», titolo esatto; TensorFlow Playground, dataset «Exclusive or» (esiste); URL playground.tensorflow.org; Nielsen, cap. 1 «Perceptrons» (NAND, universalità del calcolo); URL neuralnetworksanddeeplearning.com.
Esito: tutto corretto.

## 02-2-il-neurone.md: 10 voci verificate, 0 correzioni
Voci: McCulloch e Pitts 1943, BMB; Glorot, Bordes, Bengio, AISTATS 2011; Hendrycks e Gimpel 2016; GELU in GPT e BERT; Shazeer 2020, *GLU Variants Improve Transformer* (formula SwiGLU; la frase «divine benevolence» è autentica); Nielsen, cap. 1 «Sigmoid neurons»; Playground, menu «Activation» (Linear, Sigmoid, ReLU, Tanh); URL Playground; Karpathy micrograd (neurone con tanh); GBC §6.3 «Hidden Units» (la sigmoide è sconsigliata negli strati nascosti).
Esito: tutto corretto.

## 02-3-strati-e-rappresentazioni.md: 11 voci verificate, 1 correzione (precisazione)
Voci: Cybenko 1989, MCSS; Hornik e altri; Nielsen, cap. 4 (titolo esatto); Telgarsky, COLT 2016; Alain e Bengio 2016 (sonde lineari); Tenney, Das, Pavlick, ACL 2019, e la gerarchia degli strati; Bengio, Courville, Vincent, TPAMI 2013; GBC §6.4 «Architecture Design»; Olah, Mordvintsev, Schubert, *Feature Visualization*, Distill 2017; URL distill.pub/2017/feature-visualization/; Playground.
Correzione:
- Percorso, riga 2.
  - Prima: «come due neuroni formano un «rettangolo»»
  - Dopo: «come due neuroni formano un «rettangolo» (il *bump* di Nielsen)»
  - Motivo: nel capitolo Nielsen chiama questa costruzione «bump». Senza il suo termine il lettore non la ritroverebbe nel testo.
  - Fonte: https://neuralnetworksanddeeplearning.com/chap4.html

## 02-4-la-retropropagazione.md: 12 voci verificate, 0 correzioni
Voci: Rumelhart, Hinton, Williams, «Nature» 1986 (titolo, 4 pagine); Linnainmaa 1970; Werbos 1974; Chen e altri 2016 (gradient checkpointing); Baydin, Pearlmutter, Radul, Siskind, JMLR 2018; Olah 2015, *Calculus on Computational Graphs: Backpropagation*; URL colah.github.io/posts/2015-08-Backprop/ (esiste); 3Blue1Brown cap. 3 *What is backpropagation really doing?* e cap. 4 *Backpropagation calculus*; Karpathy micrograd (circa 2 h 25 min, quindi «2 ore e mezza» va bene; `_backward`, ordinamento topologico); Nielsen cap. 2 «How the backpropagation algorithm works» (quattro equazioni fondamentali).
Esito: tutto corretto.

## 02-5-la-profondita.md: 15 voci verificate, 1 correzione
Voci: Veit, Wilber, Belongie 2016; Hochreiter 1991; Bengio, Simard, Frasconi 1994; LSTM 1997; Glorot e Bengio, AISTATS 2010; Ioffe e Szegedy 2015; He e altri, ResNet, CVPR 2016 (152 strati) e fig. 1; He e altri, *Delving Deep into Rectifiers*, ICCV 2015; Pascanu, Mikolov, Bengio 2013; Ba, Kiros, Hinton 2016; Xiong e altri 2020; RMSNorm (Zhang e Sennrich 2019); Nielsen cap. 5 (titolo esatto); Karpathy makemore Part 3; Playground con dataset a spirale e sei strati.
Correzione:
- Percorso, riga 2: durata del video di Karpathy.
  - Prima: «1 ora e mezza»
  - Dopo: «2 ore»
  - Motivo: il video dura circa 1 h 56 min e la riga ne propone la visione completa.
  - Fonte: https://classcentral.com/classroom/youtube-building-makemore-part-3-activations-gradients-batchnorm-127037 e https://summify.io/discover/building-makemore-part-3-activations-gradients-batchnorm (durata 116 min)

## 02-6-addestrare-in-pratica.md: 14 voci verificate, 0 correzioni
Voci: Kingma e Ba 2014 / ICLR 2015 (algoritmo 1, §2.1 sul passo effettivo); Loshchilov e Hutter, ICLR 2019 (AdamW); Loshchilov e Hutter 2016 (SGDR, coseno); Goyal e altri 2017 (riscaldamento); Xiong e altri 2020; Srivastava e altri, JMLR 2014; Geva, Schuster, Berant, Levy, EMNLP 2021; Meng, Bau, Andonian, Belinkov, NeurIPS 2022; Goh, Distill 2017; URL Distill; Nielsen cap. 3 (regolarizzazione e dropout); GBC §§8.3 e 8.5; formula di Adam e valori tipici; formula di AdamW.
Esito: tutto corretto.

## Voci non verificabili
Nessuna voce è rimasta senza verifica nel merito. Il limite è un altro: non ho potuto aprire direttamente le pagine dei link (3blue1brown, Google MLCC, Stanford SLP3, Distill, Playground, Nielsen, colah). Ne ho verificato l'esistenza e il contenuto tramite i risultati di ricerca che indicizzano gli URL esatti. Non ho rimosso nulla.

## Totali
- Voci verificate: 124
- Correzioni: 3
- Rimozioni: 0
- Voci non verificabili: 0 nel merito (i 7 host dei link sono stati controllati solo per via indiretta)

# Verifica link e citazioni: moduli 03 e 04

Limite tecnico: in questa sessione WebFetch non riesce a risolvere la maggior parte degli host (web.stanford.edu, jalammar.github.io, huggingface.co, transformer-circuits.pub, gwern.net e web.archive.org sono tutti bloccati). La verifica è stata fatta con WebSearch (titoli, snippet, pagine indicizzate) e, per i dati bibliografici standard, confrontando con ciò che so delle fonti. Gli URL marcati «indicizzato» compaiono nei risultati di ricerca con quell'indirizzo esatto e con il contenuto atteso, ma non è stato possibile aprirli.

## 03-1-dal-testo-ai-numeri.md: 12 elementi controllati, 0 correzioni
- URL slp3 (indicizzato, valido). J&M cap. 2 = *Words and Tokens* nella bozza attuale: ok.
- Sennrich/Haddow/Birch ACL 2016; Kudo 2018 (Unigram); Kudo e Richardson 2018 (titolo esatto); Radford e altri 2019, §2.2 *Input Representation* (BPE a byte); GPT-2 con 50.257 voci: ok.
- Karpathy, *Let's build the GPT Tokenizer* (2024); HF LLM Course cap. 6 §6.4 *Normalization and pre-tokenization*, con confronto BERT/GPT-2 (https://huggingface.co/learn/llm-course/chapter6/4); pagina Tokenizer di OpenAI: ok.

## 03-2-bpe.md: 10 elementi controllati, 0 correzioni
- Gage 1994; Sennrich 2016 §3.2 (Algorithm 1 in Python); Provilkov, Emelianenko e Voita, ACL 2020; Land e Bartolo 2024 (*Fishing for Magikarp*); regola di GPT-2 che impedisce le fusioni fra categorie di caratteri (esempio dog. dog! dog?): ok.
- HF §6.5 *Byte-Pair Encoding tokenization* (https://huggingface.co/course/chapter6/5): ok.
- J&M cap. 2, *token learner* / *token segmenter*: la terminologia è attestata nelle bozze precedenti e in slide tratte dal libro; non ho potuto leggere la bozza attuale del cap. 2 (host bloccato). Lasciato invariato.

## 03-3-il-prezzo-dei-token.md: 7 elementi controllati, 0 correzioni
- Rust e altri, ACL 2021; Petrov e altri, NeurIPS 2023 (differenze fino a circa 15 volte, compatibili con «un ordine di grandezza»); Kaushal e Mahowald, NAACL 2022 (titolo confermato su arXiv 2206.02608); parte iniziale del video di Karpathy sui problemi di tokenizzazione: ok.

## 03-4-vettori-e-coseno.md: 10 elementi controllati, 3 correzioni
1. Letture L3: «capitolo 6 (*Vector Semantics and Embeddings*)» → «capitolo 5 (*Embeddings*; nelle bozze precedenti era il capitolo 6, *Vector Semantics and Embeddings*)». Fonte: indice della bozza attuale (https://web.stanford.edu/~jurafsky/slp3/ e 5.pdf, indicizzati: «5: Embeddings»).
2. Percorso, riga 3: «capitolo 6» → «capitolo 5». Stessa fonte.
3. Percorso, riga 2: il video di 3Blue1Brown è stato rinominato. «*But what is a GPT? Visual intro to transformers*» → «*Transformers, the tech behind LLMs* (titolo originale *But what is a GPT? Visual intro to transformers*; …capitolo 5)». Fonte: https://www.3blue1brown.com/lessons/gpt
- Verificati senza correzioni: Press e Wolf, EACL 2017; GPT-2 §2.3 (vocabolario 50.257) e tabella 2 (quattro dimensioni del modello); 768 × 50.257; *Essence of linear algebra* cap. 1 e *Dot products and duality*; Alammar, *Illustrated Word2vec* (esempio dei tratti di personalità).

## 03-5-la-compagnia-delle-parole.md: 12 elementi controllati, 2 correzioni
1. Mikolov, Yih e Zweig (2013): i vettori di quell'articolo vengono da una rete ricorrente (RNNLM), non da word2vec. «nei vettori di word2vec certe relazioni» → «nei vettori di parole appresi da una rete neurale (una rete ricorrente, nel loro caso; lo stesso vale poi per word2vec) certe relazioni». Fonte: https://aclanthology.org/N13-1090/
2. Percorso, riga 2: «capitolo 6, sezioni su PPMI e word2vec» → «capitolo 5 (*Embeddings*), sezioni su word2vec, e appendice J sulla PPMI». Nella bozza attuale la PMI/PPMI è stata spostata nell'appendice J. Fonti: https://web.stanford.edu/~jurafsky/slp3/J.pdf (indicizzato) e l'indice del libro.
- Verificati senza correzioni: Harris (anni Cinquanta), Firth 1957 (citazione); Mikolov e altri 2013 (due articoli; NeurIPS 2013); Levy e Goldberg, NeurIPS 2014, §3 «SGNS as Implicit Matrix Factorization», PMI spostata di una costante (https://proceedings.neurips.cc/paper/2014/hash/b78666971ceae55a8e87efb7cbfd9ad4-Abstract.html); GloVe, EMNLP 2014; URL di Alammar e di slp3; Embedding Projector.

## 03-6-vicini-pericolosi.md: 11 elementi controllati, 2 correzioni
1. Percorso, riga 1: stesso cambio di titolo del video di 3Blue1Brown del 03-4 (https://www.3blue1brown.com/lessons/gpt).
2. Percorso, riga 3: «capitolo 6, sezione su bias ed embedding» → «capitolo 5, sezione *Bias and Embeddings*». Fonte: indice indicizzato del cap. 5 (§5.8 *Bias and Embeddings*).
- Verificati senza correzioni: Peters e altri 2018 (ELMo); Devlin e altri 2019; Ethayarajh, EMNLP 2019 (anisotropia, auto-somiglianza che cala negli strati alti); Hewitt e Manning, NAACL 2019; Bolukbasi e altri 2016; Caliskan, Bryson e Narayanan, Science 2017 (titolo esatto); Alammar, *The Illustrated BERT, ELMo, and co.* (2018).

## 04-1-il-problema.md: 14 elementi controllati, 0 correzioni
- Hochreiter e Schmidhuber 1997; Bahdanau, Cho e Bengio 2014; Bengio, Simard e Frasconi 1994; Pascanu, Mikolov e Bengio 2013 (condizione sufficiente o necessaria sul valore singolare); Vaswani §4 e tabella 1 (valori della tabella corretti); Gu e Dao 2023 (Mamba): ok.
- URL di Karpathy 2015, di Olah 2015 e di Alammar (seq2seq): indirizzi canonici noti. Non apribili da qui (host bloccati) ma non risultano spostati.

## 04-2-attenzione.md: 11 elementi controllati, 1 correzione
1. Percorso, riga 2: il video di 3Blue1Brown è stato rinominato. «*Attention in transformers, visually explained*» → «*Attention in transformers, step-by-step* (titolo originale *Attention in transformers, visually explained*; …capitolo 6)». Fonte: https://www.3blue1brown.com/lessons/attention
- Verificati senza correzioni: Vaswani §3.2 e nota sul fattore √d_k; Olsson e altri 2022; Elhage e altri 2021 (URL transformer-circuits indicizzati); Karpathy, *Let's build GPT* (2023); sezione di Alammar «Matrix Calculation of Self-Attention» (esiste, confermata da un mirror).

## 04-3-piu-teste.md: 12 elementi controllati, 0 correzioni
- Vaswani: d=512, h=8, d_k=64; GPT-3 175B: 12.288 / 96 / 128; Clark, Khandelwal, Levy e Manning 2019; Michel, Levy e Neubig 2019; Voita e altri 2019 (ruoli posizionali, sintattici, parole rare); Olsson 2022 (fase di transizione); Elhage 2021 (composizione K, modelli a due strati); URL transformer-circuits 2021 e 2022 (indicizzati con quell'indirizzo esatto): ok.
- La sezione di Alammar «The Beast With Many Heads» non è confermata da nessun risultato di ricerca (pagina non apribile). Corrisponde però al titolo che conosco del post. Lasciata invariata: da ricontrollare quando jalammar.github.io sarà raggiungibile.

## 04-4-posizione.md: 13 elementi controllati, 0 correzioni
- Vaswani §3.5 (frequenze, linearità di PE(pos+k), posizioni apprese con risultati quasi identici); Su e altri 2021 (RoFormer); Shaw, Uszkoreit e Vaswani 2018; Press, Smith e Lewis 2021 (titolo e figura 1 sull'estrapolazione); Haviv e altri 2022; Kazemnejad e altri 2023; Chen e altri 2023 (PI); Peng e altri 2023 (YaRN): ok.
- La sezione di Alammar «Representing The Order of The Sequence Using Positional Encoding»: stesso stato della voce precedente (nota, non apribile).

## 04-5-il-blocco.md: 14 elementi controllati, 0 correzioni
- config.json di GPT-2 su HF (URL indicizzato; n_embd 768, n_ctx 1024, vocab 50257, 12/12); GPT-2: 117M/762M nell'articolo, d=1280 e 36 strati per il modello grande; Geva, Schuster, Berant e Levy 2021; Meng, Bau, Andonian e Belinkov 2022 (ROME); Dong, Cordonnier e Loukas 2021; Xiong e altri 2020; Kaplan e altri 2020 (2N e 6N); logit lens di nostalgebraist (2020); Elhage, «bandwidth» del flusso residuo: ok.
- 3Blue1Brown, *How might LLMs store facts*, capitolo 7: confermato (https://3blue1brown.com/lessons/mlp).
- Sezione di Alammar «The Residuals» (post-norm): nota, non apribile.

## 04-6-generazione.md: 13 elementi controllati, 0 correzioni
- Devlin 2018; Shazeer 2019; Ainslie e altri 2023; Dao e altri 2022; Liu e altri 2023; Kwon e altri 2023 (PagedAttention); Child e altri 2019; Beltagy e altri 2020; Leviathan e altri 2023 e Chen e altri 2023 (decodifica speculativa); troncamento del contesto a block_size nel codice di Karpathy: ok.
- *The Illustrated GPT-2* (URL indicizzato, anche tramite il mirror di gwern): la maschera è confermata. Il passo sul riuso di chiavi e valori (sezione «Evaluation Time: Processing One Token at a Time») corrisponde a ciò che conosco del post, ma la ricerca non lo restituisce. Lasciato invariato.

## Riepilogo
- Elementi controllati: 144 circa (URL, citazioni, risorse nominate).
- Correzioni: 8 (in 4 file: 03-4, 03-5, 03-6, 04-2).
- Righe o link rimossi: 0.
- Non verificabili in modo diretto, lasciati invariati: 6 (tre titoli di sezione di Alammar, il passo di Alammar sulla KV cache, la terminologia «token learner/segmenter» di J&M, l'apertura effettiva degli URL di jalammar, karpathy e colah). Nessuno contiene una cifra inventata.

# Verifica di link e citazioni: moduli 05 e 06

Strumenti usati: WebSearch e WebFetch. WebFetch ha raggiunto solo platform.claude.com. arxiv.org, huggingface.co, docs.python.org, jalammar.github.io e web.stanford.edu non si risolvono in questa sessione, quindi quelle risorse sono state verificate con WebSearch (indici e mirror).

Totali: circa 131 elementi controllati, 5 corretti, 0 rimossi, 0 non verificabili rimasti nel testo con un dato preciso inventato (le verifiche solo parziali sono elencate sotto).

## 05-1-prevedere-la-parola.md: 9 controllati, 0 correzioni
Tutti confermati: Shannon 1951 (BSTJ), Goodfellow, Bengio, Courville 2016 (cap. 5, par. 5.5 MLE/KL; cap. 6 softmax), Radford e altri 2019 (GPT-2), 3Blue1Brown *Large Language Models explained briefly* (2024), Karpathy *Deep Dive into LLMs like ChatGPT* (2025), Karpathy *makemore* (2022).

## 05-2-perplessita-e-prior.md: 12 controllati, 0 correzioni
- URL https://web.stanford.edu/~jurafsky/slp3/: confermato via ricerca (pagina «Speech and Language Processing (3rd ed. draft)», cap. 3 «N-gram Language Models»). Host non raggiungibile da WebFetch.
- Confermati: Kandpal ICML 2023 (e l'affermazione sui fatti rari), McCoy e altri 2023 *Embers of Autoregression* (cifrari a rotazione), Lee e altri ACL 2022, Penedo e altri 2024 FineWeb, post HF FineWeb, Muennighoff 2023, Karpathy makemore.

## 05-3-leggi-di-scala.md: 20 controllati, 1 correzione
- Confermati: costanti di Hoffmann E=1,69, A=406,4, B=410,7, α=0,34, β=0,28 (eq. 10, approccio 3), quindi il blocco di codice non va toccato. Confermati anche: a≈0,45/b≈0,55 derivati da quelle costanti; Chinchilla 70B / 1,4T token; Gopher 4 volte più grande; circa 20 token per parametro; tre approcci; tab. 3 (175B corrisponde a circa 3,7T token); GPT-3 175B / circa 300B token; 6ND; Kaplan 2020, fig. 1 e §1.1; Besiroglu 2024; Sardana e Frankle 2023 (6ND + 2N·T_inf); Schaeffer, Miranda, Koyejo NeurIPS 2023, figg. 2-3; Wei 2022; Karpathy *Intro to LLMs* 2023; Epoch AI.
- CORRETTO (Llama 3): «il più piccolo dei suoi modelli Llama 3, nel 2024» → «su oltre 15.000 miliardi di token, il modello Llama 3 da 8 miliardi di parametri, pubblicato nell'aprile 2024». Motivo: nel 2024 sono usciti anche Llama 3.2 1B/3B, più piccoli; Meta dichiara «over 15T tokens». Fonte: https://ai.meta.com/blog/meta-llama-3/ e il model card https://raw.githubusercontent.com/meta-llama/llama3/main/MODEL_CARD.md

## 05-4-affinamento-supervisionato.md: 12 controllati, 1 correzione
- Confermati: SFT di InstructGPT con circa 13k prompt (RM 33k, PPO 31k); fig. 2 di Ouyang con le tre fasi; LIMA con 1.000 esempi e §2 sui dati di allineamento; Gekhman 2024; LoRA Hu 2021 (16,8 M contro 65.536 parametri); conferenza di Schulman a Berkeley EECS, 2023; Karpathy *Deep Dive*; documentazione HF sui chat templates.
- CORRETTO: «sezione 3 (la fase supervisionata)» → «sezione 3 (metodi e dati, compresa la fase supervisionata)». La sezione 3 di Ouyang è «Methods and experimental details» e non riguarda solo la fase SFT. Fonte: https://arxiv.org/abs/2203.02155

## 05-5-preferenze.md: 13 controllati, 1 correzione
- Confermati: Rafailov 2023 (§4 DPO, §5 analisi teorica), Bai 2022 *Constitutional AI*, Gao, Schulman, Hilton ICML 2023, Sharma 2023, grafico di calibrazione nel GPT-4 Technical Report (fig. 8), post HF *Illustrating RLHF* (2022), libro di Lambert su rlhfbook.com (capitoli sui modelli di ricompensa e sugli algoritmi di allineamento diretto, con la derivazione di DPO), PPO 2017, Karpathy.
- CORRETTO: «Gao, Schulman, Hilton, 2023, figura 1» → «…, le prime figure». La numerazione dipende dalla versione: nella v1 di arXiv la fig. 1 è il grafico delle curve gold/proxy; nella versione ICML 2023 la fig. 1 è lo schema dell'esperimento e le curve sono alla fig. 2. Fonti: https://proceedings.mlr.press/v202/gao23h.html e https://arxiv.org/abs/2210.10760

## 05-6-ricompense-verificabili.md: 15 controllati, 0 correzioni
Tutti confermati: DeepSeek-R1 2025 (R1-Zero con ricompense di accuratezza e di formato, senza modello di ricompensa neurale), DeepSeekMath/GRPO 2024, Wang 2022 self-consistency, Lightman 2023, Kalai e altri 2025, Chen e altri (Anthropic) 2025, OpenAI *Learning to Reason with LLMs* (settembre 2024, o1), Cobbe 2021, Snell 2024, Karpathy.

## 06-1-logit.md: 8 controllati, 0 correzioni
- URL https://jalammar.github.io/illustrated-gpt2/: confermato via ricerca e mirror (host non raggiungibile da WebFetch).
- Confermati: Press e Wolf 2017, Kadavath 2022, GPT-4 Technical Report, 3Blue1Brown cap. 5 *But what is a GPT?*, Karpathy *Let's build GPT* (2023).
- Log-probabilità: verificato che l'API di Anthropic non espone un'opzione logprobs (il livello di compatibilità OpenAI ignora `logprobs` e `top_logprobs`). La frase prudente della lezione è corretta. Fonte: https://platform.claude.com/docs/en/cli-sdks-libraries/libraries/openai-sdk

## 06-2-decodifica.md: 7 controllati, 1 correzione
- URL https://huggingface.co/blog/how-to-generate: confermato via ricerca (sezioni Greedy, Beam, Sampling, Top-K, Top-p; esempio greedy «The nice woman» 0,2 contro «The dog has» 0,36).
- Confermati: Leviathan, Kalman, Matias ICML 2023; Chen e altri (DeepMind) 2023; Holtzman ICLR 2020.
- CORRETTO: «Holtzman e altri, 2019, figura 1 e sezione 3» → «figura 2 e sezione 3». La curva della probabilità per token del testo umano contro il beam search è la fig. 2 («probability assigned to tokens generated by Beam Search and humans»); la fig. 1 è un esempio di testo. Fonte: https://openreview.net/pdf/fe5e0a4c8461032e7d2c289a34236bb349b1b38a.pdf (tramite indice di ricerca)

## 06-3-temperatura.md: 10 controllati, 0 correzioni
- Affermazione sull'API confermata alla lettera: temperature/top_p/top_k non supportati da Claude 4.7 in poi (400 se diversi dal default); con API version 2026-10-21 qualsiasi valore è rifiutato su tutti i modelli. Fonte: https://platform.claude.com/docs/en/build-with-claude/working-with-messages
- Confermati: Fan, Lewis, Dauphin ACL 2018; Holtzman §3 (§3.1 Nucleus Sampling); Nguyen 2024 min-p; Keskar 2019 CTRL; Hinton 2015; sezioni del post HF; 3Blue1Brown cap. 5.

## 06-4-non-determinismo.md: 6 controllati, 1 correzione
- Confermati: Horace He / Thinking Machines Lab 2025 (invarianza al lotto); Goldberg 1991, ACM Computing Surveys.
- URL https://docs.python.org/3/tutorial/floatingpoint.html: esiste, il titolo è corretto.
- CORRETTO: «l'esempio di 0,1 + 0,2» → «l'esempio di 0,1 + 0,1 + 0,1, che non dà esattamente 0,3». La pagina usa `.1 + .1 + .1 == .3` → False; l'esempio 0,1 + 0,2 non risulta. Fonte: https://docs.python.org/3/tutorial/floatingpoint.html (contenuto verificato tramite ricerca)

## 06-5-vedere.md: 14 controllati, 0 correzioni
- Regole immagini di Anthropic tutte confermate: fascia alta (Claude 4.7 e successivi) con 2576 px e 4784 token; fascia standard con 1568 px e 1568 token; patch 28×28; formula ⌈w/28⌉·⌈h/28⌉; «For nearly all photos… the visual token limit is what determines the final size». Ho ricalcolato con l'implementazione di riferimento della documentazione tutte le dimensioni e i token della tabella e del testo (952×1270/1564, 1659×2212/4740, 1344×896/1536, 2352×1568/4704, 2576×601/2024, 1568×366/784): coincidono. Fonti: https://platform.claude.com/docs/en/build-with-claude/vision e https://platform.claude.com/docs/en/build-with-claude/vision-coordinates
- Confermati: ViT, Dosovitskiy 2020 (§3.1, fig. 1); CLIP 2021; LLaVA 2023; TrOCR 2021; Flamingo 2022; Donut 2022; NaViT 2023; Qwen2-VL 2024.

## 06-6-leggere-un-manoscritto.md: 5 controllati, 0 correzioni
Confermati: Goyal CVPR 2017 (fig. 1 con coppie di immagini), Li e altri 2023 (POPE), Leng e altri CVPR 2024 (VCD).

## Verificati solo in parte (nessun dato inventato lasciato nel testo)
- Contenuti di dettaglio dei video (Karpathy, 3Blue1Brown, Schulman): ho confermato titolo, anno e argomento, non i singoli passaggi richiesti dalle domande. Le domande non attribuiscono cifre, quindi le ho lasciate.
- Il testo esatto di Alammar e di SLP3 non è stato letto direttamente (host bloccato). Esistenza e argomento sono confermati via ricerca.
- L'esempio delle banane in 06-6 (Goyal) è presentato come illustrazione («per esempio») e non come citazione: lasciato.

# Verifica link e citazioni, moduli 07 e 08

Metodo: WebFetch sulle pagine Anthropic, platform.claude.com, code.claude.com e json-schema.org. WebSearch per i paper: arxiv.org, aclanthology.org, huggingface.co, trychroma.com e lilianweng.github.io non sono raggiungibili da questa sessione. Non ho verificato i fatti su A 31 e sul repository del protocollo (i link REPO:), come da istruzioni.

## 07-1-usare-uno-strumento.md: 12 elementi controllati, 0 corretti
- OK: tool-use overview (platform.claude.com) esiste e mostra tool_use/tool_result/stop_reason; `is_error` confermato in handle-tool-calls; strict tool use confermato; WebGPT (Nakano 2021); Toolformer (Schick 2023, Meta; criterio di filtraggio sulla perdita); ReAct 2022; Lilian Weng 2023 con le sezioni Planning, Memory e Tool Use (verificata via WebSearch, l'host non è raggiungibile); tool_result con immagini e documenti; ruolo `user` per tool_result.
- Nessuna correzione.

## 07-2-descrivere-uno-strumento.md: 11 elementi controllati, 3 corretti
1. Letture: `[JSON Schema, *Understanding JSON Schema*](https://json-schema.org/understanding-json-schema), capitoli...` → `[JSON Schema, *JSON Schema reference*](https://json-schema.org/understanding-json-schema/reference) (la guida un tempo intitolata *Understanding JSON Schema*), pagine...`. Il sito non usa più il titolo "Understanding JSON Schema": la pagina si chiama "JSON Schema reference" (https://json-schema.org/understanding-json-schema/reference).
2. Percorso, riga 1: le sezioni «type», «object», «enum» → le pagine «Type-specific keywords», «object», «Enumerated and constant values», con lo stesso nuovo URL. Fonte: le stesse pagine; la pagina /reference/object ha esempi validi e non validi di additionalProperties.
3. Percorso, riga 3: la pagina overview non contiene più le buone pratiche, ora in define-tools. Link → https://platform.claude.com/docs/en/agents-and-tools/tool-use/define-tools, sezione «Best practices for tool definitions».
- OK: Building effective agents (19 dicembre 2024), Appendix 2 «Prompt engineering your tools»: più tempo sugli strumenti che sul prompt per l'agente SWE-bench, percorsi assoluti, «Poka-yoke your tools» (https://www.anthropic.com/engineering/building-effective-agents); SWE-agent (Yang 2024, ACI); Willard e Louf 2023; draft 2020-12.

## 07-3-il-ciclo-agentico.md: 7 elementi controllati, 1 corretto
1. Percorso, riga 3: `[Documentazione Anthropic sull'uso degli strumenti](.../tool-use/overview), la parte sul ciclo e sulle chiamate parallele` → `[Documentazione Anthropic sulle chiamate parallele di strumenti](https://platform.claude.com/docs/en/agents-and-tools/tool-use/parallel-tool-use)`. L'overview ora rimanda a una pagina dedicata.
- OK: i cinque schemi di workflow (prompt chaining, routing, parallelization, orchestrator-workers, evaluator-optimizer); sezione «What are agents?»; Russell e Norvig, capitolo 2 «Intelligent Agents»; Weng.

## 07-4-react.md: 9 elementi controllati, 0 corretti
- OK: ReAct (Yao e altri, Princeton e Google, arXiv 2022, ICLR 2023); azioni search/lookup/finish; HotpotQA e FEVER nella sezione 3, ALFWorld e WebShop nella sezione 4; +34 e +10 punti assoluti con uno o due esempi (dall'abstract); analisi degli errori (allucinazione nel CoT; nel ReAct cicli ripetitivi e ricerche poco informative); figura 1 con standard, CoT, Act e ReAct; Wei 2022; Turpin 2023 con il titolo completo; Weng su ReAct e Reflexion. Il link arxiv.org/abs/2210.03629 è l'ID corretto di ReAct, ma l'host non è raggiungibile da qui.

## 07-5-quando-fermarsi.md: 6 elementi controllati, 1 corretto
1. Letture: il link per «i valori di `stop_reason`» puntava all'overview → https://platform.claude.com/docs/en/build-with-claude/handling-stop-reasons («Stop reasons and fallback», 7 valori).
- OK: punti di controllo umani e condizioni d'arresto («maximum number of iterations») in Building effective agents; task budget in beta nella Messages API per alcuni modelli (https://platform.claude.com/docs/en/build-with-claude/task-budgets, header beta task-budgets-2026-03-13); permessi di Claude Code.

## 07-6-come-falliscono.md: 10 elementi controllati, 1 corretto
1. Percorso, riga 2: la sezione «Workflows» non esiste → «Building blocks, workflows, and agents» (https://www.anthropic.com/engineering/building-effective-agents).
- OK: Huang 2023; Reflexion (Shinn 2023); τ-bench (Yao, Shinn, Razavi, Narasimhan 2024), pass^k come «tutte le k prove riescono», calo netto (gpt-4o retail: pass^1 circa 61%, pass^8 circa 25%); Greshake 2023 con il titolo completo; METR (Kwa 2025), orizzonte al 50% con raddoppio in circa 7 mesi tra il 2019 e il 2025 (il titolo dell'arXiv v3 è ora «...Long Software Tasks»; la citazione al titolo originale del 2025 resta valida); «start simple» in Building effective agents.

## 08-1-il-contesto-come-memoria.md: 11 elementi controllati, 1 corretto
1. Percorso, riga 4: link generico https://code.claude.com/docs → https://code.claude.com/docs/en/memory, la pagina che la riga cita.
- OK: Brown 2020; Olsson 2022 (Anthropic); MemGPT (Packer 2023); Karpathy, *Intro to Large Language Models* (2023, LLM OS); *Deep Dive into LLMs like ChatGPT* (2025); Effective context engineering (29 settembre 2025, contesto come risorsa finita); CLAUDE.md letto all'avvio; finestre fino a 1M e oltre.

## 08-2-quanto-costa-il-contesto.md: 14 elementi controllati, 3 corretti (4 modifiche di testo)
1. Prosa sul prezzo di lettura dalla cache: «costa un decimo del prezzo normale» → «costa di norma un decimo del prezzo normale ... (per alcuni modelli recenti anche meno)». La documentazione indica 0,1x come valore standard, 0,05x per Opus e Sonnet 5.5 e 0,025x per Fable e Mythos 5.x (https://platform.claude.com/docs/en/build-with-claude/prompt-caching).
2. URL della documentazione sul prompt caching (2 occorrenze): https://docs.claude.com/en/docs/build-with-claude/prompt-caching (302) → https://platform.claude.com/docs/en/build-with-claude/prompt-caching.
3. Laboratorio, passo 5 (prosa, non codice): «il comando `/cost` mostra invece la spesa» → «il comando `/usage`, di cui `/cost` è ora un alias, mostra invece la spesa» (https://code.claude.com/docs/en/commands: «/cost | Alias for /usage»). `/context` confermato.
- OK: TTL di 5 minuti rinnovato a ogni uso; opzione di 1 ora a pagamento (scrittura 2x); scrittura a 5 minuti 1,25x («un po' di più»); ordine tools → system → messages; la modifica di uno strumento invalida tutta la cache; esiste il caching automatico oltre ai breakpoint espliciti («in alcune API automatico» resta corretto); Pope 2022; GQA (Ainslie 2023, titolo corretto); Llama 2 70B: 80 strati, 64 teste di query, 8 teste KV, dimensione della testa 128, quindi 327.680 byte per token e circa 33 GB per 100k token; Karpathy, *Let's build GPT* (2023).

## 08-3-quando-il-contesto-si-degrada.md: 13 elementi controllati, 0 corretti
- OK: Lost in the Middle (Liu e altri, Stanford, UC Berkeley e Samaya AI; arXiv 2023, TACL 2024); la figura 5 tratta la posizione dell'informazione rilevante con 10, 20 e 30 documenti, nella sezione 2; RULER (Hsieh e altri 2024); NoLiMa (Modarressi e altri 2025, ICML; forte calo con la lunghezza; a 32K la maggior parte dei modelli scende sotto il 50% del proprio punteggio base); Chroma, *Context Rot* (Hong, Troynikov, Huber, 14 luglio 2025, 18 modelli, esperimenti con distrattori); Found in the Middle (Cheng-Yu Hsieh e altri 2024, calibrazione del bias posizionale, fino a +15 punti); Xiao 2023 (attention sinks); Shi 2023 (GSM-IC, istruzione a ignorare l'irrilevante); Kamradt 2023; «attention budget» e «context rot» in Effective context engineering.

## 08-4-il-contesto-sposta-l-attesa.md: 4 elementi controllati, 0 corretti
- OK: Xie e altri 2021 (inferenza bayesiana implicita, concetto latente nella figura 1); Min e altri 2022 (sezioni 4 e 5); 3Blue1Brown, *Bayes theorem, the geometry of changing beliefs*.

## 08-5-compattare-e-scrivere-fuori.md: 8 elementi controllati, 0 corretti
- OK: Generative Agents (Park 2023, sezione 4: recenza, importanza, pertinenza, riflessioni); MemGPT; Claude Code: CLAUDE.md all'avvio, compattazione automatica, `/compact [instructions]`, `/clear` (https://code.claude.com/docs/en/commands); context editing e memory tool annunciati il 29 settembre 2025 («Managing context on the Claude Developer Platform»); Effective context engineering (compaction, structured note-taking, tool result clearing).

## 08-6-caricare-quando-serve.md: 9 elementi controllati, 1 corretto
1. Moltiplicatore di token del sistema multi-agente: «un ordine di grandezza in più» → «circa quindici volte tanto, un ordine di grandezza in più (un singolo agente, circa quattro volte)». Fonte: Anthropic, *How we built our multi-agent research system* (13 giugno 2025), https://www.anthropic.com/engineering/multi-agent-research-system: «about 4× more tokens than chat» e «about 15× more tokens than chats».
- OK: Lewis 2020 (RAG); *Equipping agents for the real world with Agent Skills* (16 ottobre 2025; tre livelli: metadati name e description nel frontmatter, corpo di SKILL.md, file collegati); Claude Code descritto in Effective context engineering (CLAUDE.md caricato all'inizio, glob e grep al momento); sub-agenti; Building effective agents.

## Totali
- Elementi controllati: circa 114.
- Correzioni: 12 modifiche di testo in 7 file (08-2 conta 4 sostituzioni).
- Rimossi: 0.
- Non verificabili: 0 rimasti incerti. Alcuni dettagli sono stati confermati solo tramite WebSearch, perché l'host primario non è raggiungibile: Lilian Weng, ReAct su arXiv, NoLiMa, Chroma, Lost in the Middle. Nessuno è stato attenuato.

# Verifica link e citazioni: moduli 09 e 10

Network note: arxiv.org, modelcontextprotocol.io, simonwillison.net, cognition.ai/.com, jsonrpc.org do not resolve from this session (proxy). These were verified via WebSearch (indexed pages/abstracts) rather than direct fetch. anthropic.com, code.claude.com, github.com were fetched directly.

## 09-1-workflow-o-agente.md — 8 items checked, 1 corrected
- OK: Building effective agents (Schluntz, Zhang, 19 dic 2024) URL live; multi-agent research system (13 giu 2025) URL live, 4x / 15x token figures and "value of the task" claim confirmed; Kapoor et al. 2024 (arXiv 2407.01502) authors and claim; ReAct 2022.
- CORRECTED row 1 of Percorso: «fino a «Workflows»» → «fino a «Building block: The augmented LLM» compresa». The article has no section called "Workflows" (headings: What are agents?, When (and when not) to use agents, ..., Building blocks, workflows, and agents → Building block: The augmented LLM, Workflow: ...). Source: https://www.anthropic.com/engineering/building-effective-agents

## 09-2-schemi-di-composizione.md — 7 items checked, 2 corrected
- OK: Wu, Terry, Cai, AI Chains, CHI 2022 (20-person study, quality + transparency/controllability) — https://arxiv.org/abs/2110.01691 / doi 10.1145/3491102.3517582; Wang et al. 2022 Self-Consistency; Madaan et al. 2023 Self-Refine; Huang et al. 2023 (no self-correction without external feedback).
- CORRECTED (Letture and Percorso row 1): sezione «Workflows» → sezione «Building blocks, workflows, and agents». Source as above.

## 09-3-sotto-agenti.md — 6 items checked, 1 corrected (softened)
- OK: multi-agent research system URL and 15x; Kim, Garg, Peng, Garg, Correlated Errors in LLMs (arXiv 2506.07962, ICML 2025): correlation stronger for same provider and more accurate models — https://proceedings.mlr.press/v267/kim25e.html; Cognition (Walden Yan), Don't Build Multi-Agents, 12 giu 2025, Devin team.
- CORRECTED (softened): «La loro raccomandazione è usarli per compiti di lettura e ricerca, ben delimitati, non per costruire pezzi che devono combaciare.» → «La loro raccomandazione è preferire, di norma, un agente unico che lavora in sequenza con tutto il contesto; i sotto-agenti accettabili sono quelli a cui si affida una domanda ben delimitata, da leggere e riferire, non la costruzione di pezzi che devono combaciare.» The post's main recommendation is a single-threaded linear agent; the exception (Claude Code subagents answering a question) is reported by secondary summaries. Sources: WebSearch results for cognition.ai/blog/dont-build-multi-agents, cognition.com/blog/dont-build-multi-agents.
- UNVERIFIED directly: URL https://cognition.ai/blog/dont-build-multi-agents (host blocked here). It is indexed by search engines; the same post is also indexed at cognition.com/blog/dont-build-multi-agents (possible domain move). URL left unchanged.

## 09-4-mcp.md — 14 items checked, 5 corrected
- OK: MCP announced 25 nov 2024 (URL live); JSON-RPC codes -32700/-32600/-32601/-32602/-32603 and reserved range -32768..-32000; MCP uses -32602 for unknown tool (spec example "Unknown tool: invalid_tool_name") and isError for tool execution errors; lifecycle initialize / notifications/initialized; stdio one message per line, logs on stderr; Streamable HTTP, OAuth, date versions such as 2025-06-18; client features (sampling, roots, elicitation); `claude mcp add [options] <name> -- <command> [args...]`; `claude mcp list`; project servers in .mcp.json with approval prompt. Sources: https://code.claude.com/docs/en/mcp, search results for modelcontextprotocol.io/specification/2025-06-18/server/tools.
- CORRECTED scopes: «I server si possono registrare a livello personale o di progetto; quelli di progetto stanno in un file `.mcp.json` nella cartella del progetto» → «I server si registrano in uno di tre ambiti: locale (solo per voi, nel progetto corrente, ed è il predefinito), utente (per voi, in tutti i progetti) o di progetto; quelli di progetto stanno in un file `.mcp.json` nella radice del progetto». Source: https://code.claude.com/docs/en/mcp
- CORRECTED Letture: «l'annuncio, con la motivazione M × N» → «l'annuncio, con la motivazione (ogni nuova fonte di dati richiede oggi un collegamento scritto apposta; la formula M × N è nostra)». The announcement does not use "M × N" ("Every new data source requires its own custom implementation"). Source: https://www.anthropic.com/news/model-context-protocol
- CORRECTED link row 4: code.claude.com/docs → https://code.claude.com/docs/en/mcp (the specific MCP page the row refers to).
- CORRECTED title (3 places): *Writing effective tools for agents* → *Writing effective tools for agents — with agents* (Letture also: 2025 → settembre 2025). Source: https://www.anthropic.com/engineering/writing-tools-for-agents (published 11 Sep 2025).

## 09-5-claude-code.md — 12 items checked, 2 corrected
- OK (https://code.claude.com/docs/en/permissions): deny → ask → allow order, first match wins, allow cannot carve out of deny; quote "Permission rules are enforced by Claude Code, not by the model..."; examples Bash(git log *), Read(./.env), WebFetch(domain:example.com); Bash(curl *) not matching /usr/bin/curl or sh -c '...'; Bash(rm *) not matching /bin/rm. Permission-modes paragraph is generic and hedged: OK.
- OK (https://code.claude.com/docs/en/hooks): PreToolUse stdin JSON with tool_name, tool_input, hook_event_name; exit 2 blocks and stderr goes back to Claude; exit 0 continues; settings.json structure hooks → PreToolUse → matcher → hooks[{type:"command", command}]. Code blocks use tool_input.command and tool_input.file_path: consistent with docs (file_path is the primary field of Write/Edit per permissions page). No code issue found.
- OK: James Reason, Human Error, CUP 1990.
- CORRECTED dead/redirected link, row 3: https://www.anthropic.com/engineering/claude-code-best-practices (308 → https://code.claude.com/docs/en/best-practices). Row now: «Documentazione di Claude Code, [*Best practices for Claude Code*](https://code.claude.com/docs/en/best-practices)».
- CORRECTED Letture: added «il post è stato poi assorbito nella documentazione, alla pagina *Best practices for Claude Code*».

## 09-6-sicurezza-e-prompt-injection.md — 11 items checked, 1 corrected
- OK: Willison coined "prompt injection" 2022; lethal trifecta post 16 giu 2025 (URL indexed, three elements match); dual LLM pattern 2023; Greshake et al. 2023 title; Wallace et al. 2024 Instruction Hierarchy (system > user > tool outputs); AgentDojo (Debenedetti et al. 2024); Beurer-Kellner et al. 2025 (arXiv 2506.08837) action-selector and plan-then-execute; CaMeL, Debenedetti et al. 2025, Defeating Prompt Injections by Design; OWASP Top 10 for LLM Applications (prompt injection entry).
- CORRECTED context-minimization description: «in cui il testo non fidato viene ridotto a ciò che serve prima di arrivare al modello che decide» → «in cui ciò che non serve più, per esempio la richiesta iniziale da cui potrebbe venire un'iniezione, viene tolto dal contesto prima dei passi successivi». In the paper the pattern removes the (possibly injected) user prompt from the context in later steps. Source: search results for arxiv.org/abs/2506.08837 (sec. 4.9.3 case study) and simonwillison.net/2025/Jun/13/prompt-injection-design-patterns/.
- UNVERIFIED directly (host blocked): simonwillison.net URL; confirmed via search index (exact URL indexed). Left unchanged.

## 10-1-che-cosa-misura-un-benchmark.md — 13 items checked, 0 corrected
- OK: arXiv 2009.03300 = Hendrycks et al. MMLU (57 subjects; test set 14,042 questions, ~14k; SE calc 0.003 recomputed); arXiv 2310.06770 = Jimenez et al. SWE-bench (sec. 2 = benchmark construction); GPQA Rein et al. 2023 (Google-proof, expert-written); Brown et al. 2020 13-gram overlap; Gema et al. Are We Done with MMLU? (arXiv 2406.04127, 2024; NAACL 2025): manual re-annotation, 6.49% errors, concentrated e.g. Virology 57%; Shi et al. 2023 Min-K% Prob; Manheim & Garrabrant 2018 (regressional, causal variants); HELM Liang et al. 2022; HF Evaluation Guidebook repo exists, has «Managing contamination» section (https://github.com/huggingface/evaluation-guidebook, contents/automated-benchmarks/tips-and-tricks.md). Note: README says repo is no longer maintained, latest version on HF Spaces; row left as is.
- Direct fetch of arxiv.org blocked; IDs verified through search index.

## 10-2-contare-gli-errori.md — 7 items checked, 0 corrected
- OK: Levenshtein (1960s, Soviet); Wagner & Fischer 1974; Neudecker et al., A Survey of OCR Evaluation Tools and Metrics, HIP 2021 (doi 10.1145/3476887.3476888); jiwer (WER/CER); Wikipedia "Levenshtein distance" iterative full-matrix section; Transkribus CER documentation (generic reference); NFC normalization.

## 10-3-stabilita-non-e-accuratezza.md — 2 items checked, 0 corrected
- OK: Wang et al. 2022 Self-Consistency; Wikipedia "Condorcet's jury theorem".

## 10-4-quanto-e-incerto-un-numero.md — 7 items checked, 0 corrected
- OK: Wilson interval for 24/36 = 0.503–0.798 (recomputed); Wald 0.513–0.821; McNemar 1947; Efron & Tibshirani 1993; Agresti & Coull 1998, The American Statistician, title correct; Miller, Adding Error Bars to Evals (arXiv 2411.00640, Nov 2024): clustered SEs and paired differences recommended — https://arxiv.org/abs/2411.00640 (via search).
- Partly unverified: whether Miller writes the design-effect formula 1 + (m − 1)ρ explicitly. The text attributes to Miller only the recommendation (clustering), which is confirmed; the formula is the standard Kish design effect. Left unchanged.

## 10-5-il-modello-come-giudice.md — 9 items checked, 0 corrected
- OK: arXiv 2306.05685 = Zheng et al., Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena (GPT-4 >80% agreement, comparable to human-human; sec. 3 biases and mitigations); Cohen 1960 EPM; Feinstein & Cicchetti 1990 J Clin Epidemiol, title correct; Landis & Koch 1977 thresholds; Panickssery et al. 2024; Eugene Yan blog post exists (https://eugeneyan.com/writing/llm-evaluators/); Krippendorff/Fleiss descriptions.

## 10-6-valutare-un-agente.md — 7 items checked, 0 corrected
- OK: arXiv 2107.03374 = Chen et al. 2021 Codex, sec. 2.1 unbiased pass@k estimator, naive estimator underestimates; τ-bench Yao et al. 2024 title and pass^k definition, final-state DB comparison, pass^k drops with k; Kwa et al. 2025 METR time horizon; SWE-bench; Building effective agents.

## Totals
- Items checked: ~103
- Corrected: 12 edits (11 distinct problems) in 6 files (09-1, 09-2, 09-3, 09-4, 09-5, 09-6); module 10: none
- Links replaced: 2 (claude-code-best-practices redirect → code.claude.com/docs/en/best-practices; code.claude.com/docs → /docs/en/mcp)
- Removed: 0
- Not verifiable by direct fetch (left unchanged, confirmed via search index): cognition.ai URL, simonwillison.net URL, arXiv URLs, modelcontextprotocol.io, jsonrpc.org; Miller design-effect formula wording.

# Verifica link e citazioni: moduli 11, 12, 13

Note sul metodo: WebFetch non raggiungeva nessuno degli host da verificare (DNS bloccato nella sessione: opensource.org, allea.org, eur-lex.europa.eu, ...). I link sono stati quindi verificati con WebSearch, controllando che l'URL esatto compaia nell'indice e corrisponda al contenuto dichiarato. Le affermazioni sulle API Anthropic sono state controllate sulla documentazione della skill ufficiale `claude-api` (cache 2026-11-03).

## 11-1-chi-possiede-il-modello.md: 10 elementi controllati, 1 correzione
Controllati: URL OSI e Hugging Face; OSAID 1.0, ottobre 2024 (quattro libertà, "data information", nessun obbligo di pubblicare i dati) OK; Mitchell et al. 2019 Model Cards OK; FMTI (Bommasani, ottobre 2023, 100 indicatori, punto più debole i dati) OK; Horace He / Thinking Machines Lab, *Defeating Nondeterminism in LLM Inference*, settembre 2025, invarianza rispetto alla dimensione del batch OK; OLMo/AI2 con corpus pubblicato OK; Mistral con Apache 2.0 OK; Crusca 1612 OK.
- CORRETTO (FMTI): «I modelli a pesi aperti ottenevano in genere punteggi migliori sugli indicatori di accesso, non necessariamente su quelli dei dati» → «I produttori che rilasciavano i pesi ottenevano in genere i punteggi complessivi più alti, ma nemmeno loro arrivavano alla trasparenza piena sui dati: pesi aperti non significa dati documentati». Fonte: https://crfm.stanford.edu/fmti/October-2023/index.html (due dei tre sviluppatori aperti hanno i due punteggi più alti; dati, lavoro e calcolo sono le aree più deboli per tutti). Il rapporto originale non sosteneva una formulazione "accesso sì, dati no".

## 11-2-api-e-costi.md: 11 controllati, 0 correzioni
OK: rapporto 1:5 fra prezzo di uscita e di ingresso (listino Anthropic); lettura dalla cache a ~0,1x e scrittura con sovrapprezzo (1,25x); batch al 50%; lunghezza minima della cache che dipende dal modello; i token di ragionamento si fatturano come uscita; temperature/top_p/top_k rifiutati sui modelli Claude recenti, controllo tramite `effort` (dalla versione API 2026-10-21 su tutti i modelli: la prosa resta corretta); tokenizzatore di Opus 4.7 a circa 1-1,35 volte i token; endpoint count_tokens; Petrov et al. 2023; Ahia et al. 2023; URL del tokenizzatore OpenAI. Fonte: skill claude-api (shared/prompt-caching.md, api-version-migration.md, SKILL.md).

## 11-3-modelli-in-locale.md: 8 controllati, 1 correzione
OK: URL di llama.cpp (ggml-org) e di Ollama; GGUF; LLM.int8() (Dettmers et al. 2022, valori anomali nelle attivazioni); GPTQ (Frantar et al. 2022); AWQ (Lin et al. 2023); Grootendorst, *A Visual Guide to Quantization* 2024.
- CORRETTO: «Ollama è uno strumento costruito sopra quel motore» → «Ollama è uno strumento nato sopra quel motore (dal 2025 usa per alcuni modelli un motore proprio, sulla stessa libreria di base)». Fonte: https://ollama.com/blog/multimodal-models (maggio 2025).

## 11-4-embedding-e-rag.md: 7 controllati, 0 correzioni
OK: Robertson e Zaragoza 2009; Sentence-BERT 2019; DPR 2020; Lewis et al. 2020 (RAG); Liu et al. 2023 (*Lost in the Middle*); Anthropic, *Introducing Contextual Retrieval* (settembre 2024, con BM25); URL di IR-book, cap. 6 (TF-IDF e modello vettoriale).

## 11-5-fine-tuning-e-lora.md: 10 controllati, 0 correzioni
OK: Hu et al. 2021 (LoRA); QLoRA (Dettmers et al. 2023: NF4, double quantization, paged optimizers, 65B su una GPU da 48 GB); Aghajanyan et al. 2020 (dimensione intrinseca, soglia del 90%); Biderman et al. 2024 (programmazione e matematica: impara meno, dimentica meno); Gekhman et al. 2024; Ovadia et al. 2023; stima di ~16 byte per parametro con Adam; documentazione PEFT; articoli di Raschka del 2023 su LoRA.

## 11-6-quando-usare-cosa.md: 4 controllati, 1 correzione
OK: Ovadia et al. 2023 (titolo completo); URL di Transkribus ed eScriptorium; limiti nei termini di servizio all'uso delle uscite per addestrare altri modelli (formulazione generica).
- CORRETTO: «Dietterich, 2000, sezione 2» → «sezione 1 (introduzione)». La condizione "accurati e diversi" sta nell'introduzione; la sezione 2 è *Methods for Constructing Ensembles*. Fonti: https://scispace.com/pdf/ensemble-methods-in-machine-learning-3b6i3qqvsq.pdf e citazioni secondarie. Il numero di sezione è confermato solo in parte (OCR del testo originale), vedi sotto.

## 12-1-scatola.md: 8 controllati, 0 correzioni
OK: URL Distill di Olah et al. 2020 (*Zoom In*, tre ipotesi); URL di Elhage et al. 2022 (*Toy Models*); Bricken et al. 2023 (transformer a un solo strato); URL di Templeton et al. 2024 e contenuti (Claude 3 Sonnet, dizionari fino a 34 milioni di feature, feature multilingui e multimodali, Golden Gate); Lindsey et al. 2025 (*On the Biology of a LLM*, Claude 3.5 Haiku, due salti logici, pianificazione della rima, copertura parziale dei prompt); URL di Neuronpedia.

## 12-2-allineamento.md: 7 controllati, 0 correzioni
OK: Sharma et al. 2023; Gao, Schulman, Hilton 2023; Denison et al. 2024; Betley et al. 2025 (titolo esatto); Greenblatt et al. 2024 (alignment faking, descrizione generica); rollback di GPT-4o ad aprile 2025 e i due post di OpenAI (*Sycophancy in GPT-4o*, *Expanding on what we missed*), che indicano come concausa il segnale di ricompensa basato sui pollici su/giù; Krakovna et al., blog DeepMind, 2020.

## 12-3-bias.md: 3 controllati, 0 correzioni
OK: Dodge et al., EMNLP 2021 (il filtro a lista di parole rimuove in modo sproporzionato testi in varietà non standard e testi su minoranze); Bender et al., FAccT 2021, sez. 4; Blodgett et al., ACL 2020.

## 12-4-prompt-injection.md: 9 controllati, 0 correzioni
OK: Willison ha coniato il termine nel 2022, "lethal trifecta" nel 2025, dual LLM pattern nel 2023; URL del tag su simonwillison.net; Greshake et al. 2023; URL di OWASP genai (prompt injection al primo posto, LLM01); Wallace et al. 2024 (gerarchia sistema > utente > strumenti); Hines et al. 2024 (spotlighting: delimitazione, datamarking, codifica); CaMeL (Debenedetti et al. 2025); AgentDojo (Debenedetti et al. 2024).

## 12-5-diritti-ai-act.md: 13 controllati, 3 correzioni, 1 riferimento aggiunto
OK: esclusione dell'art. 2 per la ricerca (par. 6 e 8, formulazione corretta); definizioni all'art. 3; l'Italiano usa «deployer» senza tradurlo; URL ELI su EUR-Lex per 2024/1689 e 2016/679; GDPR artt. 5-6; D.Lgs. 42/2004 artt. 107-108; Direttiva 2019/790 artt. 3, 4, 14 (già descritti con prudenza); tutela "specifica, di durata limitata" delle edizioni critiche (art. 85-quater LdA, 20 anni; nessun numero d'articolo nel testo); codice di buone pratiche GPAI; URL della pagina della Commissione.
- CORRETTO (art. 50): «c'è un trattamento specifico per i casi in cui il contenuto è stato sottoposto a revisione umana…» → «l'obbligo non si applica, fra l'altro, quando il contenuto è stato sottoposto a revisione umana o a controllo editoriale e una persona fisica o giuridica ne detiene la responsabilità editoriale (art. 50, paragrafo 4)».
- CORRETTO (art. 4): «…abbia competenze sufficienti» → «…competenze adeguate. Il regolamento di modifica del 2026 […] ha riformulato l'articolo: l'obbligo resta, ma senza imporre un livello determinato di competenza, e vi si affianca un compito di promozione per la Commissione e gli Stati membri». Fonti: https://www.cuatrecasas.com/en/global/intellectual-property/art/digital-omnibus-ai-has-been-published ; https://www.dlapiper.com/en/insights/publications/law-in-tech/2026/digital-omnibus-on-ai
- CORRETTO (calendario): «fra il 2025 e il 2027 […] sono state discusse proposte di semplificazione» → date precise (entrata in vigore 1° agosto 2024; divieti e alfabetizzazione da febbraio 2025; GPAI da agosto 2025; la maggior parte delle regole, compreso l'art. 50, da agosto 2026) + omnibus digitale sull'AI, proposto a novembre 2025 e adottato come reg. (UE) 2026/1744 (GU del 24.7.2026), che rinvia l'alto rischio a dicembre 2027 (allegato III) e ad agosto 2028 (allegato I) e riformula l'art. 4. Fonti: https://eur-lex.europa.eu/eli/reg/2026/1744/oj (dall'indice di ricerca), https://www.consilium.europa.eu/en/policies/artificial-intelligence/timeline-artificial-intelligence/ , https://fpf.org/blog/the-ai-act-implementation-timeline-what-changes-under
- AGGIUNTO alle letture del livello 3: il link a EUR-Lex per il reg. (UE) 2026/1744, con l'invito a leggere il testo consolidato.

## 12-6-dichiarazione.md: 6 controllati, 0 correzioni
OK: URL del Codice ALLEA, revisione 2023; quattro principi, con il "patrimonio culturale" incluso nel rispetto; dichiarazione dell'uso di AI e strumenti automatici e responsabilità di chi fa ricerca; occultarne l'uso fra le pratiche inaccettabili (formulazione già prudente, con rinvio al testo); Commissione europea, *Living guidelines* 2024 (incluso l'uso sostanziale nella revisione tra pari); COPE, *Authorship and AI tools*, 2023; Zenodo.

## 13-1-progetto-finale.md: 0 elementi esterni
Nessun link esterno e nessuna citazione bibliografica: solo rimandi interni al corso e al protocollo, fuori dall'ambito della verifica.

## Elementi non verificabili del tutto (e che cosa ne ho fatto)
- Nessuna pagina ha potuto essere aperta direttamente (blocco di rete di WebFetch): l'esistenza degli URL e la corrispondenza dei contenuti sono confermate solo tramite l'indice di ricerca. Tutti gli URL lasciati invariati.
- ALLEA 2023, formulazione esatta delle clausole sull'AI: non letta sul PDF primario. Il testo della lezione era già generico e rimandava alla lettura diretta: lasciato com'è.
- Testo di 2026/1744 sull'art. 4 e sulle date: confermato da più commenti di studi legali e dalla pagina di calendario del Consiglio, non dalla Gazzetta ufficiale stessa. La formulazione è prudente ("secondo le sintesi ufficiali").
- Sezione di Dietterich 2000: confermata solo sull'OCR e su fonti secondarie.
- Termine «deployer» nella versione italiana dell'AI Act: confermato da commenti in italiano, non dal testo ufficiale.
