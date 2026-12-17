3.5 Multimodal Human–Robot Attraction Modelling

Predictive models address RQ2, the incremental contribution of each modality. Every model is compared with two baselines: a predictor that returns the training-fold mean (or majority class) and a regularised linear or ordinal model that uses only human- and robot-related covariates. The candidate model families are elastic-net regression, random forests, gradient-boosted trees, support vector machines, and explainable boosting machines. Model complexity is matched to the number of independent participants rather than the number of windows; learning curves are used to judge whether a dataset is large enough to support the more flexible models {R25}. The elastic-net estimator, which serves as the main interpretable model, is

$$\hat{\boldsymbol{\beta}}=\underset{\beta_{0},\,\boldsymbol{\beta}}{\arg\min}\;\frac{1}{2n}\sum_{i=1}^{n}\left(y_{i}-\beta_{0}-\mathbf{x}_{i}^{\top}\boldsymbol{\beta}\right)^{2}+\lambda\left[\alpha\left\lVert\boldsymbol{\beta}\right\rVert_{1}+\frac{1-\alpha}{2}\left\lVert\boldsymbol{\beta}\right\rVert_{2}^{2}\right]$$ (#enet)

where $\lambda \ge 0$ controls the overall penalty and $\alpha \in [0,1]$ the balance between the lasso and ridge penalties. Both are tuned in an inner cross-validation loop.

Modalities are combined in three ways. In early fusion, the feature blocks are concatenated before a single model is trained. In late fusion, a separate model is trained for each modality and the predictions are combined as

$$\hat{y}_{ij}=\sum_{m\in\mathcal{M}}w_{m}\,\hat{f}_{m}\!\left(\mathbf{x}^{(m)}_{ij}\right),\qquad w_{m}\ge 0,\quad\sum_{m\in\mathcal{M}}w_{m}=1$$ (#fusion)

where $\hat{f}_{m}$ is the model for modality $m$ and the weights $w_{m}$ are estimated from inner-fold predictions only. Hybrid fusion combines a shared early-fusion model with modality-specific models. This choice of strategies reflects the observation that modalities differ in their structure and that interactions between them are not always captured by additive combination {R35}. All models are evaluated on participants they have not seen, which is the default in the protocol and the main safeguard against the optimistic estimates common in physiological machine learning {N-D1}.
