# Decisions log
- V1 scope = soil disease-risk prediction only. Crop/pesticide/seed recommendations are V2+.
- Sequencing: start with amplicon (16S + ITS). Reason: lower cost and better soil taxa coverage than shotgun.
- Environment: conda (Miniforge), because the bioinformatics stack requires it. A separate QIIME2 env will come in Module 3.
