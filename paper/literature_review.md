# Literature review for the Persian news and stance study

The numbered studies match the manuscript bibliography. Page numbers below count from the first page of each downloaded PDF. The [reference guide](reference-guide.md) lists publication page ranges separately. The [earlier review of 28 papers](literature_review_01.md) concerns a different folder and uses its own numbering.

## What the evidence supports

A familiar claim, a familiar publisher and a feature that includes the verdict can each make a test easier through different mechanisms. Our study varies how related articles and claims enter the folds. It does not isolate publisher effects or show how much a classifier memorized. The paired analysis also depends on how many contrasts involve unrelated articles, which the Persian dataset designers explicitly sought.

## Evidence by reference

### 1. [A Survey on Stance Detection for Mis- and Disinformation Identification](../02_papers/A%20Survey%20on%20Stance%20Detection%20for%20Mis-%20and%20Disinformation%20Identification.pdf)

Hardalov et al. describe stance both as a formulation of verification and as one component of a larger process. (PDF pp. 2–3, Fig. 1.)

We use stance to locate positions. A stance label alone cannot verify a claim.

### 2. [FEVER a large-scale dataset for Fact Extraction and VERification](../02_papers/FEVER%20a%20large-scale%20dataset%20for%20Fact%20Extraction%20and%20VERification.pdf)

FEVER provides evidence sentences for supported and refuted Wikipedia claims and a separate insufficient-information category. (PDF p. 1.)

A supplied article can be unrelated even when another document settles the question.

### 3. [ParsFEVER a Dataset for Farsi Fact Extraction and Verification](../02_papers/ParsFEVER%20a%20Dataset%20for%20Farsi%20Fact%20Extraction%20and%20Verification.pdf)

ParsFEVER reports 22,906 collected claims and over 65% requiring multiple documents. The filtered class counts sum to 21,021. (PDF pp. 1, 5, Table 4.)

These counts concern evidence-based verification and do not describe our stance data.

### 4. [FakeNewsNet A Data Repository with News Content, Social Context, and Spatiotemporal Information for Studying Fake News on Social Media](../02_papers/FakeNewsNet%20A%20Data%20Repository%20with%20News%20Content%2C%20Social%20Context%2C%20and%20Spatiotemporal%20Information%20for%20Studying%20Fake%20News%20on%20Social%20Media.pdf)

FakeNewsNet combines news content, social context and spatiotemporal information. (PDF p. 1.)

Our text links cannot establish who copied a story or trace its spread.

### 5. [Persian Fake News Detection Neural Representation and Classification at Word and Text Levels](../02_papers/Persian%20Fake%20News%20Detection%20Neural%20Representation%20and%20Classification%20at%20Word%20and%20Text%20Levels.pdf)

Samadi et al. compare a classifier over pooled BERT output with convolution over token representations for Persian news. (PDF pp. 1–2.)

The study motivates comparing representations. Our own baseline and folds differ.

### 6. [ParsBERT Transformer-based Model for Persian Language Understanding](../02_papers/ParsBERT%20Transformer-based%20Model%20for%20Persian%20Language%20Understanding.pdf)

Farahani et al. evaluate monolingual ParsBERT on sentiment, text classification and named entity recognition. (PDF p. 1.)

The exact checkpoint and partial fine-tuning settings come from our code.

### 7. [Persian Stance Classification Dataset](../02_papers/Persian%20Stance%20Classification%20Dataset.pdf)

Zarharan et al. distinguish three stance relations and a separate veracity judgment. They requested unrelated articles. Table 7 reports 534 claims and 2,124 articles. Table 6 reports 0.583 macro-F1 for article–claim stance. They propose studying BERT. (PDF pp. 3–7, Tables 5–7.)

Our task file has 1,997 rows before exclusions. Table 5 reports several model scores and does not label its F1 column as macro-F1. We do not compare those scores directly with our grouped results.

### 8. [FarExStance Explainable Stance Detection for Farsi](../02_papers/FarExStance%20Explainable%20Stance%20Detection%20for%20Farsi.pdf)

FarExStance supplies extractive explanations alongside stance judgments for articles and social posts. (PDF p. 1.)

These are separate annotations. We did not train on FarExStance explanations.

### 9. [A Retrospective Analysis of the Fake News Challenge Stance Detection Task](../02_papers/A%20Retrospective%20Analysis%20of%20the%20Fake%20News%20Challenge%20Stance%20Detection%20Task.pdf)

Hanselowski et al. analyze headline–body stance and report a change in rankings under macro-F1 compared with the challenge score. (PDF pp. 1, 4.)

Our paired score asks whether both decisions for one claim are correct.

### 10. [Behind the cues A benchmarking study for fake news detection](../02_papers/Behind%20the%20cues%20A%20benchmarking%20study%20for%20fake%20news%20detection.pdf)

Gravanis et al. report similar rankings for AdaBoost, bagging and SVM across five datasets. (PDF pp. 11–12, discussion.)

This motivates testing a lexical baseline without assuming a particular classifier will win.

### 11. [Fake news stance detection using selective features and FakeNET](../02_papers/Fake%20news%20stance%20detection%20using%20selective%20features%20and%20FakeNET.pdf)

FakeNET combines a CNN and LSTM and evaluates PCA and chi-square feature reduction on headline–body stance. (PDF p. 1.)

Our bidirectional recurrent model uses a different input representation.

### 12. [Arabic Fake News Detection on XTwitter Using Bi-LSTM Algorithm and BERT Embedding](../02_papers/Arabic_Fake_News_Detection_on_XTwitter_Using_Bi-LSTM_Algorithm_and_BERT_Embedding.pdf)

Asiri and Shoaib use AraBERT features and a BiLSTM for Arabic posts on X. (PDF p. 1.)

Our CNN–BiLSTM learns embeddings from the fitting rows.

### 13. [BERT Pre-training of Deep Bidirectional Transformers for Language Understanding](../02_papers/BERT%20Pre-training%20of%20Deep%20Bidirectional%20Transformers%20for%20Language%20Understanding.pdf)

BERT encodes paired sequences together and allows attention across both texts. (PDF pp. 4–5, §3.2.)

Truncation limits which evidence reaches the model.

### 14. [DRES Fake news detection by dynamic representation and ensemble selection](../02_papers/DRES%20Fake%20news%20detection%20by%20dynamic%20representation%20and%20ensemble%20selection.pdf)

DRES estimates instance difficulty across representations and dynamically selects a representation and ensemble. (PDF p. 1.)

We average two networks with fixed weights. The ensemble result tests only that rule.

### 15. [Deduplicating Training Data Makes Language Models Better](../02_papers/Deduplicating%20Training%20Data%20Makes%20Language%20Models%20Better.pdf)

Lee et al. show that deduplication reduces training and evaluation overlap in language modeling. (PDF p. 1.)

We keep groups intact and measure exposure in a classification setting.

### 16. [Data Leakage in Speaker Credibility Features A Systematic Analysis and Correction for the LIAR2 Fake News Benchmark](../02_papers/Data_Leakage_in_Speaker_Credibility_Features_A_Systematic_Analysis_and_Correction_for_the_LIAR2_Fake_News_Benchmark.pdf)

Bucos separates pre-split aggregation from including the current verdict in speaker history. (PDF p. 1.)

Repeated claims can carry several labels. Exposure alone does not reveal the answer.

### 17. [An Experimental Comparison of the Most Popular Approaches to Fake News Detection](../02_papers/An%20Experimental%20Comparison%20of%20the%20Most%20Popular%20Approaches%20to%20Fake%20News%20Detection.pdf)

Dell’Oglio et al. report median F1 of 0.805 and 0.510 for BERT and 0.865 and 0.535 for DeBERTa in experiments E1 and E2, respectively. (PDF pp. 1–2, 36, Table 13.)

These are within-dataset and cross-dataset results on English data. Page 36 refers to the supplied preprint.

### 18. [Decision-Threshold Misalignment in Cross-Domain Fake News Detection An Evaluation of Transformer Encoders](../02_papers/Decision-Threshold%20Misalignment%20in%20Cross-Domain%20Fake%20News%20Detection%20An%20Evaluation%20of%20Transformer%20Encoders.pdf)

Yelmen reports cross-fitted macro-F1 gains of 0.315 for PolitiFact to GossipCop and 0.003 in reverse. (PDF p. 19.)

These are differences on a 0–1 scale. We keep the decision rule fixed.

### 19. [Hidden Biases in Unreliable News Detection Datasets](../02_papers/Hidden%20Biases%20in%20Unreliable%20News%20Detection%20Datasets.pdf)

Zhou et al. report lower performance when training and testing use different news sites. (PDF pp. 1–2.)

Grouping similar text cannot ensure unseen publishers.

### 20. [Yesterday’s News Benchmarking Multi-Dimensional Out-of-Distribution Generalization of Misinformation Detection Models](../02_papers/Yesterday%E2%80%99s%20News%20Benchmarking%20Multi-Dimensional%20Out-of-Distribution%20Generalization%20of%20Misinformation%20Detection%20Models.pdf)

Verhoeven et al. examine time, event, topic, publisher, political bias and misinformation type. (PDF p. 1.)

Our group split does not test all six dimensions.

### 21. [Zero-Shot Stance Detection A Dataset and Model using Generalized Topic Representations](../02_papers/Zero-Shot%20Stance%20Detection%20A%20Dataset%20and%20Model%20using%20Generalized%20Topic%20Representations.pdf)

Allaway and McKeown introduce VAST to study zero-shot and few-shot topic generalization. (PDF pp. 1–2.)

A new normalized claim can concern a familiar topic.

### 22. [Evaluating Models’ Local Decision Boundaries via Contrast Sets](../02_papers/Evaluating%20Models%E2%80%99%20Local%20Decision%20Boundaries%20via%20Contrast%20Sets.pdf)

Gardner et al. use small, meaningful edits to create contrast sets that often change the label. (PDF p. 1.)

Our naturally occurring articles can differ in many ways. Their paired scores cannot isolate one linguistic cue.

### 23. [Annotation Artifacts in Natural Language Inference Data](../02_papers/Annotation%20Artifacts%20in%20Natural%20Language%20Inference%20Data.pdf)

Gururangan et al. show that hypothesis-only classifiers recover labels above chance on two inference datasets. (PDF p. 1.)

The claim-only and body-only experiments adapt this diagnostic to stance.

## Dataset citation

Reference [24] is the [Kaggle news dataset](https://www.kaggle.com/datasets/mahdikhodarahimi/persian-fake-news-dataset). The original row totals, exclusions and fold results in the manuscript come from the project files.
