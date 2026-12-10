# LUMOS Data

This houses/builds the source data for LUMOS (Lab for University of Melbourne Observational Simulations).

LUMOS consists of three repos:

- [astro-front](https://github.com/08dhuh/astro-front): the frontend web application
- [astro-backend](https://github.com/08dhuh/astro-backend): the backend API
- astro-data: this repository

## Requirements

- Python >= 3.13
- Poetry >= 2.0

---

## Installation & Building the Database

Run these commands in the terminal

```bash
git clone https://github.com/08dhuh/astro-data.git
cd astro-data
poetry install
poetry run python init_db.py
```

## Note

The last command builds the database the backend needs in `data_build/database.db`. Please check for `Hubble redshift data population successful.` message in your terminal. 

To flush dataset and build from scratch, run the following command:

```bash
poetry run python init_db.py --fresh
```

### Data Sources and References

| File | Source |
|---|---|
| `stellar_isochrones/ZAMS.csv` | [1] |
| `stellar_isochrones/isochrones.csv` | [2] |
| `stellar_isochrones/clusters.csv` | [3]; [4]; [5] |
| `stellar_isochrones/cluster_ubv.csv` | [3] |
| `hubble_redshift/galaxies.csv` | [10] |
| `hubble_redshift/spectra.csv` | [6] |
| `hubble_redshift/reference_lines.csv` | [7]; vacuum to air conversion: [8] |

[1] M. J. Pecaut & E. E. Mamajek. (2013). *Intrinsic Colors, Temperatures, and Bolometric Corrections of Pre-main-sequence Stars*, in *The Astrophysical Journal Supplement Series*, Vol. 208, 9. doi:10.1088/0067-0049/208/1/9. Table: E. E. Mamajek, *A Modern Mean Dwarf Stellar Color and Effective Temperature Sequence*, Version 2022.04.16. https://www.pas.rochester.edu/~emamajek/EEM_dwarf_UBVIJHK_colors_Teff.txt.

[2] L. Girardi, A. Bressan, G. Bertelli, & C. Chiosi. (2000). *Evolutionary Tracks and Isochrones for Low- and Intermediate-Mass Stars: From 0.15 to 7 M☉, and from Z=0.0004 to 0.03*, in *Astronomy & Astrophysics Supplement Series*, Vol. 141, 371–383. doi:10.1051/aas:2000126. https://pleiadi.oapd.inaf.it/#data4.

[3] J.-C. Mermilliod. (1995). *The Database for Galactic Open Clusters (BDA)*, in *Information & On-Line Data in Astronomy* (Astrophysics and Space Science Library); eds. D. Egret & M. A. Albrecht, Vol. 203, 127. Kluwer, Dordrecht. doi:10.1007/978-94-011-0397-8_12.

[4] W. S. Dias, B. S. Alessi, A. Moitinho, & J. R. D. Lépine. (2002). *New Catalogue of Optically Visible Open Clusters and Candidates*, in *Astronomy & Astrophysics*, Vol. 389, 871–873. doi:10.1051/0004-6361:20020668. VizieR catalogue B/ocl.

[5] G. Lyngå. (1987). *Catalogue of Open Cluster Data*. 5th edition, Lund Observatory. VizieR catalogue VII/92A.

[6] R. C. Kennicutt, Jr. (1992). *A Spectrophotometric Atlas of Galaxies*, in *The Astrophysical Journal Supplement Series*, Vol. 79, 255–284. doi:10.1086/191653.

[7] Sloan Digital Sky Survey. (n.d.). *Table of Spectral Lines Used in SDSS: Reference Wavelengths, in Vacuum, Used in spectro1d*. https://classic.sdss.org/dr6/algorithms/linestable.php.

[8] D. C. Morton. (2000). *Atomic Data for Resonance Absorption Lines. II. Wavelengths Longward of the Lyman Limit for Heavy Elements*, in *The Astrophysical Journal Supplement Series*, Vol. 130, 403–436. doi:10.1086/317349.

[9] G. Snyder & L. Marschall. (n.d.). *VIREO: The Virtual Educational Observatory. Software Reference Guide* (Document SM 20: Circ. Version 1.0; VIREO Version 1.410). CLEA Project, Department of Physics, Gettysburg College.

[10] M. Wenger, F. Ochsenbein, D. Egret, P. Dubois, F. Bonnarel, S. Borde, F. Genova, G. Jasniewicz, S. Laloë, S. Lesteven, & R. Monier. (2000). *The SIMBAD Astronomical Database: The CDS Reference Database for Astronomical Objects*, in *Astronomy & Astrophysics Supplement Series*, Vol. 143, 9–22. doi:10.1051/aas:2000332.
