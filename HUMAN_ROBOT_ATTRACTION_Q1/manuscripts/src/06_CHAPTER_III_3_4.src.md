3.4 Physiological Signal Processing and Feature Engineering

Signal processing follows published guidelines for each signal type. For cardiac measures, the guideline for heart-period and heart-rate-variability research recommends electrocardiography over photoplethysmography where both are available, semi-automated beat detection followed by visual inspection, and transparent reporting of how artefacts and ectopic beats are edited {N-A1}. Time-domain variability indices such as the root mean square of successive differences are computed only from segments that meet a predefined artefact threshold. For electrodermal activity, recordings from wearable devices are checked for loss of electrode contact and for movement artefacts, and model-based decomposition into tonic and phasic components is preferred over simple peak counting {N-A2}. For datasets that supply only pre- and post-session markers, such as salivary immunoglobulin A, the marker is analysed as a change score at the session level, and no within-session dynamics are inferred.

Physiological features are expressed relative to each participant's own baseline. For channel $c$ of participant $i$ in observation $j$,

$$\Delta x_{ijc}=x_{ijc}-\bar{x}^{\,\mathrm{base}}_{ic}$$ (#baseline)

where $\bar{x}^{\,\mathrm{base}}_{ic}$ is the mean of the participant's baseline or rest period. When a dataset contains no baseline, the raw value is used and this is recorded in the construct dictionary. Features are then standardised with statistics computed on the training participants of the current fold only,

$$z_{ijc}=\frac{\Delta x_{ijc}-\hat{\mu}^{(-k)}_{c}}{\hat{\sigma}^{(-k)}_{c}}$$ (#zscore)

where $\hat{\mu}^{(-k)}_{c}$ and $\hat{\sigma}^{(-k)}_{c}$ are the mean and standard deviation of channel $c$ among participants outside test fold $k$. This prevents information from test participants from reaching the model through the scaling step. Continuous signals are segmented into non-overlapping windows, and all windows from a participant are kept in the same fold. Window length is fixed in advance for each dataset and varied only in the robustness analyses of Section 3.8.
