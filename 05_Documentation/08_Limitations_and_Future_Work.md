# Limitations and Future Work

## 1. Data coverage and label provenance

- Only four of the 21 CSV files contain an explicit \`label\` column; the other 17 remain unlabeled in the supervised workflow.
- The presence of an explicit label does not independently validate the original labeling process or ground truth.
- Folder names and filenames must not be used as substitute labels without a defensible, documented provenance process.
- Two PCAP files were inventoried but were not included in the CSV analysis. Packet extraction and integration require a separate workflow.

**Recommended work:** investigate the dataset's labeling documentation and provenance. If additional files can be labeled, use a trusted and documented process and retain record-level source traceability.

## 2. Source independence and evaluation design

Each of the four observed classes is represented by only one original labeled source file. The Step 5 stratified random row split places records from the same source groups in both training and test partitions. Splitting one file into rows or chunks does not create independent capture sessions.

The current metrics therefore describe exploratory within-dataset performance. They do not establish generalization to unseen captures, networks, or collection environments.

**Recommended work:** obtain additional independently collected and labeled source files/captures per class, or identify another defensible independent test source. Design a source/capture-group-aware holdout so no capture contributes records to both training and testing. Until then, retain the explicit caveat in every performance summary.

## 3. Feature-screening limitation

Feature eligibility statistics in Step 5 were computed using the full labeled sample before the train/test split. Although this screening was not target-based, the held-out partition influenced unsupervised feature eligibility decisions.

**Recommended work:** move all data-driven feature screening and preprocessing decisions inside the training workflow. Fit selectors, imputers, encoders, and scalers on training data only, then apply the fitted transformations to validation and test data. Consider a separate validation set or nested evaluation for model selection.

## 4. Missing values and schema differences

The audit recorded 39.5237% missing cells. Missingness may reflect protocol-specific fields, source schema differences, or actual incomplete values. Schema groups also differ structurally.

**Recommended work:** assess missingness feature by feature and source by source. Distinguish structural absence from null values. Justify imputation or feature exclusion by field semantics and training-only evidence; do not replace missing values uniformly with zero.

## 5. Duplicate and anomaly checks

Duplicate detection in Step 2 was performed within chunks, not globally across all files. EDA outlier screening used IQR and is not proof that flagged records are invalid. Correlation does not prove that two fields are semantically interchangeable.

**Recommended work:** if required, conduct a carefully scoped global or cross-chunk duplicate audit, documenting memory and comparison constraints. Review anomalies and duplicate candidates with protocol-aware semantics before changing data.

## 6. Probability-based evaluation

ROC-AUC and PR-AUC were not computed because saved predictions contained hard class labels rather than per-class probabilities for all models.

**Recommended work:** in a future controlled experiment, save class probabilities or decision scores from the fitted pipelines and calculate appropriate one-vs-rest or other multiclass probability metrics, with class definitions and averaging strategy documented.

## 7. Dashboard runtime validation

Nine dashboard logic tests and ten page/selection smoke scenarios were reported as passing. The smoke tests use a lightweight Streamlit API stub and are not browser tests. A real Streamlit browser session remains pending.

**Recommended work:** install dependencies in the target environment, launch the app, navigate all five pages, exercise the sidebar controls, and record the actual runtime result and environment versions.

## 8. Final validation and handoff checklist

- [ ] Re-run revised Steps 1–4 from a clean, documented environment against the original dataset.
- [ ] Reconcile inventory, schema groups, quality totals, EDA sampling, feature inventory, and hashes with the recorded reports.
- [ ] Confirm all report paths and filenames exist in the final repository.
- [ ] Confirm the Step 5 and Step 6 artifacts used by downstream steps are present and mutually consistent.
- [ ] Preserve the source-overlap and label-provenance caveats in notebooks, reports, and dashboard.
- [ ] Run dashboard logic tests and page/selection smoke tests in the target environment.
- [ ] Launch the real Streamlit application and complete manual browser acceptance checks.
- [ ] Record Python/package versions and the final validation date.
- [ ] Confirm the GitHub repository reflects the reviewed final files.

## 9. Final interpretation

The project has produced a structured dataset audit, exploratory analysis, feature-readiness assessment, baseline model comparison, saved-prediction evaluation, and an offline dashboard package. The current model results are useful as an exploratory baseline, but independent-capture generalization remains unestablished. The project must not be described as production-ready until the outstanding data, evaluation, and runtime validation requirements have been addressed.
