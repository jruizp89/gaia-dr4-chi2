# Does “reduced” mean the same thing across Gaia DR4 orbital models?

Independent analysis · Main audit closed on 29 December 2026 · KeplerAudit

Archived on Zenodo as version 0.3.1: [doi:10.5281/zenodo.25876911](https://doi.org/10.5281/zenodo.25876911). The deposit contains the technical note and the six files of [revision 760c674](https://github.com/jruizp89/gaia-dr4-chi2/tree/760c6740ffac97158c3320936f4a0a3b976df9e8).

Run `python check.py` for the original 33-source comparison and `python census.py` for all 1,088 K2A0 solutions. Both checks use Python 3.9 or later, work offline and require only the standard library. They start from reconstructed transit residuals. Neither refits orbits or reproduces the initial extraction from raw CCD data.

For Gaia-14 (source 2421123474787861120), the archive value with jitter is 30.931778. Summing the squared normalized residuals gives 30.932095. With 46 transits and 20 fitted parameters, the nominal reduced value is 1.189696. The independent algebraic check using the same observations and BIC gives a sum of 30.931780.

| Model | Sources | Closest convention in both columns |
|---|---:|---|
| K1A0 | 9 | Reduced |
| K1A2 | 7 | Reduced |
| K1A3 | 7 | Reduced |
| K2A0 | 10 | Sum |

## Prior work and what this check adds

Ricardo Pinho identified the K2A0 statistic with jitter as a sum in his LDS 690 A analysis (https://doi.org/10.5281/zenodo.24962371). River Tamoor Baig examined both fields across 1,088 K2A0 solutions and reported a correlation of about 0.951 between the field with jitter and the number of good along-scan observations (https://doi.org/10.5281/zenodo.25633718). See Pinho’s `gaia_dr4_wave6/REFEREE_W6.md` and Baig’s v1.5.2 `manuscript_ojap_tic34040424/TIC34040424_OJAp_Preview.pdf`, page 2. As Baig also noted, the correlation alone does not establish the normalization.

Here I compare both fields across four model families using derived transit residuals and cross-check the sum with jitter using the BIC from the same fit. The sample does not establish that any published scientific conclusion changes. Examples of studies applying a common threshold across model families would help test that question.

## Full K2A0 check

The two archived fields agree with the corresponding sums in all 1,088 K2A0 solutions in this snapshot. The ten K2A0 sources above are included in this count. These are orbital solutions, not a count of confirmed planets.

| Selection of CCD measurements | Sources | Evidence |
|---|---:|---|
| public | 1,051 | Public selection flags for the primary solutions |
| filter | 36 | Reconstructed from epoch data using the [exoplanet selection procedure](https://arxiv.org/html/2612.02820v1#S3.SS3.SSS1) |
| conditional | 1 | Source 3655232162074696192 required a separate reconstruction using selection information from a different fit for the same star |

The last 37 are supplementary solutions. Agreement is conditional on the reconstructed selections. It does not uniquely identify the unpublished masks. For the last source the initial filter selected 391 CCD measurements instead of 372. The revised selection used 372 measurements in 47 transits.

Across the same 1,088 rows, the Pearson correlation of the archived field with jitter with the good along-scan CCD count is **+0.950599**. After dividing that field by the number of retained transits minus 20 (`n − 20`), the correlation is **−0.291503**. With jitter fitted, the sum is often close to the number of retained transits (`n`) in this sample. In those cases, the ratio is close to `n/(n − 20)`, which decreases as `n` increases. The divisor itself can therefore induce a downward trend. The sign change does not establish a physical effect or invalidate a scientific conclusion.

`k2a0.csv.gz` is a compressed CSV with 88,836 transit rows. Source IDs and transit IDs are strings. Each row repeats the source's mask category, published good CCD count, jitter in mas, BIC and archived fields. The remaining columns identify the transit, its CCD count, estimated uncertainty and residual in mas. Residuals are derived from the published orbital parameters projected onto the scan direction, including perspective where applicable. The check uses errors before any TUWE rescaling.

For each source, `census.py` sums the CCD counts and checks them against `astrometric_n_good_obs_al`. The divisor is the number of retained **transits** minus 20, not the CCD count minus 20. The script recomputes both sums as described below, and separately obtains the sum with jitter as BIC − 20 ln(n) − Σ ln[2π(error² + j²)]. The BIC and residual checks share observations. The census allows a relative discrepancy of 0.02 for each residual sum and 0.0001 for the BIC calculation, with a denominator of max(1, |a|, |b|). In each comparison the nominal reduced alternative must differ by more than 0.1. The original sample uses its own tolerance.

To cross-check the input fields in the [Gaia archive](https://gea.esac.esa.int/archive/), use the following ADQL and follow `solution_origin` to the matching `nss_multiple_orbits` or `nss_multiple_orbits_supp` row for each source. The epoch products used in reconstruction were `EPOCH_ASTROMETRY` and, where available for the relevant solution, `EPOCH_FLAGS_NSS`.

```sql
SELECT source_id, solution_origin, reduced_chi2_with_jitter,
       reduced_chi2_without_jitter
FROM gaiadr4.nss_orbital_alternative_validation_criteria_k2_a0
```

## Original 33-source sample and method

This is a fixed, stratified sample with public observation masks, including controls and special cases. It comprises 22 primary sources and 11 additional checks, spanning 2,942 transits. It is not a random sample or a population estimate. The two-orbit solutions are not necessarily two planets. No inference about orbital validity or published discoveries follows from this comparison alone. A different intended convention or documentation issue is possible. Independent corrections and counterexamples are welcome.

- sources.csv contains Gaia source IDs, model, number of retained transits n, nominal parameter count k, jitter j in mas, BIC and archived reduced_chi2_with_jitter (cj) and reduced_chi2_without_jitter (c0). Read identifiers as strings.
- transits.csv contains transit IDs, estimated errors and observed minus predicted residuals in mas from the orbital reconstruction. These are derived inputs. The reconstruction combined valid CCD measurements by transit using public masks.
- For each source calculate Q = Σ residual² / (error² + j²), then compare Q and Q/(n−k) to the reported statistic. Set j to zero for the second field without refitting. Cross-check Q with the normalized Gaussian likelihood implied by the BIC, assuming mas units. The script uses a 1% relative matching tolerance and reports ambiguous matches as inconclusive.
- Analysis assisted by AI tools. These files are a reproducible arithmetic check, not an official Gaia product or a claim of priority.

## Scope of the final audit

The original 33 and the full two-orbit census cover 1,111 distinct sources after accounting for ten shared sources. The full audit grouped 732,943 CCD measurements into 88,836 transits for K2A0. The supplementary 37 depend on reconstructed selections. For K2A0, divide the stored sums by the number of accepted transits minus 20 to obtain the nominal reduced statistic. The 23 single-orbit controls already include the division.

The change in correlation is descriptive. In the separate impact analysis, the same 730 sources passed the [strict selection](https://arxiv.org/html/2612.02820v1), and the [Canli analysis](https://doi.org/10.5281/zenodo.25579030) retained the tested groups and all 4,000 permutation results. Those downstream tests are outside the two scripts here. We have not demonstrated a change in planetary classification or a physical conclusion. These results have not been endorsed by ESA.

## Citation and licences

Cite the archived note: Ruiz Pallarés, Jaime (2027). *What the Gaia DR4 K2A0 chi-square fields contain*. Version 0.3.1. Zenodo. https://doi.org/10.5281/zenodo.25876911

Licences differ by file, as in the deposit. Text is under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) and code under the MIT License. The three data files adapt ESA Gaia data and are under [CC BY-NC 3.0 IGO](https://creativecommons.org/licenses/by-nc/3.0/igo/). See [LICENSE.md](LICENSE.md).

## Sources

This work uses data from the European Space Agency mission [Gaia](https://www.cosmos.esa.int/gaia), processed by the Gaia Data Processing and Analysis Consortium (DPAC). Funding for DPAC has been provided by national institutions, in particular the institutions participating in the Gaia Multilateral Agreement.

[Gaia archive](https://gea.esac.esa.int/archive/) · [K2A0 field definitions](https://gea.esac.esa.int/archive/documentation/GDR4/Gaia_archive/chap_datamodel/sec_dm_performance_verification/ssec_dm_nss_orbital_alternative_validation_criteria_k2_a0.html) · [Models](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_substellar/ssec_cu4nss_substellar_models.html) · [Processing](https://gea.esac.esa.int/archive/documentation/GDR4/Data_analysis/chap_cu4nss/sec_cu4nss_substellar/ssec_cu4nss_substellar_processing.html)
