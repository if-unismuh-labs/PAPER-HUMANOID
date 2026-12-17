3.6 Uncertainty-Aware Attraction Discordance Quantification

The Human–Robot Attraction Discordance Index (HRA-DI) is a candidate computational index of how far a participant's responses depart from what would be expected given that participant's self-reported attraction. It is not a psychological instrument, and a positive value is never read as hidden, romantic, or sexual attraction, deception, or intention. Its components are existing methods. Covariance-based decompositions already separate variance that subjective ratings share with autonomic signals from variance specific to each signal {N-B1}, and Bayesian methods already give an interval for one person's standardised discrepancy relative to a control sample {N-P3}. Agreement models, by contrast, require that both methods measure the same quantity on a common scale {R47}, which is not the case for attraction ratings and physiological signals. The contribution examined here lies in how these components are combined and validated for several heterogeneous response channels, not in any single component.

Let $\mathbf{r}_{i}=(r_{i1},\dots,r_{iM})^{\top}$ denote the standardised responses of participant $i$ on $M$ channels, $s_{i}$ the self-reported attraction, and $\mathbf{c}_{i}$ the covariates, including measured competing constructs such as arousal or anxiety. Because attraction is rated after the session in most datasets, the index is defined at the session level; trial-level versions are used only where attraction is rated trial by trial. The expected response is estimated by a model trained on participants outside the fold $k(i)$ that contains participant $i$, so that the index is never an in-sample residual. The out-of-fold residuals of the training participants give the sample covariance $\mathbf{S}$, which is stabilised by shrinkage toward a scaled identity matrix:

$$\hat{\boldsymbol{\Sigma}}_{\gamma}=(1-\gamma)\,\mathbf{S}+\gamma\,\frac{\operatorname{tr}(\mathbf{S})}{M}\,\mathbf{I}_{M}$$ (#shrink)

with the shrinkage intensity $\gamma \in [0,1]$ estimated from the training data. As a working assumption, which is checked against the empirical residuals, the reference distribution of responses is taken to be

$$\mathbf{r}_{i}\;\mid\;s_{i},\mathbf{c}_{i}\;\sim\;\mathcal{N}_{M}\!\left(\hat{\boldsymbol{\mu}}^{(-k(i))}(s_{i},\mathbf{c}_{i}),\;\hat{\boldsymbol{\Sigma}}_{\gamma}\right)$$ (#refdist)

where $\hat{\boldsymbol{\mu}}^{(-k(i))}$ is the expected response predicted by the out-of-fold model. A directional component is defined for each channel as

$$d_{im}=\hat{\rho}^{(e)}_{m}\,\frac{r_{im}-\hat{\mu}^{(-k(i))}_{m}(s_{i},\mathbf{c}_{i})}{\sqrt{\hat{\Sigma}_{\gamma,mm}}}$$ (#direction)

where $\hat{\rho}^{(e)}_{m}$ is the estimated reliability of the residual score for channel $m$. Multiplying by this reliability shrinks unreliable discrepancies toward zero, in the spirit of regressed true-score estimates, and makes the role of measurement error explicit, as required by the dependence of discrepancy reliability on component reliabilities {N-C1}. The sign of $d_{im}$ shows whether a response is stronger or weaker than the self-report would lead one to expect. The overall magnitude is summarised with a Mahalanobis-type distance,

$$D^{2}_{i}=\left(\mathbf{r}_{i}-\hat{\boldsymbol{\mu}}_{i}\right)^{\top}\hat{\boldsymbol{\Sigma}}_{\gamma}^{-1}\left(\mathbf{r}_{i}-\hat{\boldsymbol{\mu}}_{i}\right)$$ (#magnitude)

with $\hat{\boldsymbol{\mu}}_{i}=\hat{\boldsymbol{\mu}}^{(-k(i))}(s_{i},\mathbf{c}_{i})$. This distance is an established measure and is not claimed as new; it is unsigned, which is why it is always reported together with Eq. (@direction). Uncertainty is propagated by refitting the reference model on $B$ participant-level bootstrap samples of the training participants, giving $D^{2(b)}_{i}$, and by computing the proportion of refits in which the participant's discordance exceeds the empirical $(1-a)$ quantile $q^{(b)}_{1-a}$ of the reference participants:

$$\hat{\pi}_{i}=\frac{1}{B}\sum_{b=1}^{B}\mathbb{I}\!\left[D^{2(b)}_{i}>q^{(b)}_{1-a}\right]$$ (#exceed)

Percentile intervals for $D^{2}_{i}$ and $d_{im}$ are obtained from the same refits.

Whether the index is useful remains an open question. It is compared with simpler alternatives—raw difference scores, residual scores, standardised differences, and the Mahalanobis distance without reliability weighting—in simulations with known ground truth, in split-half reliability analyses, and in tests of sensitivity to measurement error. The index is retained as a contribution only if its reliability reaches a threshold fixed before analysis, its intervals achieve close to nominal coverage in simulation, and it adds information beyond the simpler alternatives; otherwise, the comparison is reported as a methodological finding. Concordance estimates from research on sexual arousal, which differ markedly between men and women, provide an external benchmark for the size of discordance that can be expected {N-P2}. Datasets with only coarse physiological markers, such as pre- and post-session immune measures, can support the index only at the session level and with a single physiological channel {N-D301}.
