# Findings and future work across 28 papers

This targeted review covers the PDFs in `01_papers`. Links point to the local originals. Page numbers count from the first PDF page and mark an entry point into the discussion or conclusion. Results are reported by the authors and have not been independently replicated. Scores across datasets, labels, splits and averaging methods are not directly comparable.

## Implications for the Persian study

The most relevant comparison is how much macro-F1 changes for the same model and examples when related records stay together. Papers 4, 14 and 15 describe different problems. A shift to a new dataset changes the input distribution. Label leakage exposes answers. Threshold choice changes how scores translate into decisions. Holding out claims tests familiarity with claims and cannot by itself isolate all three problems.

1. Record overlap in every random fold and confirm zero overlap for the chosen grouping keys in grouped folds. Complete article duplicate review before fixing the final folds. Check for repeated stance bodies across claims separately.
2. Compare the equal-weight ensemble with both individual networks and the classical baseline on identical saved folds. Report grouped minus random macro-F1 and the ensemble margin over the strongest individual model.
3. Report recall for Agree and Disagree separately. Inspect where the neural models make different errors. Any threshold or ensemble weight selection belongs inside training-fold validation.
4. Reserve publisher, time and topic transfer for a follow-up with reliable metadata. Treat stance as a relation to a claim and keep it separate from truth classification.

## Paper-by-paper evidence

### 1. [Comprehensive benchmark](<../01_papers/A comprehensive Benchmark for fake news detection.pdf>)

**Finding** · Classical classifiers trained and predicted quickly. Neural models captured contextual and visual features at a higher training cost.

**Authors’ future work** · Use larger, more varied topic collections and evaluate architectures for real-time detection.

*See PDF page 22 onward.*

### 2. [Semi-supervised grasshopper optimization](<../01_papers/A semi supervised fake news detection model using the grasshopper optimization algorithm.pdf>)

**Finding** · The authors report better accuracy and efficiency than their comparators when a binary grasshopper optimizer selects features for semi-supervised classification.

**Authors’ future work** · Test contextual embeddings and develop a web interface for submitting articles.

*See PDF page 28 onward.*

### 3. [Systematic review of detection challenges](<../01_papers/A systematic literature review and existing challenges toward fake news detection models.pdf>)

**Finding** · The review identifies limits of supervised text-only systems and emphasizes matching feature representations to classifiers, especially for long sequences.

**Authors’ future work** · Add author information and external knowledge, and investigate automated detection in e-commerce.

*See PDF page 18 onward.*

### 4. [Experimental comparison across datasets](<../01_papers/An Experimental Comparison of the Most Popular Approaches to Fake News Detection.pdf>)

**Finding** · The authors report median F1 of 0.86 within datasets and 0.53 across datasets for fine-tuned transformers. Zero-shot Qwen3-32B had a median of 0.77 in both settings.

**Authors’ future work** · Study differences between a story and the underlying event, and retrieve contextual evidence.

*See PDF page 41 onward.*

### 5. [Explainable PSO and mutual information](<../01_papers/An explainable approach to fake news detection using PSO and mutual information.pdf>)

**Finding** · The authors report 92.04% average accuracy across their datasets. A selected feature list makes the inputs to decisions easier to inspect.

**Authors’ future work** · Include expert knowledge or user feedback when selecting features.

*See PDF page 12 onward.*

### 6. [Feature selection metrics for text classification](<../01_papers/An Extensive Empirical Study of Feature Selection Metrics for Text Classification.pdf>)

**Finding** · Two highly ranked metrics can fail on the same examples. Bi-Normal Separation paired best with odds ratio for precision and with F1 for recall in this analysis.

**Authors’ future work** · Extend scoring to nonbinary features and other domains, and account for correlations among features.

*See PDF page 15 onward.*

### 7. [Arabic X posts with BERT and BiLSTM](<../01_papers/Arabic_Fake_News_Detection_on_XTwitter_Using_Bi-LSTM_Algorithm_and_BERT_Embedding.pdf>)

**Finding** · Light preprocessing preserved useful language cues. The authors report 0.87 accuracy, 0.88 F1 and 0.96 AUC for the combined model.

**Authors’ future work** · Evaluate larger cross-domain samples, finer truth categories and social diffusion features.

*See PDF page 13 onward.*

### 8. [Hybrid automated misinformation detection](<../01_papers/Automated Detection of Misinformation A Hybrid Approach for Fake News Detection.pdf>)

**Finding** · Logistic regression performed strongly with count and TF-IDF representations across the evaluated datasets.

**Authors’ future work** · Broaden dataset coverage, refine classification and reduce computational costs.

*See PDF page 19 onward.*

### 9. [Behind the Cues](<../01_papers/Behind the cues A benchmarking study for fake news detection.pdf>)

**Finding** · Across five corpora, engineered features yielded up to 95% accuracy. AdaBoost ranked first, with no statistically significant advantage over SVM and bagging.

**Authors’ future work** · Test author, publisher and diffusion features alongside deep learning on larger datasets.

*See PDF page 13 onward.*

### 10. [CroMe](<../01_papers/CroMe_Multimodal_Fake_News_Detection_Using_Cross-Modal_Tri-Transformer_and_Metric_Learning.pdf>)

**Finding** · Text–image fusion and metric learning improved accuracy on Weibo and Weibo-21 but fell slightly behind the strongest comparison on PolitiFact.

**Authors’ future work** · Test transfer across datasets and performance when either text or images are unavailable.

*See PDF page 8 onward.*

### 11. [DAUD for unseen domains](<../01_papers/Cross-Domain Fake News Detection on Unseen Domains via LLM-Based Domain-Aware User Modeling ( etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf>)

**Finding** · Enriching article and user information with an LLM and aligning relationships improved performance over the tested baselines across three domains.

**Authors’ future work** · Study transfer between domains that share no users.

*See PDF page 8 onward.*

### 12. [Explainable transformers across domains](<../01_papers/Cross-Domain_Analysis_of_Fake_News_Detection_With_Explainable_Transformers.pdf>)

**Finding** · Explanation quality varied independently of accuracy. SHAP was more stable on biomedical material, while LIME was sensitive to wording changes in social posts.

**Authors’ future work** · Ask domain experts to evaluate explanations and extend testing across languages and explanation methods.

*See PDF page 11 onward.*

### 13. [COAT for fake reviews](<../01_papers/Cross-Domain_Fake_Review_Detection_via_Orthogonal_Counterfactual_Representations.pdf>)

**Finding** · Counterfactual transformations and feature alignment improved transfer between review domains. This study concerns consumer reviews.

**Authors’ future work** · Test very different domains and reduce the cost of BERT-based word replacement.

*See PDF page 17 onward.*

### 14. [LIAR2 speaker credibility leakage](<../01_papers/Data_Leakage_in_Speaker_Credibility_Features_A_Systematic_Analysis_and_Correction_for_the_LIAR2_Fake_News_Benchmark.pdf>)

**Finding** · Including a statement’s own verdict in speaker statistics leaked its target. Excluding it brought scores close to the training-only reference. Evaluation labels must stay out of deployed features.

**Authors’ future work** · Audit similar label-derived metadata in other corpora and address leakage through justifications.

*See PDF page 13 onward.*

### 15. [Decision thresholds across news domains](<../01_papers/Decision-Threshold Misalignment in Cross-Domain Fake News Detection An Evaluation of Transformer Encoders.pdf>)

**Finding** · Cross-fitted threshold adjustment improved macro-F1 by 0.315 from PolitiFact to GossipCop and only 0.003 in reverse. Part of the loss depended on how scores became decisions.

**Authors’ future work** · Compare calibration and label-shift methods, vary context length and isolate shortcut cues.

*See PDF page 24 onward.*

### 16. [N-gram analysis and machine learning](<../01_papers/Detection of Online Fake News Using N-Gram Analysis and Machine Learning Techniques.pdf>)

**Finding** · Unigrams with a linear SVM gave the best reported accuracy of 92% in this experiment.

**Authors’ future work** · Replicate on additional public datasets including LIAR.

*See PDF page 11 onward.*

### 17. [DRES](<../01_papers/DRES Fake news detection by dynamic representation and ensemble selection.pdf>)

**Finding** · Across three datasets, selecting both the representation and the classifier ensemble for each input helped. Ablations supported both choices.

**Authors’ future work** · Add user and propagation data, improve difficulty estimation and test adversarial LLM-generated examples.

*See PDF page 9 onward.*

### 18. [Hybrid NLP and machine learning](<../01_papers/Enhancing Fake News Detection with a Hybrid NLP-Machine Learning Framework.pdf>)

**Finding** · The authors report promising results combining NLP features with logistic regression and maximum likelihood estimation.

**Authors’ future work** · Test across languages and cultures and add source, image and video evidence.

*See PDF page 10 onward.*

### 19. [Harris Hawks optimization for UAV intrusion detection](<../01_papers/Enhancing the Harris Hawks Optimization Algorithm With Ambush-Based Operators for Feature Selection in UAV-Based Intrusion Detection Systems.pdf>)

**Finding** · The optimizer performed well on the selected high-dimensional and UAV datasets, with weaker results for linear classifiers. This is indirect evidence about feature selection.

**Authors’ future work** · Combine optimizers and evaluate more linear and deep models in other domains.

*See PDF page 21 onward.*

### 20. [UrduFake shared task](<../01_papers/Ensembled Feature Selection for Urdu Fake News Detection.pdf>)

**Finding** · The team combined three feature selectors over character and word n-grams. Its soft-voting submission trailed the shared-task baseline in average macro-F1.

**Authors’ future work** · Investigate subwords, syllables, morphology and other feature selectors.

*See PDF page 7 onward.*

### 21. [Social media stacking](<../01_papers/Fake News Detection on Social Media Using Ensemble Methods.pdf>)

**Finding** · The stacked classifier achieved higher accuracy than the models compared after experimenting with six feature extraction and four feature selection methods.

**Authors’ future work** · Add multimodal evidence, explain decisions and test adversarial training.

*See PDF page 23 onward.*

### 22. [FakeNET stance detection](<../01_papers/Fake news stance detection using selective features and FakeNET.pdf>)

**Finding** · CNN–LSTM with PCA reached 97.8% accuracy on the authors’ headline–body task. Preprocessing and dimensionality reduction helped. This score cannot establish performance on unseen Persian claims.

**Authors’ future work** · Evaluate larger, more complex datasets and combine classical and deep models.

*See PDF page 14 onward.*

### 23. [Malayalam detection with explanations](<../01_papers/Fake_News_and_Offensive_Content_Detection_in_Malayalam_Using_Machine_Learning_Deep_Learning_and_Transformer_Based_Methods_With_XAI.pdf>)

**Finding** · XLM-RoBERTa reached 99.17% F1 for fake news under ten-fold evaluation within one domain. A separate offensive-content task favored mBERT.

**Authors’ future work** · Examine transfer to other domains and interactions between the two tasks.

*See PDF page 30 onward.*

### 24. [FakeNewsNet repository](<../01_papers/FakeNewsNet A Data Repository with News Content, Social Context, and Spatiotemporal Information for Studying Fake News on Social Media.pdf>)

**Finding** · The repository connects stories to social and temporal context. A preliminary analysis found bots more prevalent in the spread of false news.

**Authors’ future work** · Expand fact-checking sources, filter noisy search results and build an integrated research interface.

*See PDF page 16 onward.*

### 25. [Global–local ensemble for AI-generated fake news](<../01_papers/Global-Local_Ensemble_Detector_for_AI-Generated_Fake_News.pdf>)

**Finding** · Combining global and local features beat the reported conventional baselines. The authors also tested older articles published 6–12 years earlier.

**Authors’ future work** · Model temporal dependencies explicitly and incorporate visual information.

*See PDF page 10 onward.*

### 26. [Systematic review of machine and deep learning](<../01_papers/Machine_Learning_and_Deep_Learning_Approaches_for_Fake_News_Detection_A_Systematic_Review_of_Techniques_Challenges_and_Advancements.pdf>)

**Finding** · Recurring limitations include narrow datasets, classification bias, sensitivity to headline and body cues, and difficulty explaining complex models.

**Authors’ future work** · Develop interpretable systems, diversify datasets, improve automatic fact-checking and combine multiple evidence sources.

*See PDF page 23 onward.*

### 27. [TF-IDF, chi-square and ANN](<../01_papers/TF-IDF, chi-square, and ANN machine learning techniques for fake news anomaly detection in online social networks.pdf>)

**Finding** · The authors rank the neural network above SVM and random forest. Their conclusion lists 98.3% precision, 96.7% recall and 98.45% F1. These do not reconcile under the same simple F1 calculation.

**Review note** · No explicit proposal in the conclusion. My recommendation is to verify averaging conventions and reproduce all metrics from held-out predictions before citing the scores.

*See PDF page 9 onward.*

### 28. [Survey of large vision–language models](<../01_papers/The Paradigm Shift A Comprehensive Survey on Large Vision Language Models for Multimodal Fake News Detection ( etc.) (z-library.sk, 1lib.sk, z-lib.sk).pdf>)

**Finding** · The survey distinguishes methods that freeze model parameters from those that tune them. It identifies hallucination and weak grounding as risks even when classification is accurate.

**Authors’ future work** · Measure hallucinations and support for decisions, retrieve relevant background knowledge and check consistency between text and images.

*See PDF page 31 onward.*
