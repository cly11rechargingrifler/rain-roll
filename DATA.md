# Data dictionary

All tables are CSV with a header row. Dates use YYYYMMDD. IA, NC and OK denote Iowa, North Carolina and Oklahoma. Time indices count minutes from the start of an instrument day. High rain rate is at least 5 mm/h. Low is at least 0.5 and below 5 mm/h.

| File in data/ | Contents and use |
|---|---|
| archives.csv | Exact NASA archive names, SHA-256 and DOI for the nine instrument-days in Table 3 |
| ring.csv | 2,256 selected minutes, annulus rain rate in mm/h, drop counts and impulse-weight summaries |
| spectra.csv | Regional instrument-day and band totals of (D³v)² by 0.25 mm bin, with D in mm and v in m/s |
| slots.csv | 48 mm plates, gap g and diameter D in mm, Q in mm⁴, errors as fractions for Fig. 3. NaN indicates an unavailable comparison |
| refined.csv | Table 2 and Fig. 4. D in mm, fine_Q in mm⁴, err and risk as fractions. Infinite risk triggers automatic referral |
| regions.csv, blocks.csv | Regional transfer and ten-minute block summaries for Fig. 5. Relative errors are fractions |
| aligned.csv | Alternative training spectra. RE_pct is a percentage |
| geometry.csv | Q in mm⁴ for four plates and 23 diameters |
| windows.csv | Minute roll RMS in degrees in uppercase fields, sums of squared angular impulses in (N m s)² in lowercase fields. A denotes unequal slots, B equal slots. Suffixes denote plate width in mm |
| comparison.csv | Predicted, impulse and RMS ratios for Fig. 6 and disaggregated comparisons |
| order.csv | Minute RMS in degrees for each wide-slot position, followed by squared-impulse sums. Position 4 is the nominal unequal 42 mm plate |
| contrast.csv, omit.csv | Slot contrasts in percent for all groups and date omissions. n counts minute-orientation records. The two final pooled summaries are exploratory |
| coeff.csv, pairs.csv | Mean-square response coefficients in degrees squared and pairwise extrema for Eq. (20) and Fig. 7. Column order c, x, y, xx, xy, yy corresponds to 1, a, b, a², ab, b² |
| laws.csv, roots.csv | Ellipsoidal RMS in degrees, percentage contrasts and diagonal crossings for Fig. 8 and the 48 mm comparison. The lambda field is η in the manuscript. An empty root field means no interior crossing |
| hits.csv | Impact counts and squared angular impulse totals used in Section 6.2 |

The same records are reused across orientations, outlines and post hoc sensitivity tests. The labels sphere and ellipse refer to projected footprints. The observed camera widths enter only the latter. The parameter η describes a common transmission law with no probability distribution.

Reference outlines include geometry derived from the [Crazyflie data sheet](https://www.bitcraze.io/documentation/hardware/crazyflie_2_1/crazyflie_2_1-datasheet.pdf) and [CF2 mesh](https://github.com/utiasDSL/gym-pybullet-drones/blob/main/gym_pybullet_drones/assets/cf2.dae). The original drawing and mesh are not distributed here.
