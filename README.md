# isosteric_enthalpy

**Isosteric enthalpy of adsorption from adsorption isotherms measured at different temperatures, step by step.**

`isosteric_enthalpy.py` calculates the isosteric enthalpy of adsorption, −ΔH<sub>st</sub>, from two or more
adsorption isotherms of the same adsorbate measured at different temperatures. It uses the Clausius–Clapeyron
equation at constant amount adsorbed *n*:

```
ln p = −(ΔH_st / R) · (1/T) + constant        (n = constant)
```

It works for any adsorbate (water vapour, CO2, N2, O2, CH4, H2, ...) and any adsorbent, in the units you already
use. The usual "by hand" procedure (read on each isotherm the pressure that corresponds to a given loading, plot
ln p vs 1/T, take the slope, repeat for every loading) is fully automated. Every intermediate step is shown as a
figure or a table, so it can be checked, and everything is saved in one Excel file.

## Key features

- Reads the isotherms from an Excel (`.xlsx`) or text (`.csv`) file. Isotherms can have different numbers of
  points and different pressure ranges, and there can be any number of them (at least two).
- You choose the units of pressure, loading and temperature.
- Nine ways to obtain the pressure at constant loading on each isotherm: PCHIP interpolation, linear
  interpolation, GAB (water only), single-site Langmuir, dual-site Langmuir (DSL), Langmuir and DSL with saturation
  capacities shared by all isotherms, and global Langmuir and DSL with temperature-dependent affinity, fitted to all
  isotherms at once.
- Checks at every step: raw data, quality of each interpolation or fit (residuals or leave-one-out test), loading
  range actually used, interpolated isosteres, Clausius–Clapeyron lines with R², final result with standard errors.
- Comparison of all methods in one figure (useful for the Supporting Information).
- Langmuir and dual-site Langmuir parameters (n<sub>sat</sub>, b, −ΔG, −ΔS, −ΔH of each site) in six variants, in
  a table ready for the Supporting Information, and a van 't Hoff plot.
- Comparison with the enthalpy of vaporization of water (temperature dependent), a reference phase-change enthalpy
  of other common gases (CO2, N2, O2, Ar, CH4, H2), or your own value.
- A window opens to choose the input file; results are saved next to it.

## Files in this repository

| File | What it is |
|---|---|
| `isosteric_enthalpy.py` | the script. The full documentation is also at the top of the file. |
| `isotherm_template.xlsx` | empty template for your data: sheets `instructions`, `wide`, `long` |
| `example_data.xlsx` | **synthetic** water isotherms (4 temperatures) for testing the script with the default settings |

## Installation for dummies (Windows, with PyCharm)

0. If you don't have it, download and install **PyCharm** (the free version is enough):
   https://www.jetbrains.com/pycharm/download/

1. **Create and open the project in PyCharm.**
   - Open PyCharm and create a **new project**. You can name it `isosteric_enthalpy`. Leave the default settings:
     PyCharm creates a virtual environment (`.venv`) for you.
   - On the top left you'll see something that looks like a folder (the project folder).
   - **Right-click** on it → **New → Python File**. Name it `isosteric_enthalpy.py` and press **Enter**.
     Do *not* put it inside the `.venv` folder: right-click on the project folder itself.
   - Copy and paste the entire script into the text area that appears.
   - **File → Save All**.

2. **Install the required packages** (only the first time).
   - Open the **Terminal** in PyCharm (icon `>_` on the bottom left, or *View → Tool Windows → Terminal*).
   - Check that the line starts with `(.venv)`. Then type (or copy-paste) and press Enter:
     ```
     python -m pip install numpy pandas scipy matplotlib openpyxl
     ```
   - Wait until you read `Successfully installed ...`.
   - If the line does **not** start with `(.venv)`, use instead:
     ```
     .venv\Scripts\python -m pip install numpy pandas scipy matplotlib openpyxl
     ```
     (on Mac/Linux: `.venv/bin/python -m pip install ...`)
   - If you skip this step you will get an error like `ModuleNotFoundError: No module named 'numpy'`: just do this
     step and run again.

3. **Test it** (optional, 1 minute): click the green **"Play"** button (top right), choose `example_data.xlsx`
   in the window that opens, and close each figure to go on. If you reach the end without red error messages,
   everything is installed correctly.

Requirements: Python ≥ 3.8 with numpy, pandas, scipy, matplotlib, openpyxl (tkinter, used for the
file-selection window, is included in the standard Python for Windows).

## Quick guide

**Step 1 – Put your isotherms in an Excel file.**
- Open `isotherm_template.xlsx` and go to the sheet `wide`.
- For each isotherm use two columns: pressure and loading (amount adsorbed).
- Column titles: `p_<T>` and `n_<T>`, where `<T>` is the temperature of that isotherm, number only.
  Example with isotherms at 25, 40 and 55 °C: `p_25 | n_25 | p_40 | n_40 | p_55 | n_55`.
  More isotherms: add more pairs (`p_70 | n_70` ...). At least two isotherms are needed.
- Below the titles: only numbers (no units, no text). Isotherms can have different numbers of points.
- All isotherms must use the same units (e.g. all pressures in mbar, all loadings in mmol/g).
- Save the file with any name, in any folder (the results will be saved in the same folder).

Details and the alternative "long" layout: see [Input file](#input-file).

**Step 2 – Tell the script your units and what you want: section `1. SETTINGS`.**
Open `isosteric_enthalpy.py` in PyCharm and scroll down past the long documentation text: the code starts with
`1. SETTINGS`. Change only what comes after the `=` sign (keep the quotes `""` where they are):

| Setting | What to write |
|---|---|
| `TEMPERATURE_UNIT` | unit of the temperatures in the column titles: `"C"` or `"K"` |
| `PRESSURE_UNIT` | unit of your pressures, e.g. `"mbar"`, `"kPa"`, `"bar"`, `"torr"` |
| `LOADING_UNIT` | unit of your loadings, e.g. `"mmol/g"`, `"kg/kg"`, `"cm3/g"` (used for labels) |
| `ADSORBATE` | your gas: `"H2O"`, `"CO2"`, `"N2"`, `"O2"`, `"Ar"`, `"CH4"`, `"H2"` (or `"custom"`, or `None`) |
| `METHOD` | how the isotherms are interpolated. Start with `"pchip"` (works for any isotherm); figure 6 anyway shows the result with all the other methods |

Leave everything else as it is the first time. Save (*File → Save All*).

**Step 3 – Run it.** Click the green **"Play"** button (top right) and choose your Excel file in the window that
opens (if you don't see it, it may be hidden behind PyCharm). The figures open one at a time: look at each one and
**close its window** to go to the next step (some PyCharm versions show them in a *Plots* panel on the side
instead: just scroll them). Tables are printed in the *Run* panel at the bottom.

**Step 4 – Check the steps** (one look at each figure is enough):

| Figure | What to look at |
|---|---|
| `1_raw_data` | are the temperatures right? are all the points there? |
| `2_fit_check` | do the curves follow the points? are the errors (right panel) small? |
| `3_loading_range` | loadings where −ΔH<sub>st</sub> is calculated (only where *all* isotherms have data) |
| `4_isosteres` | ln p vs 1/T: the points of each colour should lie on their straight line |
| `5_isosteric_enthalpy` | **the result**: −ΔH<sub>st</sub> vs loading |
| `6_method_comparison` | the same result with all methods: where they agree, the result is robust |
| `7_vant_Hoff` | Langmuir/DSL parameters (only if you need them) |

**Step 5 – Find the results** in the folder of your Excel file:
- `<your file name>_isosteric_enthalpy.xlsx`: sheet `results` = −ΔH<sub>st</sub> vs loading (plus all the
  intermediate steps in the other sheets, see [Output](#output));
- folder `<your file name>_figures`: the 7 figures as PNG files.

**Step 6 – Change something and run again** (only if needed), always in `1. SETTINGS`:

| If you want... | write |
|---|---|
| to remove an outlier | `EXCLUDE = [(25, 0.312)]` (temperature, loading) |
| −ΔH<sub>st</sub> only in a loading range | `LOADING_MIN = ...` and `LOADING_MAX = ...` |
| −ΔH<sub>st</sub> at specific loadings | `LOADING_LIST = [0.5, 1.0, 1.5]` |
| another interpolation method | `METHOD = "dsl"` (see [Methods](#methods)) |
| the figures without opening the windows | `SHOW_PLOTS = False` |

Then click "Play" again.

**For a paper:** figure 5 (or the sheet `results`) is the result; figure 6 and the sheet `method_comparison` show
that the result does not depend on the interpolation method (Supporting Information); the sheet
`SI_langmuir_parameters` has the Langmuir/DSL parameters (−ΔH, −ΔS, n<sub>sat</sub> of each site) ready for a table.

## Input file

Excel (`.xlsx`, `.xls`, `.xlsm`) or text (`.csv`, comma or semicolon separated). One sheet is read: the one named in
`SHEET`, or (`SHEET = None`) the first sheet that contains data, skipping sheets named `instructions` or `about`.
Empty cells and rows with p ≤ 0 or n ≤ 0 are ignored. Two layouts are recognized automatically.

**a) Wide layout:** one *pair* of columns per isotherm. Column titles: `p_<T>` for pressure and `n_<T>` for loading,
where `<T>` is the temperature of that isotherm (number only, in `TEMPERATURE_UNIT`).

| p_25 | n_25 | p_40 | n_40 | p_55 | n_55 |
|---|---|---|---|---|---|
| 0.50 | 0.012 | 0.80 | 0.010 | 1.10 | 0.008 |
| ... | ... | ... | ... | ... | ... |

- Isotherms can have different numbers of points: leave the rest of the column empty.
- Decimal temperatures are fine: `p_37.5` / `n_37.5`. `q_<T>`, `x_<T>` or `X_<T>` are also accepted instead of `n_<T>`.
- The **first number** in the title must be the temperature: write `n_25`, not `n_H2O_25` (the 2 of H2O would be
  read as the temperature).

**b) Long layout:** three columns, isotherms one below the other, in this order: temperature, pressure, loading
(column titles are free).

| T | p | n |
|---|---|---|
| 25 | 0.50 | 0.012 |
| 25 | 0.90 | 0.020 |
| 40 | 0.80 | 0.010 |
| ... | ... | ... |

**Units** (the same for all isotherms; set them in `1. SETTINGS`):

| Quantity | Setting | Allowed values |
|---|---|---|
| Temperature | `TEMPERATURE_UNIT` | `"C"` (°C) or `"K"` |
| Pressure (equilibrium pressure of the adsorbate) | `PRESSURE_UNIT` | `"Pa"`, `"kPa"`, `"MPa"`, `"mbar"`, `"hPa"`, `"bar"`, `"torr"`, `"mmHg"`, `"atm"`, `"psi"` |
| Loading (amount adsorbed) | `LOADING_UNIT` | any text, e.g. `"mmol/g"`, `"mol/kg"`, `"kg/kg"`, `"g/g"`, `"mg/g"`, `"wt%"`, `"cm3/g"` |

The isosteric enthalpy does not depend on the loading unit. The unit is used for labels and, when it is one of
those listed, to also give saturation capacities in mmol/g.

## Settings

| Setting | Meaning |
|---|---|
| `INPUT_FILE` | `None` = a window opens to choose the file; or the full path, e.g. `r"C:\data\iso.xlsx"` |
| `SHEET` | `None` = first sheet with data; or the sheet name, e.g. `"wide"` |
| `TEMPERATURE_UNIT`, `PRESSURE_UNIT`, `LOADING_UNIT` | units of the data (see above) |
| `ADSORBATE` | `"H2O"`, `"CO2"`, `"N2"`, `"O2"`, `"Ar"`, `"CH4"`, `"H2"`, `"custom"` or `None`. Selects the molar mass (−ΔH<sub>st</sub> also in kJ per kg of adsorbate, capacities in mmol/g) and the reference enthalpy drawn for comparison |
| `CUSTOM_ADSORBATE` | name, molar mass (g/mol) and reference enthalpy (kJ/mol) of your own adsorbate, used with `ADSORBATE = "custom"` |
| `METHOD` | how p at constant loading is obtained (see [Methods](#methods)) |
| `FIX_NSAT_FROM_GLOBAL_FIT` | only for `"langmuir"` and `"dsl"`: `True` = saturation capacities taken from the global fit and kept fixed, only the b of each isotherm are fitted |
| `LOADING_MIN`, `LOADING_MAX` | loading range for −ΔH<sub>st</sub> (`None` = range covered by all isotherms) |
| `N_POINTS` | number of equally spaced loadings in that range |
| `LOADING_LIST` | or an explicit list of loadings, e.g. `[0.5, 1.0, 1.5]` (has priority) |
| `EXCLUDE` | outliers to remove, as (temperature, loading) pairs exactly as in the data, e.g. `[(25, 0.312)]` |
| `T_REFERENCE_H2O` | water only: temperature of the enthalpy of vaporization (`None` = mean temperature) |
| `COMPARE_METHODS` | `True` = −ΔH<sub>st</sub> also calculated with all the other methods (figure 6) |
| `R2_MIN_FOR_COMPARISON_PLOT` | models whose fit to the isotherms is worse than this are not drawn in figure 6 (they stay in the table) |
| `LANGMUIR_SI_PARAMETERS` | `True` = always calculate the six sets of Langmuir/DSL parameters |
| `SAVE_EXCEL` | `True` = save all the steps in an Excel file |
| `SHOW_PLOTS` | `True` = open each figure; `False` = only save the PNG files |

## Methods

All methods work on ln p as a function of loading *n*, isotherm by isotherm.

| `METHOD` | What it does |
|---|---|
| `"pchip"` (default) | Piecewise Cubic Hermite Interpolating Polynomial: a smooth curve through all measured points that never oscillates between them. No physical model. |
| `"linear"` | straight segments between consecutive points |
| `"gab"` | Guggenheim–Anderson–de Boer model, **water only**: n = n<sub>m</sub>·C·K·a<sub>w</sub> / [(1 − K·a<sub>w</sub>)(1 − K·a<sub>w</sub> + C·K·a<sub>w</sub>)], a<sub>w</sub> = p/p<sub>sat</sub>(T) (Buck equation). For type II/III water isotherms. |
| `"langmuir"` | single-site Langmuir fitted to each isotherm: n = n<sub>sat</sub>·b·p/(1 + b·p) |
| `"dsl"` | dual-site Langmuir fitted to each isotherm: n = n<sub>sat,1</sub>·b<sub>1</sub>·p/(1 + b<sub>1</sub>·p) + n<sub>sat,2</sub>·b<sub>2</sub>·p/(1 + b<sub>2</sub>·p) |
| `"langmuir_shared_nsat"`, `"dsl_shared_nsat"` | the same models fitted to **all** isotherms at once (one simultaneous fit): n<sub>sat,i</sub> common to all temperatures, b<sub>i</sub> free at each temperature. No assumption on how b depends on T, so the van 't Hoff plot of the b (figure 7) is an independent check |
| `"langmuir_global"`, `"dsl_global"` | the same models fitted to **all** isotherms at once: n<sub>sat,i</sub> common to all temperatures and b<sub>i</sub>(T) = exp(ΔS<sub>i</sub>/R)·exp(−ΔH<sub>i</sub>/RT)/p<sub>0</sub>, p<sub>0</sub> = 1 bar (3 or 6 parameters in all) |

- Langmuir-type models describe type I isotherms (zeolites, MOFs, activated carbons, ...). They cannot describe the
  upturn of type II/III isotherms at high relative pressure: if R² of the fit is low, use `pchip` (or `gab` for
  water). In the Langmuir models site 1 is the site with the larger b (higher affinity).
- From the least to the most constrained: `"dsl"` (everything free for each isotherm), `"dsl"` with
  `FIX_NSAT_FROM_GLOBAL_FIT = True` (n<sub>sat</sub> from the global fit, then fixed), `"dsl_shared_nsat"`,
  `"dsl_global"`. The same holds for the single-site Langmuir.
- Quality check: with `pchip` and `linear`, a leave-one-out test (each internal point is removed and predicted from
  the others; large errors = points too sparse or an outlier). With the models, the residual of the fit.
- Always look at the method comparison (figure 6): where the curves coincide, the result does not depend on the
  method. Judge a model by R² of its fit to the **isotherms** (in the legend), not by how well the isosteres are
  aligned: a wrong model can give perfectly straight isosteres and a wrong enthalpy.

## Reference enthalpies

Drawn as a horizontal line and subtracted in the results ("−ΔH<sub>st</sub> − ΔH<sub>ref</sub>"; for water this is
the net isosteric enthalpy).

| `ADSORBATE` | Reference | kJ/mol |
|---|---|---|
| `"H2O"` | enthalpy of vaporization at `T_REFERENCE_H2O`: (2501.0 − 2.361·t) kJ/kg, t in °C (linear approximation of steam-table data, 0–100 °C) | ≈ 43.4 at 40 °C |
| `"CO2"` | enthalpy of sublimation at 195 K, i.e. at the normal sublimation point (194.7 K); W.F. Giauque, C.J. Egan, *J. Chem. Phys.* **1937**, 5, 45, [doi:10.1063/1.1749929](https://doi.org/10.1063/1.1749929), from the NIST Chemistry WebBook (NIST lists 25.2–27.2 kJ/mol depending on temperature and method) | 25.2 |
| `"N2"` | enthalpy of vaporization at 77 K, i.e. at the normal boiling point (77.4 K); W.F. Giauque, J.O. Clayton, *J. Am. Chem. Soc.* **1933**, 55, 4875, [doi:10.1021/ja01339a024](https://doi.org/10.1021/ja01339a024), from the NIST Chemistry WebBook (NIST lists 5.6–6.1 kJ/mol depending on temperature) | 5.6 |
| `"O2"` | enthalpy of vaporization at the normal boiling point (90.2 K): H<sub>vapour</sub> − H<sub>liquid</sub> on the saturation curve, NIST Chemistry WebBook, *Thermophysical Properties of Fluid Systems* | 6.82 |
| `"Ar"` | enthalpy of vaporization at 87.5 K (normal boiling point 87.3 K): H<sub>vapour</sub> − H<sub>liquid</sub> on the saturation curve, NIST Chemistry WebBook, *Thermophysical Properties of Fluid Systems* | 6.43 |
| `"CH4"` | enthalpy of vaporization at the normal boiling point (111.7 K): H<sub>vapour</sub> − H<sub>liquid</sub> on the saturation curve, NIST Chemistry WebBook, *Thermophysical Properties of Fluid Systems* | 8.19 |
| `"H2"` | enthalpy of vaporization of normal hydrogen at the normal boiling point (20.3 K): H<sub>vapour</sub> − H<sub>liquid</sub> on the saturation curve, NIST Chemistry WebBook, *Thermophysical Properties of Fluid Systems* | 0.905 |

All values for gases other than water were taken from the [NIST Chemistry WebBook](https://webbook.nist.gov). To use other values or another reference state, change them in `REFERENCE_ENTHALPIES` (section 2 of the script). Above the critical temperature (CO2, N2, O2, Ar, CH4, H2 at room temperature) a phase-change enthalpy is only an order-of-magnitude reference.

## Output

Everything is saved in the folder of the input file.

**`<input name>_isosteric_enthalpy.xlsx`**, one sheet per step:

| Sheet | Content |
|---|---|
| `settings` | all the settings used (for reproducibility) |
| `data` | data as read, with an `excluded` column |
| `fit_check` | for each point: measured p, p from the model, error in % (leave-one-out for pchip/linear, fit residual for the models) |
| `fit_parameters` | fitted parameters of each isotherm with standard errors, R², RMSE (fitted methods only) |
| `langmuir_table` | Langmuir/DSL parameters of the chosen `METHOD`, one column per temperature |
| `langmuir_fit_errors` | Langmuir/DSL fits on all isotherms: n<sub>sat</sub>, −ΔH, −ΔS with standard errors (global fit; or shared-n<sub>sat</sub> fit with −ΔH, −ΔS from van 't Hoff) |
| `isosteres` | pressure read on each isotherm at each loading (the table usually made by hand) |
| `clausius_clapeyron` | for each loading: slope, intercept and R² of ln p vs 1/T, −ΔH<sub>st</sub> and its standard error |
| `results` | −ΔH<sub>st</sub> vs loading with standard error, also in kJ/kg and minus the reference enthalpy |
| `method_comparison` | −ΔH<sub>st</sub> vs loading with every method |
| `SI_langmuir_parameters` | six sets of Langmuir/DSL parameters (below) |
| `vant_Hoff_points` | ln(b·p<sub>0</sub>) vs 1000/T for each site, to redraw the van 't Hoff plot |

**`<input name>_figures/`**: `1_raw_data`, `2_fit_check`, `3_loading_range`, `4_isosteres`,
`5_isosteric_enthalpy`, `6_method_comparison`, `7_vant_Hoff` (PNG, 200 dpi).

Sign convention: −ΔH<sub>st</sub> is reported as a **positive** number (adsorption is exothermic). Its standard
error comes from the linear regression of ln p vs 1/T; with 3 temperatures there is only 1 degree of freedom, so it
is indicative only.

### Langmuir/DSL parameters for the Supporting Information

| Set | How it is obtained |
|---|---|
| A | DSL, global fit: n<sub>sat,i</sub>, ΔS<sub>i</sub>, ΔH<sub>i</sub> common to all temperatures (6 parameters) |
| B | DSL, n<sub>sat,i</sub> fixed from A; b<sub>i</sub> fitted at each temperature; ΔH<sub>i</sub> and ΔS<sub>i</sub> from the van 't Hoff line ln(b<sub>i</sub>·p<sub>0</sub>) = ΔS<sub>i</sub>/R − ΔH<sub>i</sub>/(RT) |
| C | DSL, n<sub>sat,i</sub> shared by all isotherms in one simultaneous fit, b<sub>i</sub> free at each temperature; ΔH<sub>i</sub> and ΔS<sub>i</sub> from the van 't Hoff line (as B) |
| D, E, F | single-site Langmuir, as A, B, C |

For every temperature b<sub>i</sub> (1/bar) and −ΔG<sub>i</sub> = RT·ln(b<sub>i</sub>·p<sub>0</sub>) are also given.
A single isotherm only determines b<sub>i</sub>, i.e. ΔG<sub>i</sub> = ΔH<sub>i</sub> − T·ΔS<sub>i</sub>; ΔH<sub>i</sub>
and ΔS<sub>i</sub> separately need two or more temperatures. The standard errors of ΔH<sub>i</sub> and ΔS<sub>i</sub> in B, C, E
and F come from the van 't Hoff regression only and do not include the uncertainty of n<sub>sat</sub>; those of A and D
come from the global fit and include the correlation between all parameters. The two kinds of error are therefore
not directly comparable, and either can be the larger one. Figure 7 shows the b of B/E (circles) and C/F (squares) with their
van 't Hoff lines, and the global fit A/D (dashed): if the points lie on the lines, the model is consistent across
temperatures.

## Limits of the method

- Clausius–Clapeyron assumes ideal gas behaviour and a negligible volume of the adsorbed phase: fine at low
  pressure, less accurate at high pressure (e.g. CO2 or CH4 at tens of bar). At high pressure use absolute rather
  than excess adsorption, if you can.
- −ΔH<sub>st</sub> is assumed constant over the temperature range of the isotherms.
- Very close to saturation (flat isotherm) or at very low loading (steep isotherm), small errors on the loading give
  large errors on p, and so on −ΔH<sub>st</sub>.
- If two isotherms cross, Clausius–Clapeyron does not hold there: restrict the loading range.

## Troubleshooting

| Message or problem | What to do |
|---|---|
| `ModuleNotFoundError: No module named ...` | install the packages (installation, step 2) |
| `FileNotFoundError` | the file in `INPUT_FILE` does not exist: set `INPUT_FILE = None` and choose it in the window |
| wrong temperatures in `Layout read: ...` | check the column titles (`p_25` / `n_25`, first number = temperature) |
| `WARNING: some points have p > p_sat of water` | check `PRESSURE_UNIT` or the temperatures |
| `WARNING: at some loadings p does not increase with T` | isotherms crossing or an outlier: look at figures 1 and 2, use `EXCLUDE` or restrict `LOADING_MIN` / `LOADING_MAX` |
| a model gives a constant or strange −ΔH<sub>st</sub> | check R² of its fit to the isotherms (legend of figure 6) |
| it seems stuck after `(... fit in progress...)` | the Langmuir/DSL fits on all isotherms can take one or two minutes on data they do not describe well: wait |

## Version history

| Version | Changes |
|---|---|
| 1.0.0 | first public release |
| 1.1.0 | added `"langmuir_shared_nsat"` and `"dsl_shared_nsat"` (saturation capacities shared by all isotherms in one simultaneous fit, b free at each temperature); SI parameter sets C and F; Excel sheet `global_fit_errors` renamed `langmuir_fit_errors` |
| 1.1.1 | documentation only: corrected the statement on the standard errors of the Langmuir/DSL parameters (van 't Hoff errors of B, C, E, F are not necessarily smaller than those of A, D) |

## Author

Jenny G. Vitillo (University of Insubria) and Claude (Anthropic), 2026

## License

MIT

## Citation

Jenny G. Vitillo, isosteric_enthalpy, https://github.com/jennygvitillo/isosteric_enthalpy, DOI: https://doi.org/10.5281/zenodo.25460485 (2026).
