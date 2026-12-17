3.3 Construct Validation and Cross-Study Harmonization

Attraction is defined here as the evaluative pull toward a partner on a specified dimension, and only instruments that measure it directly are treated as attraction measures. The main instruments are the interpersonal attraction scale with its social, physical, and task dimensions {R44} and, for intimacy-related responses, the receptivity scale for intimacy with robots {R03}. Constructs that are related to attraction but not equivalent to it are coded separately: anthropomorphism {R21}, likeability {N-K1}, engagement {R32}, trust, arousal, anxiety, and loneliness {R04}. Attributing mental capacities to a robot is not the same as perceiving it as human-like in form {R19}, and the two are kept apart where a dataset allows it. Every variable is entered in a construct dictionary that records its instrument, items, response scale, and construct label, so that no rating of liking, trust, or arousal is silently relabelled as attraction.

Internal consistency is estimated with coefficient omega rather than coefficient alpha. Omega computed from a correctly specified model is unbiased, whereas the unidimensional form is biased upward when error correlations or additional dimensions are left out of the model {R46}. For a scale with $Q$ items, loadings $\lambda_q$, and residual (co)variances $\theta_{qq'}$, omega is estimated as

$$\omega=\frac{\left(\sum_{q=1}^{Q}\lambda_{q}\right)^{2}}{\left(\sum_{q=1}^{Q}\lambda_{q}\right)^{2}+\sum_{q=1}^{Q}\theta_{qq}+2\sum_{q<q'}\theta_{qq'}}$$ (#omega)

where the last term is included only when residual covariances are modelled. Associations between measures with imperfect reliability are reported both as observed correlations and after the classical correction for attenuation,

$$r^{*}_{xy}=\frac{r_{xy}}{\sqrt{\hat{\rho}_{xx}\,\hat{\rho}_{yy}}}$$ (#disatt)

with $\hat{\rho}_{xx}$ and $\hat{\rho}_{yy}$ the estimated reliabilities. Corrected values are always shown with their uncorrected counterparts and with intervals, because the correction amplifies sampling error when reliabilities are low. The same concern applies to any score built from the difference between two measures, whose reliability depends on the reliabilities of its components and on the correlation between them {N-C1}. This result directly constrains the discordance analyses in Section 3.6.

Construct harmonisation across datasets is attempted only when instruments overlap. Before any comparison across studies, measurement invariance is tested; with few groups, multi-group confirmatory factor analysis is used, and alignment is considered when the number of groups is larger {R45}. Where invariance cannot be tested or is rejected, datasets are compared only in terms of the direction and relative size of effects, not their raw values.
