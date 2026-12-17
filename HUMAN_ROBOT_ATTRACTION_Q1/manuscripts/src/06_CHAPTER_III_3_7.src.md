3.7 Explainable Learning and Statistical Analysis

Associations between attraction and the other measures (RQ1) are estimated with linear mixed-effects models that account for repeated observations within participants:

$$y_{ij}=\beta_{0}+\mathbf{x}_{ij}^{\top}\boldsymbol{\beta}+u_{0i}+\varepsilon_{ij},\qquad u_{0i}\sim\mathcal{N}\!\left(0,\tau^{2}\right),\quad\varepsilon_{ij}\sim\mathcal{N}\!\left(0,\sigma^{2}\right)$$ (#lmm)

where $u_{0i}$ is a participant-specific random intercept. Random slopes are added when the number of observations per participant supports them. For datasets with one observation per participant, the model reduces to ordinary regression. Effect sizes are reported with confidence intervals, and the false discovery rate is controlled across the family of tests within each research question.

Model predictions are explained with Shapley values, which distribute a prediction among the features according to their average marginal contribution {R38}. For model $f$, feature set $\mathcal{F}$, and value function $v_{\mathbf{x}}$, the attribution of feature $k$ is

$$\phi_{k}(f,\mathbf{x})=\sum_{S\subseteq\mathcal{F}\setminus\{k\}}\frac{|S|!\,\left(|\mathcal{F}|-|S|-1\right)!}{|\mathcal{F}|!}\left[v_{\mathbf{x}}\!\left(S\cup\{k\}\right)-v_{\mathbf{x}}(S)\right]$$ (#shapley)

Interaction values are computed for tree-based models to examine cross-modal interactions (RQ5), and heterogeneity is described by grouping participants according to their attribution profiles. Shapley-based explanations can fail in ways that mislead users {R36}, so attributions are read as descriptions of what a model relies on, not as causal mechanisms, and they are compared across folds and model families before being interpreted.

Where the data permit, a discriminant analysis tests whether the measured responses separate attraction from competing constructs (arousal, anxiety, stress, novelty, and engagement). Models that predict attraction are compared with models that predict each competing construct from the same features. Given that autonomic responses show little specificity across emotion categories {N-P4}, the expected outcome is partial separation at best, and this analysis is reported as conditional on the availability of the competing measures.
