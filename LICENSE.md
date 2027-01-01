# Licences by file

Jaime Ruiz Pallarés · Same terms by type of material as the Zenodo deposit, version 0.3.1 ([doi:10.5281/zenodo.25876911](https://doi.org/10.5281/zenodo.25876911))

This repository combines original work by the author with adapted data from the ESA Gaia mission. Each file keeps the licence listed below. No licence covers ESA logos, imagery or publications by other authors, and none is needed for this repository.

| Files | Licence | Rights holder and conditions |
|---|---|---|
| `README.md`, `LICENSE.md` | [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) | © 2026 Jaime Ruiz Pallarés. Credit the author and the note as shown in the README. |
| `check.py`, `census.py` | MIT License, full text below | © 2026 Jaime Ruiz Pallarés. |
| `sources.csv`, `transits.csv`, `k2a0.csv.gz` | [Creative Commons Attribution-NonCommercial 3.0 IGO (CC BY-NC 3.0 IGO)](https://creativecommons.org/licenses/by-nc/3.0/igo/) | Adapted Gaia data. Credit ESA/Gaia/DPAC. Same terms as the source data. |

## Adapted Gaia data

The [Gaia data licence](https://www.cosmos.esa.int/web/gaia-users/license) states that Gaia data are distributed under CC BY-NC 3.0 IGO. The [terms and conditions for data in the ESA space science archives](https://www.cosmos.esa.int/web/esdc/terms-and-conditions) require proper acknowledgement. Commercial use needs prior authorisation from ESA. The data must not be used to state or imply ESA endorsement. The [Gaia DR4 credit and citation instructions](https://gea.esac.esa.int/archive/documentation/GDR4/Miscellaneous/sec_credit_and_citation_instructions/) state that the data are open and free to use, provided credit is given to ESA/Gaia/DPAC.

The three data files are adaptations as defined by that licence. The following changes were made to the archive products.

- Rows and columns were selected from `gaiadr4.nss_orbital_alternative_validation_criteria_k2_a0`, the orbital solution tables and the epoch astrometry products.
- Transit residuals were reconstructed from the published orbital parameters projected onto the scan direction. CCD measurements were combined by transit.
- Selection labels were added for each solution. Values were reformatted as CSV.

These files are not official Gaia products. ESA has not reviewed or endorsed this analysis. Use them under CC BY-NC 3.0 IGO and the ESA terms above.

## Prior work cited but not included

The Zenodo records of Ricardo Pinho ([10.5281/zenodo.24962371](https://doi.org/10.5281/zenodo.24962371)) and River Tamoor Baig ([10.5281/zenodo.25633718](https://doi.org/10.5281/zenodo.25633718)) list CC BY 4.0 in their public metadata. This repository cites them by DOI and summarises their findings. It bundles none of their files. Their licences apply only to their own works.

## MIT License

Copyright (c) 2026 Jaime Ruiz Pallarés

Permission is hereby granted, free of charge, to any person obtaining a copy of this software and associated documentation files (the "Software"), to deal in the Software without restriction, including without limitation the rights to use, copy, modify, merge, publish, distribute, sublicense, and/or sell copies of the Software, and to permit persons to whom the Software is furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY, FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM, OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE SOFTWARE.
