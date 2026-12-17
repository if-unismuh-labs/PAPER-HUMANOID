3.8 Experimental Protocol, Robustness, and Generalization

Performance is estimated with grouped cross-validation in which the sets of participants in the $K$ test folds are disjoint:

$$\hat{\mathcal{M}}=\frac{1}{K}\sum_{k=1}^{K}\mathcal{M}\!\left(\hat{f}^{(-k)},\mathcal{D}_{k}\right),\qquad\mathcal{I}_{k}\cap\mathcal{I}_{k'}=\varnothing\quad(k\neq k')$$ (#gcv)

where $\hat{f}^{(-k)}$ is trained without fold $k$, $\mathcal{D}_{k}$ is the test fold, and $\mathcal{I}_{k}$ is its set of participants. All preprocessing, feature selection, and tuning are nested inside the training folds. This design addresses the forms of leakage found across many fields of machine-learning-based science, including leakage through preprocessing and through non-independent observations {R24}. Continuous outcomes are evaluated with mean absolute error, root mean squared error, and the coefficient of determination; ordinal and binary outcomes with balanced accuracy and the area under the receiver operating characteristic curve.

The incremental contribution of modality $m$ (RQ2) is the change in performance when its feature block $\mathcal{F}_{m}$ is removed:

$$\Delta_{m}=\hat{\mathcal{M}}(\mathcal{F})-\hat{\mathcal{M}}\!\left(\mathcal{F}\setminus\mathcal{F}_{m}\right)$$ (#delta)

computed on the same folds for both models so that the comparison is paired. Uncertainty for $\Delta_{m}$ and for every other performance statistic $\theta$ is obtained with a cluster bootstrap that resamples participants, not windows, $B$ times:

$$\mathrm{CI}_{1-a}(\theta)=\left[\hat{\theta}^{*}_{(a/2)},\;\hat{\theta}^{*}_{(1-a/2)}\right]$$ (#ci)

where $\hat{\theta}^{*}_{(q)}$ is the $q$ quantile of the bootstrap distribution. Prediction intervals for individual participants are produced with conformal prediction, which guarantees marginal coverage without distributional assumptions {R48}. Because the effective sample size behind an individual prediction can be much smaller than the size of the training sample {R26}, individual-level results are presented with these intervals.

Robustness (RQ6) is examined by adding noise to the input signals, removing whole modalities, changing the window length, and repeating the analysis with different random seeds and fold assignments. Generalisation across studies is tested with leave-one-study-out evaluation only for datasets whose attraction measures pass the harmonisation checks in Section 3.3; models for physiological data have rarely been tested on fully unseen datasets {N-D1}, and this test is reported whenever it is possible. Few attraction instruments overlap among the datasets in Table 1, so this test may be possible only for a subset of them; its outcome is reported regardless of direction.
