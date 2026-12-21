#!/usr/bin/env python3
"""
Isosteric Enthalpy of Adsorption from Adsorption Isotherms
==========================================================

Description:
------------
This script calculates the isosteric enthalpy of adsorption (−ΔH_st) from two or more
adsorption isotherms of the same adsorbate measured at different temperatures, using the
Clausius–Clapeyron equation at constant amount adsorbed:

        ln p = −(ΔH_st / R) · (1/T) + constant          (at constant loading n)

It works for any adsorbate (water vapour, CO2, N2, O2, CH4, H2, ...) and any adsorbent,
in the units you already use. Everything that the calculation does "behind the scenes"
is shown step by step (figures + tables), so that every intermediate result can be checked
and validated, and everything is saved in one Excel file.

The usual "by hand" procedure (read on each isotherm the pressure that corresponds to a given
loading, plot ln p vs 1/T, take the slope, repeat for every loading) is fully automated.

Key Features:
-------------
- Reads your isotherms from an Excel (.xlsx) or text (.csv) file; isotherms can have
  different numbers of points and different pressure ranges
- Free choice of units for pressure, loading (amount adsorbed) and temperature
- Nine ways to obtain p at constant loading on each isotherm (interpolation or model fit):
  PCHIP, linear, GAB (water only), single-site Langmuir, dual-site Langmuir (DSL), Langmuir and
  DSL with saturation capacities shared by all isotherms, and "global" Langmuir and DSL with
  temperature-dependent affinity, fitted to all isotherms at once
- Step-by-step checks: raw data, quality of each interpolation/fit (residuals or
  leave-one-out test), loading range actually used, interpolated isosteres, Clausius–Clapeyron
  straight lines with R², final result with standard errors
- Automatic comparison of ALL methods in one figure (useful for the Supporting Information)
- Langmuir and dual-site Langmuir parameters (nsat, b, −ΔG, −ΔS, −ΔH for each site) in six
  variants, in a table ready for the Supporting Information, plus van 't Hoff plot
- Comparison with the enthalpy of vaporization (water, temperature dependent) or with a
  reference phase-change enthalpy of other common gases (CO2, N2, O2, Ar, CH4, H2), or your own
- Window to choose the input file; results saved next to the input file

Workflow:
---------
1. Input: one file with the isotherms (pressure vs loading at two or more temperatures)
2. Each isotherm is interpolated or fitted, as ln p versus loading n
3. A grid of loadings inside the range covered by ALL isotherms is chosen (no extrapolation)
4. For each loading: the pressure on every isotherm is read (= isostere), ln p is plotted
   versus 1/T and fitted with a straight line; −ΔH_st = R · |slope|
5. Output: Excel file with every intermediate step + PNG figures


Requirements:
-------------
- Python 3.8 or newer (on Windows the easiest way is to use PyCharm, which deals with all the
  Python stuff for you, see below)
- Python packages: numpy, pandas, scipy, matplotlib, openpyxl
  (tkinter, used for the file-selection window, is already included in Python on Windows)


Installation for Dummies:
-------------------------
0. If you don't have it, download and install PyCharm (the free version is enough):
   https://www.jetbrains.com/pycharm/download/

1. Create and open the project in PyCharm.
   - Open PyCharm and create a **new project**. You can name it isosteric_enthalpy.
     Leave the default settings: PyCharm creates a virtual environment (".venv") for you.
   - On the top left, you'll see something that looks like a folder (the project folder).
   - **Right-click** on it → choose **New → Python File**.
   - Name it `isosteric_enthalpy.py` and press **Enter**.
     (Do NOT put it inside the ".venv" folder: right-click on the project folder itself.)
   - Copy and paste the entire script into the text area that appears.
   - Go to **File → Save All**.

2. Install the required packages (only the first time).
   - Open the Terminal in PyCharm (small icon ">_" on the bottom left, or View → Tool Windows → Terminal).
   - Check that the line starts with "(.venv)". Then type (or copy-paste) and press Enter:
       python -m pip install numpy pandas scipy matplotlib openpyxl
   - Wait until you read "Successfully installed ...".
   - If the line does NOT start with "(.venv)", use instead:
       .venv\\Scripts\\python -m pip install numpy pandas scipy matplotlib openpyxl      (Windows)
       .venv/bin/python -m pip install numpy pandas scipy matplotlib openpyxl          (Mac/Linux)
   - If you skip this step you will get an error like "ModuleNotFoundError: No module named 'numpy'":
     just do this step and run again.

3. Test it (optional, 1 minute): click the green "Play" button (top right), choose example_data.xlsx
   in the window that opens, and close each figure to go on. If you reach the end without red error
   messages, everything is installed correctly.
   That's it! Now see the Quick Guide below.


Quick Guide (how to use it):
----------------------------
STEP 1 - Put your isotherms in an Excel file.
   - Open isotherm_template.xlsx and go to the sheet "wide".
   - For each isotherm use two columns: pressure and loading (amount adsorbed).
   - Column titles: p_<T> and n_<T>, where <T> is the temperature of that isotherm, number only.
     Example with isotherms at 25, 40 and 55 °C:   p_25 | n_25 | p_40 | n_40 | p_55 | n_55
     More isotherms: add more pairs (p_70 | n_70 ...). At least two isotherms are needed.
   - Below the titles: only numbers (no units, no text). Isotherms can have different numbers of points.
   - All isotherms must use the same units (e.g. all pressures in mbar, all loadings in mmol/g).
   - Save the file with any name, in any folder (the results will be saved in the same folder).
   (Details and the alternative "long" layout: see "Input File" below.)

STEP 2 - Tell the script your units and what you want: section "1. SETTINGS".
   Open isosteric_enthalpy.py in PyCharm and scroll down past this long text: the code starts with
   "1. SETTINGS". Change only what comes after the "=" sign (keep the quotes "" where they are):
   - TEMPERATURE_UNIT   unit of the temperatures in the column titles: "C" or "K"
   - PRESSURE_UNIT      unit of your pressures, e.g. "mbar", "kPa", "bar", "torr"
   - LOADING_UNIT       unit of your loadings, e.g. "mmol/g", "kg/kg", "cm3/g" (used for labels)
   - ADSORBATE          your gas: "H2O", "CO2", "N2", "O2", "Ar", "CH4", "H2" (or "custom", or None)
   - METHOD             how the isotherms are interpolated. Start with "pchip" (works for any isotherm).
                        Figure 6 will anyway show the result obtained with all the other methods.
   Leave everything else as it is the first time. Save (File → Save All).

STEP 3 - Run it.
   Click the green "Play" button (top right) and choose your Excel file in the window that opens
   (if you don't see the window, it may be hidden behind PyCharm).
   The figures open one at a time: look at each one and CLOSE its window to go to the next step.
   (Some PyCharm versions show the figures in a "Plots" panel on the side instead: just scroll them.)
   Tables are printed in the "Run" panel at the bottom.

STEP 4 - Check the steps (one look at each figure is enough):
   1_raw_data            are the temperatures right? are all the points there?
   2_fit_check           do the curves follow the points? are the errors (right panel) small?
   3_loading_range       loadings where −ΔH_st is calculated (only where ALL isotherms have data)
   4_isosteres           ln p vs 1/T: the points of each colour should lie on their straight line
   5_isosteric_enthalpy  THE RESULT: −ΔH_st vs loading
   6_method_comparison   the same result with all methods: where they agree, the result is robust
   7_vant_Hoff           Langmuir/DSL parameters (only if you need them)

STEP 5 - Find the results.
   In the folder of your Excel file:
   - <your file name>_isosteric_enthalpy.xlsx: sheet "results" = −ΔH_st vs loading (plus all the
     intermediate steps in the other sheets, see "Output" below)
   - folder <your file name>_figures: the 7 figures as PNG files

STEP 6 - Change something and run again (only if needed), always in "1. SETTINGS":
   - an outlier point?                         EXCLUDE = [(25, 0.312)]   (temperature, loading)
   - −ΔH_st only in a certain loading range?   LOADING_MIN = ...  and  LOADING_MAX = ...
   - −ΔH_st at specific loadings?              LOADING_LIST = [0.5, 1.0, 1.5]
   - another interpolation method?             METHOD = "dsl"  (see "Methods" below)
   - figures without opening the windows?      SHOW_PLOTS = False
   Then click "Play" again.

For a paper: figure 5 (or the sheet "results") is the result; figure 6 and the sheet
"method_comparison" show that the result does not depend on the interpolation method (Supporting
Information); the sheet "SI_langmuir_parameters" has the Langmuir/DSL parameters (−ΔH, −ΔS, nsat
of each site) ready for a table.


Input File:
-----------
Excel (.xlsx, .xls, .xlsm) or text (.csv, comma or semicolon separated). One sheet is read:
the one named in SHEET, or (SHEET = None) the first sheet that contains data, skipping sheets
named "instructions" or "about". Empty cells and rows with p <= 0 or n <= 0 are ignored.
Two layouts are accepted and recognized automatically:

  a) WIDE layout ("side by side"): one PAIR of columns per isotherm.
     The column titles (first row) must be  p_<T>  for pressure and  n_<T>  for loading, where
     <T> is the temperature of that isotherm (only the number, in TEMPERATURE_UNIT):

         p_25   | n_25   | p_40   | n_40   | p_55   | n_55
         0.50   | 0.012  | 0.80   | 0.010  | 1.10   | 0.008
         ...    | ...    | ...    | ...    | ...    | ...

     - Isotherms can have different numbers of points (just leave the rest of the column empty).
     - Decimal temperatures are fine: p_37.5 / n_37.5 (or p_37,5).
     - q_<T>, x_<T> or X_<T> are also accepted instead of n_<T>.
     - The FIRST number in the title must be the temperature. Avoid titles like "n_H2O_25"
       (the 2 of H2O would be read as the temperature!). Keep them simple: p_25, n_25.
     - A p column without its n column (or vice versa) is ignored.

  b) LONG layout: three columns, isotherms one below the other, in this order:

         T  | p     | n
         25 | 0.50  | 0.012
         25 | 0.90  | 0.020
         40 | 0.80  | 0.010
         ...

     Column titles are free (only the order matters: temperature, pressure, loading).

Units (set them in "1. SETTINGS"; they must be the same for all isotherms):
  - Temperature: °C or K                                   → TEMPERATURE_UNIT
  - Pressure: Pa, kPa, MPa, mbar, hPa, bar, torr, mmHg, atm, psi  → PRESSURE_UNIT
    Use the equilibrium pressure of the adsorbate (for water: the water vapour pressure).
  - Loading n (amount adsorbed): any unit, e.g. mmol/g, mol/kg, kg/kg, g/g, mg/g, wt%,
    cm3/g (cm3 STP per gram)                                → LOADING_UNIT
    The isosteric enthalpy does not depend on the loading unit. The unit is only used for
    labels and, when it is one of those listed, to also give saturation capacities in mmol/g.


Settings (section "1. SETTINGS" in the code):
---------------------------------------------
INPUT_FILE         None = a window opens to choose the file; or the full path, e.g. r"C:\\data\\iso.xlsx"
SHEET              None = first sheet with data; or the sheet name, e.g. "wide"
TEMPERATURE_UNIT   "C" or "K"
PRESSURE_UNIT      "Pa", "kPa", "MPa", "mbar", "hPa", "bar", "torr", "mmHg", "atm", "psi"
LOADING_UNIT       text used in labels; see above
ADSORBATE          "H2O", "CO2", "N2", "O2", "Ar", "CH4", "H2", "custom" or None
                   It selects the molar mass (to give −ΔH_st also in kJ per kg of adsorbate and
                   saturation capacities in mmol/g) and the reference enthalpy drawn for comparison
                   (see "Reference enthalpies" below). "custom" = use CUSTOM_ADSORBATE.
                   None = no reference enthalpy, no conversions.
CUSTOM_ADSORBATE   name, molar mass (g/mol) and reference enthalpy (kJ/mol) of your own adsorbate
METHOD             how p(n) is obtained on each isotherm (see "Methods")
FIX_NSAT_FROM_GLOBAL_FIT
                   Only for "langmuir" and "dsl": True = the saturation capacities are taken from
                   the global fit of all isotherms and kept fixed; only the b of each isotherm are
                   fitted. False = all parameters free for each isotherm.
LOADING_MIN, LOADING_MAX   loading range where −ΔH_st is calculated (None = automatic: the range
                   covered by all isotherms)
N_POINTS           number of equally spaced loadings in that range
LOADING_LIST       or an explicit list of loadings, e.g. [0.5, 1.0, 1.5] (has priority)
EXCLUDE            points to remove (outliers), as (temperature, loading) pairs exactly as they
                   appear in the data table, e.g. [(25, 0.312)]
T_REFERENCE_H2O    water only: temperature at which the enthalpy of vaporization is calculated
                   (None = mean temperature of the isotherms)
COMPARE_METHODS    True = −ΔH_st is also calculated with all the other methods and compared
R2_MIN_FOR_COMPARISON_PLOT   models whose fit to the isotherms is worse than this are not drawn
                   in the comparison figure (they stay in the table)
LANGMUIR_SI_PARAMETERS   True = Langmuir/DSL parameters are always calculated (6 sets), whatever METHOD
SAVE_EXCEL         True = save the Excel file with all the steps
SHOW_PLOTS         True = open each figure in a window; False = only save the PNG files


Methods (METHOD):
-----------------
All methods work on ln p as a function of loading n, isotherm by isotherm.
  "pchip"            Piecewise Cubic Hermite Interpolating Polynomial: a smooth curve that passes
                     exactly through all measured points and never oscillates between them
                     (monotonic). No physical model. Default.
  "linear"           straight segments between consecutive points.
  "gab"              Guggenheim–Anderson–de Boer model, water vapour only:
                       n = nm·C·K·aw / [(1 − K·aw)(1 − K·aw + C·K·aw)],  aw = p/p_sat(T)
                     (p_sat of water from the Buck equation). For type II/III water isotherms.
  "langmuir"         single-site Langmuir, fitted to each isotherm:
                       n = nsat·b·p / (1 + b·p)
  "dsl"              dual-site Langmuir, fitted to each isotherm:
                       n = nsat,1·b1·p/(1 + b1·p) + nsat,2·b2·p/(1 + b2·p)
  "langmuir_shared_nsat", "dsl_shared_nsat"
                     the same models fitted to ALL isotherms at once (one simultaneous fit), with
                     nsat common to all temperatures and b free at each temperature. No assumption
                     on how b depends on T: the van 't Hoff plot of the b (figure 7) is then an
                     independent check. Parameters: 1 + 1 per isotherm (Langmuir), 2 + 2 per isotherm (DSL).
  "langmuir_global", "dsl_global"
                     the same models fitted to ALL isotherms at once, with nsat common to all
                     temperatures and b_i(T) = exp(ΔS_i/R) · exp(−ΔH_i/(R·T)) / p0  (p0 = 1 bar).
                     ΔH_i and ΔS_i are the enthalpy and entropy of adsorption of site i (both
                     negative). Parameters: 3 (Langmuir) or 6 (DSL) in all. The isotherms are forced
                     to be consistent with each other, so the isosteres are well aligned; the result
                     depends more on the model.
From the least to the most constrained: "dsl" (everything free for each isotherm), "dsl" with
FIX_NSAT_FROM_GLOBAL_FIT = True (nsat from the global fit, then fixed), "dsl_shared_nsat",
"dsl_global". The same holds for the single-site Langmuir.
Langmuir-type models (Langmuir and DSL) describe type I isotherms (zeolites, MOFs, activated
carbons, silica gel at low loading, ...). They cannot describe the upturn of type II/III
isotherms at high relative pressure: if R² of the fit is low, prefer pchip (or gab for water).
In the Langmuir models, site 1 is always the site with the larger b (higher affinity).
With "pchip" and "linear" the quality check is a leave-one-out test: each internal point is
removed in turn and predicted from the others; large errors show where the points are too sparse
for a reliable interpolation, or a possible outlier. With the fitted models the check is the
residual of the fit (error on p, in %).


Reference enthalpies (ADSORBATE):
---------------------------------
Shown as a horizontal line in the figures and subtracted in the results ("−ΔH_st − ΔH_ref";
for water this is the "net isosteric enthalpy" or net isosteric heat).
  H2O  enthalpy of vaporization of water at T_REFERENCE_H2O:
       ΔvapH = (2501.0 − 2.361·t) kJ/kg (t in °C), linear approximation of steam-table data, 0–100 °C
  CO2  enthalpy of sublimation at 195 K (normal sublimation point 194.7 K)          25.2 kJ/mol
       (W.F. Giauque, C.J. Egan, J. Chem. Phys. 1937, 5, 45, https://doi.org/10.1063/1.1749929,
        from the NIST Chemistry WebBook; NIST lists 25.2–27.2 kJ/mol depending on temperature and method)
  N2   enthalpy of vaporization at 77 K (normal boiling point 77.4 K)               5.6 kJ/mol
       (W.F. Giauque, J.O. Clayton, J. Am. Chem. Soc. 1933, 55, 4875, https://doi.org/10.1021/ja01339a024,
        from the NIST Chemistry WebBook; NIST lists 5.6–6.1 kJ/mol depending on temperature)
  O2   enthalpy of vaporization at the normal boiling point (90.2 K)                6.82 kJ/mol
       (H_vapour − H_liquid on the saturation curve, NIST Chemistry WebBook,
        Thermophysical Properties of Fluid Systems)
  Ar   enthalpy of vaporization at 87.5 K (normal boiling point 87.3 K)             6.43 kJ/mol
       (H_vapour − H_liquid on the saturation curve, NIST Chemistry WebBook,
        Thermophysical Properties of Fluid Systems)
  CH4  enthalpy of vaporization at the normal boiling point (111.7 K)               8.19 kJ/mol
       (H_vapour − H_liquid on the saturation curve, NIST Chemistry WebBook,
        Thermophysical Properties of Fluid Systems)
  H2   enthalpy of vaporization of normal hydrogen at 20.3 K (normal boiling point) 0.905 kJ/mol
       (H_vapour − H_liquid on the saturation curve, NIST Chemistry WebBook,
        Thermophysical Properties of Fluid Systems)
All values for gases other than water were taken from the NIST Chemistry WebBook
(https://webbook.nist.gov). To use other values or another reference state, change them in
REFERENCE_ENTHALPIES (section 2 of the code). Above the critical temperature (CO2, N2, O2, Ar, CH4,
H2 at room temperature) a phase-change enthalpy is only an order-of-magnitude reference.


Output:
-------
Everything is saved in the folder of the input file:
  <input name>_isosteric_enthalpy.xlsx   Excel file, one sheet per step:
     settings                 all the settings used (for reproducibility)
     data                     data as read, with an "excluded" column
     fit_check                per point: measured p, p from the model, error in %
                              (leave-one-out error for pchip/linear, fit residual for the models)
     fit_parameters           fitted parameters of each isotherm, with standard errors, R², RMSE
                              (only for fitted methods)
     langmuir_table           Langmuir/DSL parameters of the chosen METHOD, one column per temperature
     langmuir_fit_errors      Langmuir/DSL fits on all isotherms: nsat, −ΔH, −ΔS with standard errors
                              (global fit; or shared-nsat fit with −ΔH, −ΔS from van 't Hoff)
     isosteres                pressure read on each isotherm at each loading (the table usually
                              made by hand)
     clausius_clapeyron       for each loading: slope, intercept and R² of ln p vs 1/T
     results                  −ΔH_st vs loading, with standard error, also in kJ/kg and minus the
                              reference enthalpy (when available)
     method_comparison        −ΔH_st vs loading obtained with every method
     SI_langmuir_parameters   six sets of Langmuir/DSL parameters (see below)
     vant_Hoff_points         ln(b·p0) vs 1000/T for each site, to redraw the van 't Hoff plot
  <input name>_figures\\    PNG figures:
     1_raw_data               isotherms as read (linear and logarithmic pressure axis)
     2_fit_check              interpolation/fit of each isotherm + errors in %
     3_loading_range          range of each isotherm, common range, loadings used
     4_isosteres              ln p vs 1000/T for each loading with the fitted straight lines
     5_isosteric_enthalpy     −ΔH_st vs loading (and minus the reference enthalpy)
     6_method_comparison      −ΔH_st vs loading with all methods
     7_vant_Hoff              ln(b·p0) vs 1000/T for each Langmuir/DSL site

Sign convention: −ΔH_st is reported as a POSITIVE number (adsorption is exothermic).
Standard errors of −ΔH_st come from the linear regression of ln p vs 1/T: with 3 temperatures
there is only 1 degree of freedom, so they are indicative only.

Langmuir/DSL parameters for the Supporting Information (sheet SI_langmuir_parameters):
  A. DSL, global fit: nsat,i, ΔS_i, ΔH_i common to all temperatures (6 parameters)
  B. DSL, nsat,i fixed from fit A; b_i fitted for each temperature; ΔH_i and ΔS_i from the
     van 't Hoff straight line  ln(b_i·p0) = ΔS_i/R − ΔH_i/(R·T)
  C. DSL, nsat,i shared by all isotherms in one simultaneous fit, b_i free at each temperature;
     ΔH_i and ΔS_i from the van 't Hoff straight line (as B)
  D, E, F. single-site Langmuir, as A, B, C
  For every temperature also b_i (1/bar) and −ΔG_i = R·T·ln(b_i·p0) are given.
  Notes: a single isotherm only determines b_i, i.e. ΔG_i = ΔH_i − T·ΔS_i; ΔH_i and ΔS_i
  separately need two or more temperatures (A–F). The standard errors of ΔH_i and ΔS_i in B, C,
  E and F come from the van 't Hoff regression only and do NOT include the uncertainty of nsat.
  In A and D the errors come from the global fit and include the correlation between all
  parameters. The two kinds of error are therefore not directly comparable, and either can be
  the larger one.
  Figure 7 shows the b of B/E (circles) and C/F (squares) with their van 't Hoff lines, and the
  global fit A/D (dashed): if the points lie on the lines, the model is consistent across T.


Limits of the method (good to know):
------------------------------------
- Clausius–Clapeyron assumes ideal gas behaviour and a negligible volume of the adsorbed phase:
  fine at low pressure, less accurate at high pressure (e.g. CO2 or CH4 at tens of bar).
- At high pressure use absolute (not excess) adsorption, if you can.
- −ΔH_st is assumed constant over the temperature range of the isotherms.
- Very close to saturation (flat isotherm) or at very low loading (steep isotherm) small errors on
  the loading give large errors on p, and so on −ΔH_st: look at the errors and at the comparison.
- If two isotherms cross, Clausius–Clapeyron does not hold there: restrict the loading range.


Troubleshooting:
----------------
- "ModuleNotFoundError: No module named ...": install the packages (Installation, step 2).
- "FileNotFoundError": the file in INPUT_FILE does not exist; set INPUT_FILE = None and choose it.
- The temperatures read are wrong: check the column titles (p_25 / n_25, first number = temperature).
- "WARNING: p > p_sat" (water): check the pressure unit or the temperatures.
- "WARNING: at some loadings p does not increase with T": the isotherms cross or there is an
  outlier: look at figures 1 and 2, use EXCLUDE or restrict LOADING_MIN / LOADING_MAX.
- A model gives a constant or strange −ΔH_st: check R² of the fit in figure 6 (legend); a wrong
  model can give perfectly aligned isosteres and a wrong enthalpy.
- The Langmuir/DSL fits on all isotherms can take one or two minutes on data that they do not
  describe well: the message "(... fit in progress...)" means the script is still working.


Version history:
----------------
1.0.0  first public release
1.1.0  added "langmuir_shared_nsat" and "dsl_shared_nsat" (saturation capacities shared by all
       isotherms in one simultaneous fit, b free at each temperature); SI parameter sets C and F;
       Excel sheet "global_fit_errors" renamed "langmuir_fit_errors"
1.1.1  documentation only: corrected the statement on the standard errors of the Langmuir/DSL
       parameters (van 't Hoff errors of B, C, E, F are not necessarily smaller than those of A, D)


Author:
---------
Jenny G. Vitillo (University of Insubria) and Claude (Anthropic) 2026


License:
---------
MIT


Citation:
---------
Jenny G. Vitillo, isosteric_enthalpy, https://github.com/jennygvitillo/isosteric_enthalpy, DOI: https://doi.org/10.5281/zenodo.25460485 (2026).

"""


# ==============================================================================
# 1. SETTINGS  —  change only this section
# ==============================================================================

INPUT_FILE = None          # None = a window opens to choose the file
                           # or the full path, e.g. r"C:\data\my_isotherms.xlsx"
SHEET      = None          # None = first sheet with data; or its name, e.g. "wide"

TEMPERATURE_UNIT = "C"     # "C" (°C) or "K"
PRESSURE_UNIT    = "mbar"  # "Pa", "kPa", "MPa", "mbar", "hPa", "bar", "torr", "mmHg", "atm", "psi"
LOADING_UNIT     = "kg/kg" # e.g. "mmol/g", "mol/kg", "kg/kg", "g/g", "mg/g", "wt%", "cm3/g"

ADSORBATE = "H2O"          # "H2O", "CO2", "N2", "O2", "Ar", "CH4", "H2", "custom" or None
CUSTOM_ADSORBATE = dict(   # used only if ADSORBATE = "custom"
    name="my gas",
    molar_mass_g_mol=None,             # e.g. 17.03 (None = unknown)
    reference_enthalpy_kJ_mol=None,    # e.g. 23.3  (None = no reference line)
    reference_label="enthalpy of vaporization",
)

# How p at constant loading is obtained on each isotherm (see "Methods" at the top):
#   "pchip", "linear", "gab" (water only), "langmuir", "dsl",
#   "langmuir_shared_nsat", "dsl_shared_nsat", "langmuir_global", "dsl_global"
METHOD = "dsl_global"
FIX_NSAT_FROM_GLOBAL_FIT = False   # only for "langmuir" and "dsl"

# Loadings where −ΔH_st is calculated (same unit as the data)
LOADING_MIN  = None        # None = automatic (range covered by all isotherms)
LOADING_MAX  = None
N_POINTS     = 20          # number of equally spaced loadings
LOADING_LIST = None        # or an explicit list, e.g. [0.05, 0.10, 0.15] (has priority)

EXCLUDE = []               # outliers to remove: [(temperature, loading), ...], e.g. [(25, 0.312)]

T_REFERENCE_H2O = None     # water only: T for ΔvapH (same unit as TEMPERATURE_UNIT); None = mean T

COMPARE_METHODS = True              # compare −ΔH_st obtained with all methods (figure 6)
R2_MIN_FOR_COMPARISON_PLOT = 0.95   # models with worse fits are not drawn in figure 6
LANGMUIR_SI_PARAMETERS = True       # always calculate the 6 sets of Langmuir/DSL parameters

SAVE_EXCEL = True          # save all the steps in an Excel file
SHOW_PLOTS = True          # False = do not open the figures, only save them as PNG


# ==============================================================================
# 2. FUNCTIONS  —  no need to change anything below this line
# ==============================================================================

import re
from pathlib import Path

import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from scipy.interpolate import PchipInterpolator, interp1d
from scipy.optimize import curve_fit, least_squares
from scipy.stats import linregress

pd.set_option("display.float_format", lambda v: f"{v:.5g}")
pd.set_option("display.width", 220)
pd.set_option("display.max_columns", 30)
pd.set_option("display.max_rows", 500)

R = 8.314462618            # gas constant, J/(mol K)
P0_BAR = 1.0               # standard pressure for b, ΔG, ΔS (1 bar)

# --- reference enthalpies (kJ/mol); "H": a number or a function of T in K -----------------
REFERENCE_ENTHALPIES = {
    "H2O": dict(M=18.015, H=lambda T_K: (2501.0 - 2.361*(T_K - 273.15))*18.015/1000,
                label="ΔvapH water"),
    "CO2": dict(M=44.010, H=25.2,  label="ΔsubH CO2 (195 K)"),     # Giauque and Egan 1937, NIST WebBook
    "N2":  dict(M=28.014, H=5.6,   label="ΔvapH N2 (77 K)"),       # Giauque and Clayton 1933, NIST WebBook
    "O2":  dict(M=31.998, H=6.82,  label="ΔvapH O2 (90.2 K)"),     # NIST WebBook, fluid properties
    "Ar":  dict(M=39.948, H=6.43,  label="ΔvapH Ar (87.5 K)"),     # NIST WebBook, fluid properties
    "CH4": dict(M=16.043, H=8.19,  label="ΔvapH CH4 (111.7 K)"),   # NIST WebBook, fluid properties
    "H2":  dict(M=2.016,  H=0.905, label="ΔvapH H2 (20.3 K)"),     # normal H2; NIST WebBook, fluid properties
}

PRESSURE_TO_BAR = {"pa": 1e-5, "kpa": 1e-2, "mpa": 10.0, "mbar": 1e-3, "hpa": 1e-3, "bar": 1.0,
                   "torr": 1.01325/760, "mmhg": 1.01325/760, "atm": 1.01325, "psi": 0.0689476}

METHODS = ("pchip", "linear", "gab", "langmuir", "dsl", "langmuir_shared_nsat", "dsl_shared_nsat",
           "langmuir_global", "dsl_global")
LANGMUIR_FAMILY = {"langmuir": 1, "dsl": 2, "langmuir_shared_nsat": 1, "dsl_shared_nsat": 2,
                   "langmuir_global": 1, "dsl_global": 2}
FITTED = ("gab",) + tuple(LANGMUIR_FAMILY)   # methods that do not pass exactly through the points

FIGURE_NAMES = {1: "1_raw_data", 2: "2_fit_check", 3: "3_loading_range", 4: "4_isosteres",
                5: "5_isosteric_enthalpy", 6: "6_method_comparison", 7: "7_vant_Hoff"}


def show(table):
    """Print a table in the Run panel."""
    print(table.to_string() if hasattr(table, "to_string") else table, "\n")


def end_figure(number):
    """Save the current figure as PNG and (optionally) show it."""
    plt.savefig(FIGURE_FOLDER / f"{FIGURE_NAMES[number]}.png", dpi=200)
    if SHOW_PLOTS:
        print(f">> Figure '{FIGURE_NAMES[number]}' is open: check it and close its window to continue\n")
        plt.show()
    plt.close("all")


def T_label(T_K):
    """Temperature in the user's unit, as text."""
    return f"{T_K - 273.15:g} °C" if TEMPERATURE_UNIT.upper() == "C" else f"{T_K:g} K"


def adsorbate_info():
    """Molar mass (g/mol or None), reference enthalpy (function of T_K or None), label."""
    if ADSORBATE is None:
        return None, None, ""
    if str(ADSORBATE).lower() == "custom":
        c = CUSTOM_ADSORBATE
        H = c.get("reference_enthalpy_kJ_mol")
        return c.get("molar_mass_g_mol"), (None if H is None else (lambda T_K, H=H: H)), \
            f"{c.get('reference_label', 'reference')} {c.get('name', '')}".strip()
    if ADSORBATE not in REFERENCE_ENTHALPIES:
        raise SystemExit(f"ADSORBATE = {ADSORBATE!r} is not known. Use one of "
                         f"{list(REFERENCE_ENTHALPIES)}, 'custom' or None.")
    r = REFERENCE_ENTHALPIES[ADSORBATE]
    H = r["H"] if callable(r["H"]) else (lambda T_K, H=r["H"]: H)
    return r["M"], H, r["label"]


def to_mmol_per_g(unit, M):
    """Factor that converts the loading unit into mmol/g (None if not possible)."""
    u = unit.lower().replace(" ", "").replace("(stp)", "").replace("³", "3")
    if u in ("mmol/g", "mol/kg"):
        return 1.0
    if u in ("cm3/g", "cc/g", "ml/g") :
        return 1/22.414
    if M is None:
        return None
    return {"kg/kg": 1000/M, "g/g": 1000/M, "mg/g": 1/M, "wt%": 10/M}.get(u)


def p_sat_water_bar(T_K):
    """Saturation pressure of water, Buck equation (1996), in bar."""
    t = np.asarray(T_K, float) - 273.15
    return 6.1121*np.exp((18.678 - t/234.5)*(t/(257.14 + t)))/1000


def read_data(file, sheet=None):
    """Read the isotherms (wide or long layout). Returns a table with T_K, p_bar, p (user unit), n."""
    f = Path(file)
    if f.suffix.lower() in (".xlsx", ".xls", ".xlsm"):
        if sheet is None:
            sheets = pd.read_excel(f, sheet_name=None)
            full = [s for s, d in sheets.items()
                    if s.strip().lower() not in ("instructions", "about", "istruzioni")
                    and not d.dropna(how="all").empty]
            if not full:
                raise SystemExit(f"No sheet with data in {f.name}")
            sheet = full[0]
            print(f"Sheet read: '{sheet}'")
        raw = pd.read_excel(f, sheet_name=sheet)
    else:
        raw = pd.read_csv(f, sep=None, engine="python")
    raw = raw.dropna(how="all").dropna(axis=1, how="all")
    raw.columns = [str(c).strip() for c in raw.columns]
    pattern = re.compile(r"^\s*([pPnNqQxX])[^0-9\-]*?(-?\d+(?:[.,]\d+)?)")
    pairs = {}
    for c in raw.columns:
        m = pattern.match(c)
        if m:
            kind = "p" if m.group(1).lower() == "p" else "n"
            pairs.setdefault(float(m.group(2).replace(",", ".")), {})[kind] = c
    pairs = {T: v for T, v in pairs.items() if {"p", "n"} <= v.keys()}
    if len(pairs) >= 2:
        parts = [pd.DataFrame({"T": T, "p": raw[v["p"]], "n": raw[v["n"]]}) for T, v in pairs.items()]
        df, layout = pd.concat(parts, ignore_index=True), "wide"
    else:
        df = raw.iloc[:, :3].copy()
        df.columns = ["T", "p", "n"]
        layout = "long"
    df = df.apply(pd.to_numeric, errors="coerce").dropna()
    df = df[(df.p > 0) & (df.n > 0)]
    df["T_K"] = df["T"] + (273.15 if TEMPERATURE_UNIT.upper() == "C" else 0.0)
    df["p_bar"] = df["p"]*P_FACTOR
    return df.sort_values(["T_K", "n"]).reset_index(drop=True), layout


# ---------- interpolation and simple models (one isotherm) ------------------------------

def gab(aw, nm, C, K):
    return nm*C*K*aw/((1 - K*aw)*(1 - K*aw + C*K*aw))


def gab_inverse_aw(n, nm, C, K):
    """aw that gives loading n (positive root of the quadratic in K·aw)."""
    n = np.asarray(n, float)
    a = n*(C - 1); b = nm*C - n*(C - 2)
    return (-b + np.sqrt(b**2 + 4*a*n))/(2*a)/K


def build_model(n, p_bar, T_K, method):
    """Return f(n) -> p [bar], a text description, and the fitted parameters (if any)."""
    if method == "gab":
        if ADSORBATE != "H2O":
            raise ValueError("GAB needs the saturation pressure: available only for ADSORBATE = 'H2O'")
        aw = p_bar/p_sat_water_bar(T_K)
        popt, pcov = curve_fit(gab, aw, n, p0=(np.median(n), 10.0, 0.8),
                               bounds=([1e-9, 1e-3, 1e-3], [100*n.max(), 1e5, 0.9999]), maxfev=50000)
        nm, C, K = popt
        err = np.sqrt(np.abs(np.diag(pcov)))
        n_pred = gab(aw, *popt)
        par = dict(nm=nm, nm_err=err[0], C=C, C_err=err[1], K=K, K_err=err[2],
                   R2=1 - np.sum((n - n_pred)**2)/np.sum((n - n.mean())**2),
                   RMSE_n=np.sqrt(np.mean((n - n_pred)**2)))
        desc = (f"GAB  n = nm·C·K·aw/((1−K·aw)(1−K·aw+C·K·aw)),  aw = p/p_sat "
                f"(p_sat = {p_sat_water_bar(T_K)/P_FACTOR:.4g} {PRESSURE_UNIT})")
        return (lambda nq: gab_inverse_aw(nq, nm, C, K)*p_sat_water_bar(T_K)), desc, par
    lnp = np.log(p_bar)
    nu, inv = np.unique(n, return_inverse=True)            # average repeated loadings
    lu = np.bincount(inv, lnp)/np.bincount(inv)
    if method == "pchip":
        g = PchipInterpolator(nu, lu, extrapolate=False)
        desc = "PCHIP (monotonic cubic Hermite) on ln p = f(n), passes through all points"
    elif method == "linear":
        g = interp1d(nu, lu, bounds_error=False, fill_value=np.nan)
        desc = "piecewise linear interpolation on ln p = f(n)"
    else:
        raise ValueError(f"METHOD = {method!r} is not known. Use one of {METHODS}")
    return (lambda nq: np.exp(g(nq))), desc, {}


# ---------- Langmuir family (p in bar, b in 1/bar) ----------------------------------------

def langmuir(p, nsats, bs):
    p = np.asarray(p, float)
    return sum(q*b*p/(1 + b*p) for q, b in zip(nsats, bs))


def langmuir_inverse_p(n, nsats, bs):
    """Pressure that gives loading n (1 or 2 sites, exact solution). NaN if n >= total capacity."""
    n = np.asarray(n, float)
    if len(nsats) == 1:
        (q,), (b,) = nsats, bs
        with np.errstate(divide="ignore", invalid="ignore"):
            p = n/(b*(q - n))
        return np.where((n < q) & (p > 0), p, np.nan)
    (q1, q2), (b1, b2) = nsats, bs
    A = b1*b2*(n - q1 - q2)
    B = n*(b1 + b2) - q1*b1 - q2*b2
    D = np.sqrt(np.maximum(B**2 - 4*A*n, 0))
    with np.errstate(divide="ignore", invalid="ignore"):
        p = np.where(np.abs(A) > 1e-300, (-B - D)/(2*A), -n/B)
    return np.where((n < q1 + q2) & (p > 0), p, np.nan)


def fit_langmuir_one_T(n, p, sites, nsat_fixed=None):
    """Least-squares fit of a 1- or 2-site Langmuir to one isotherm (on n).
       nsat_fixed: saturation capacities imposed (only the b are fitted).
       Returns nsats, bs [1/bar], standard errors. Site 1 = larger b."""
    n_par = sites if nsat_fixed is not None else 2*sites
    if len(n) <= n_par:
        print(f"   WARNING: {len(n)} points for {n_par} parameters: the fit is poorly constrained")
    qmax, pmed, qhi = 1.2*n.max(), np.median(p), 100*n.max()
    if nsat_fixed is not None:
        qf = list(nsat_fixed)
        model = lambda p, *lb: langmuir(p, qf, np.exp(lb))
        starts = [[np.log(1/pmed)]] if sites == 1 else \
                 [[np.log(r/pmed), np.log(1/(pmed*r))] for r in (1, 10, 100)]
        lo, hi = [-60]*sites, [60]*sites
    elif sites == 1:
        model = lambda p, q, lb: langmuir(p, [q], [np.exp(lb)])
        starts = [[f*qmax, np.log(1/pmed)] for f in (1.0, 1.5, 3.0)]
        lo, hi = [0, -60], [qhi, 60]
    else:
        model = lambda p, q1, lb1, q2, lb2: langmuir(p, [q1, q2], [np.exp(lb1), np.exp(lb2)])
        starts = [[f1*qmax, np.log(np.sqrt(rb)/pmed), (1 - f1)*qmax, np.log(1/(pmed*np.sqrt(rb)))]
                  for f1 in (0.2, 0.5, 0.8) for rb in (10, 100, 1000)]
        lo, hi = [0, -60, 0, -60], [qhi, 60, qhi, 60]
    best = None
    for p0 in starts:
        try:
            popt, pcov = curve_fit(model, p, n, p0=np.clip(p0, np.array(lo) + 1e-12, np.array(hi) - 1e-12),
                                   bounds=(lo, hi), maxfev=20000)
        except (RuntimeError, ValueError):
            continue
        sse = np.sum((n - model(p, *popt))**2)
        if best is None or sse < best[0]:
            best = (sse, popt, pcov)
    if best is None:
        raise RuntimeError("Langmuir fit failed")
    _, popt, pcov = best
    err = np.sqrt(np.abs(np.diag(pcov)))
    if nsat_fixed is not None:
        qs, eq = np.array(qf, float), np.zeros(sites)
        bs, eb = np.exp(popt), np.exp(popt)*err
        order = np.arange(sites)
    else:
        qs, eq = popt[0::2], err[0::2]
        bs, eb = np.exp(popt[1::2]), np.exp(popt[1::2])*err[1::2]
        order = np.argsort(-bs)
    return qs[order], bs[order], eq[order], eb[order]


_GLOBAL_CACHE = {}


def fit_langmuir_global(data, temps, sites):
    """Global fit (computed once for the same data and number of sites)."""
    key = (sites, tuple(temps), pd.util.hash_pandas_object(data[["T_K", "p_bar", "n"]], index=False).sum())
    if key not in _GLOBAL_CACHE:
        print(f"   (global {'single-site Langmuir' if sites == 1 else 'dual-site Langmuir'} fit in progress...)")
        _GLOBAL_CACHE[key] = _fit_langmuir_global(data, temps, sites)
    return _GLOBAL_CACHE[key]


def _fit_langmuir_global(data, temps, sites):
    """Simultaneous fit of all isotherms: nsat_i common to all T,
       b_i(T) = exp(ΔS_i/R)·exp(−ΔH_i/(R·T))/p0. Internally b_i(T) = b_i,ref·exp[−ΔH_i/R·(1/T − 1/T_ref)]."""
    T_ref = float(np.mean(temps))
    p, n = data.p_bar.to_numpy(float), data.n.to_numpy(float)
    dT = 1/data.T_K.to_numpy(float) - 1/T_ref

    def model(th, p, dT):                        # th = [nsat_1, ln b_1,ref, ΔH_1, nsat_2, ...]
        out = 0
        for i in range(sites):
            q, lb, H = th[3*i:3*i + 3]
            b = np.exp(lb - H/R*dT)
            out = out + q*b*p/(1 + b*p)
        return out

    starts = []
    try:                                         # start from the fits of the single isotherms
        single = [fit_langmuir_one_T(data[data.T_K == T].n.to_numpy(), data[data.T_K == T].p_bar.to_numpy(), sites)
                  for T in temps]
        x = 1/np.array(temps) - 1/T_ref
        th0 = []
        for i in range(sites):
            lbs = np.log([s[1][i] for s in single])
            th0 += [np.median([s[0][i] for s in single]), np.median(lbs), -R*np.polyfit(x, lbs, 1)[0]]
        starts.append(th0)
    except Exception:
        pass
    qmax, pmed = 1.2*n.max(), np.median(p)
    for H in (-30e3, -60e3):
        if sites == 1:
            for f in (1.0, 2.0):
                starts.append([f*qmax, np.log(1/pmed), H])
        else:
            for f1 in (0.3, 0.7):
                for rb in (10, 1000):
                    starts.append([f1*qmax, np.log(np.sqrt(rb)/pmed), H,
                                   (1 - f1)*qmax, np.log(1/(pmed*np.sqrt(rb))), 0.7*H])
    lo = [0, -60, -400e3]*sites
    hi = [100*n.max(), 60, 100e3]*sites
    best = None
    for th0 in starts:
        th0 = np.clip(th0, np.array(lo) + 1e-9, np.array(hi) - 1e-9)
        try:
            r = least_squares(lambda th: model(th, p, dT) - n, th0, bounds=(lo, hi), x_scale="jac", max_nfev=3000)
        except Exception:
            continue
        if best is None or r.cost < best.cost:
            best = r
    if best is None:
        raise RuntimeError("Global Langmuir fit failed")
    th = best.x
    s2 = 2*best.cost/max(len(n) - len(th), 1)
    try:
        cov = np.linalg.inv(best.jac.T @ best.jac)*s2
    except np.linalg.LinAlgError:
        cov = np.full((len(th), len(th)), np.nan)
    site_list = []
    for i in range(sites):
        j = 3*i
        q, lb, H = th[j:j + 3]
        v_lb, v_H, c = cov[j + 1, j + 1], cov[j + 2, j + 2], cov[j + 1, j + 2]
        # ΔS = R·ln(b_ref·p0) + ΔH/T_ref     (from ln(b·p0) = ΔS/R − ΔH/(R·T) at T = T_ref)
        S = R*(lb + np.log(P0_BAR)) + H/T_ref
        v_S = R**2*v_lb + v_H/T_ref**2 + 2*R*c/T_ref
        site_list.append(dict(nsat=q, nsat_err=np.sqrt(cov[j, j]), lb_ref=lb, H=H, H_err=np.sqrt(v_H),
                              S=S, S_err=np.sqrt(max(v_S, 0))))
    site_list.sort(key=lambda s: -s["lb_ref"])     # site 1 = higher affinity at T_ref
    g = dict(sites=site_list, T_ref=T_ref, n_sites=sites)
    g["b"] = lambda T_K, i: np.exp(g["sites"][i]["lb_ref"] - g["sites"][i]["H"]/R*(1/T_K - 1/T_ref))
    return g


_SHARED_CACHE = {}


def fit_langmuir_shared_nsat(data, temps, sites):
    """Simultaneous fit (computed once for the same data and number of sites)."""
    key = (sites, tuple(temps), pd.util.hash_pandas_object(data[["T_K", "p_bar", "n"]], index=False).sum())
    if key not in _SHARED_CACHE:
        print(f"   ({'single-site Langmuir' if sites == 1 else 'dual-site Langmuir'} fit with shared nsat in progress...)")
        _SHARED_CACHE[key] = _fit_langmuir_shared_nsat(data, temps, sites)
    return _SHARED_CACHE[key]


def _fit_langmuir_shared_nsat(data, temps, sites):
    """Simultaneous fit of all isotherms: nsat_i common to all T, b_i free at each T
       (no assumption on how b depends on T). Parameters: sites + sites·(number of T).
       Returns dict with nsat, nsat_err (arrays, one per site) and b, b_err (arrays T x site, 1/bar)."""
    nT = len(temps)
    p, n = data.p_bar.to_numpy(float), data.n.to_numpy(float)
    idx = np.array([temps.index(float(T)) for T in data.T_K])

    def model(th):
        q = th[:sites]
        b = np.exp(th[sites:].reshape(nT, sites))[idx]          # one row per data point
        return (q*b*p[:, None]/(1 + b*p[:, None])).sum(axis=1)

    starts = []
    try:                                         # 1. from the global (Arrhenius) fit
        g = fit_langmuir_global(data, temps, sites)
        q0 = [s["nsat"] for s in g["sites"]]
        starts.append(np.r_[q0, np.log([[g["b"](T, i) for i in range(sites)] for T in temps]).ravel()])
    except Exception:
        pass
    try:                                         # 2. from the free fits of the single isotherms
        single = [fit_langmuir_one_T(data[data.T_K == T].n.to_numpy(), data[data.T_K == T].p_bar.to_numpy(), sites)
                  for T in temps]
        q0 = np.median([s[0] for s in single], axis=0)
        starts.append(np.r_[q0, np.log([s[1] for s in single]).ravel()])
    except Exception:
        pass
    if not starts:
        raise RuntimeError("no starting values for the shared-nsat fit")
    lo = np.r_[[0]*sites, [-60]*(sites*nT)]
    hi = np.r_[[100*n.max()]*sites, [60]*(sites*nT)]
    best = None
    for th0 in starts:
        try:
            r = least_squares(lambda th: model(th) - n, np.clip(th0, lo + 1e-9, hi - 1e-9),
                              bounds=(lo, hi), x_scale="jac", max_nfev=5000)
        except Exception:
            continue
        if best is None or r.cost < best.cost:
            best = r
    if best is None:
        raise RuntimeError("shared-nsat Langmuir fit failed")
    th = best.x
    s2 = 2*best.cost/max(len(n) - len(th), 1)
    try:
        err = np.sqrt(np.abs(np.diag(np.linalg.inv(best.jac.T @ best.jac)*s2)))
    except np.linalg.LinAlgError:
        err = np.full(len(th), np.nan)
    q, eq = th[:sites], err[:sites]
    lb, elb = th[sites:].reshape(nT, sites), err[sites:].reshape(nT, sites)
    order = np.argsort(-lb.mean(axis=0))          # site 1 = higher affinity (on average)
    b = np.exp(lb[:, order])
    return dict(kind="shared", nsat=q[order], nsat_err=eq[order], b=b, b_err=b*elb[:, order], temps=list(temps))


def make_models(data, temps, method, nsat_from_global=False):
    """For each T: f(n) -> p [bar]. Returns models, parameters (one dict per T), descriptions, global fit."""
    models, params, descr = {}, [], {}
    if method in LANGMUIR_FAMILY:
        k = LANGMUIR_FAMILY[method]
        is_global = method.endswith("_global")
        is_shared = method.endswith("_shared_nsat")
        if is_shared:
            g = fit_langmuir_shared_nsat(data, temps, k)
        else:
            g = fit_langmuir_global(data, temps, k) if (is_global or nsat_from_global) else None
        name = {1: "single-site Langmuir  n = nsat·b·p/(1+b·p)",
                2: "dual-site Langmuir  n = nsat,1·b1·p/(1+b1·p) + nsat,2·b2·p/(1+b2·p)"}[k]
        for j, T in enumerate(temps):
            d = data[data.T_K == T]
            n, p = d.n.to_numpy(), d.p_bar.to_numpy()
            if is_shared:
                qs, eq = g["nsat"], g["nsat_err"]
                bs, eb = g["b"][j], g["b_err"][j]
                descr[T] = name + "  — simultaneous fit of all isotherms: nsat common, b free at each T"
            elif is_global:
                qs = np.array([s["nsat"] for s in g["sites"]])
                eq = np.array([s["nsat_err"] for s in g["sites"]])
                bs = np.array([g["b"](T, i) for i in range(k)])
                eb = np.full(k, np.nan)
                descr[T] = name + "  — global fit: nsat common, b_i(T) = exp(ΔS_i/R)·exp(−ΔH_i/RT)/p0"
            else:
                qf = [s["nsat"] for s in g["sites"]] if nsat_from_global else None
                qs, bs, eq, eb = fit_langmuir_one_T(n, p, k, nsat_fixed=qf)
                descr[T] = name + ("  — nsat fixed from the global fit, b free" if nsat_from_global
                                   else "  — fit of this isotherm only")
            models[T] = (lambda nq, qs=qs, bs=bs: langmuir_inverse_p(nq, qs, bs))
            n_pred = langmuir(p, qs, bs)
            par = dict(T_K=T)
            for i in range(k):
                par.update({f"nsat{i+1}": qs[i], f"nsat{i+1}_err": eq[i],
                            f"b{i+1}_1/bar": bs[i], f"b{i+1}_err": eb[i]})
            par.update(R2=1 - np.sum((n - n_pred)**2)/np.sum((n - n.mean())**2),
                       RMSE_n=np.sqrt(np.mean((n - n_pred)**2)))
            params.append(par)
        return models, params, descr, g
    for T in temps:
        d = data[data.T_K == T]
        f, desc, par = build_model(d.n.to_numpy(), d.p_bar.to_numpy(), T, method)
        models[T] = f
        params.append(dict(T_K=T, **par))
        descr[T] = desc
    return models, params, descr, None


def site_rows(i, nsat, nsat_err=None):
    """Rows for the saturation capacity of site i (user unit, and mmol/g if possible)."""
    rows = {f"nsat,{i} ({LOADING_UNIT})": (nsat, nsat_err)}
    if MMOL_FACTOR is not None and LOADING_UNIT.lower().replace(" ", "") not in ("mmol/g", "mol/kg"):
        rows[f"nsat,{i} (mmol/g)"] = (nsat*MMOL_FACTOR, None if nsat_err is None else nsat_err*MMOL_FACTOR)
    return rows


def langmuir_table(method, params, g):
    """Paper-style table: rows = parameters, columns = temperatures."""
    k = LANGMUIR_FAMILY[method]
    vh = None
    if method.endswith("_shared_nsat") and len(params) >= 2:
        vh = vant_hoff([par["T_K"] for par in params],
                       [[par[f"b{i}_1/bar"] for i in range(1, k + 1)] for par in params])
    cols = {}
    for par in params:
        T = par["T_K"]; c = {}
        for i in range(1, k + 1):
            for key, (v, _) in site_rows(i, par[f"nsat{i}"]).items():
                c[key] = v
            b = par[f"b{i}_1/bar"]
            c[f"b{i} (1/bar)"] = b
            c[f"−ΔG{i} (kJ/mol)"] = R*T*np.log(b*P0_BAR)/1000
            if g is not None and method.endswith("_global"):
                s = g["sites"][i - 1]
                c[f"−ΔS{i} (J/mol·K)"] = -s["S"]
                c[f"−ΔH{i} (kJ/mol)"] = -s["H"]/1000
            if vh is not None:
                c[f"−ΔS{i} (J/mol·K), van 't Hoff"] = -vh[i - 1]["S"]
                c[f"−ΔH{i} (kJ/mol), van 't Hoff"] = -vh[i - 1]["H"]/1000
        c["R² fit"] = par["R2"]
        cols[T_label(T)] = c
    tab = pd.DataFrame(cols)
    tab.index.name = "Parameter"
    return tab


def global_errors_table(g):
    rows = {}
    for i, s in enumerate(g["sites"], 1):
        for key, ve in site_rows(i, s["nsat"], s["nsat_err"]).items():
            rows[key] = ve
        rows[f"−ΔS{i} (J/mol·K)"] = (-s["S"], s["S_err"])
        rows[f"−ΔH{i} (kJ/mol)"] = (-s["H"]/1000, s["H_err"]/1000)
    return pd.DataFrame(rows, index=["value", "standard error"]).T


def shared_errors_table(g):
    """Shared-nsat fit: nsat with standard errors, and ΔH, ΔS from the van 't Hoff line of the b."""
    vh = vant_hoff(g["temps"], list(g["b"])) if len(g["temps"]) >= 2 else None
    rows = {}
    for i in range(len(g["nsat"])):
        for key, ve in site_rows(i + 1, g["nsat"][i], g["nsat_err"][i]).items():
            rows[key] = ve
        if vh is not None:
            rows[f"−ΔS{i+1} (J/mol·K), van 't Hoff"] = (-vh[i]["S"], vh[i]["S_err"])
            rows[f"−ΔH{i+1} (kJ/mol), van 't Hoff"] = (-vh[i]["H"]/1000, vh[i]["H_err"]/1000)
    return pd.DataFrame(rows, index=["value", "standard error"]).T


def isosteric_enthalpy(models, loadings, temps):
    """Pressures at constant loading and Clausius–Clapeyron regression for each loading."""
    P = pd.DataFrame({f"p at {T_label(T)} ({PRESSURE_UNIT})": [float(models[T](x))/P_FACTOR for x in loadings]
                      for T in temps}, index=pd.Index(loadings, name=f"n ({LOADING_UNIT})"))
    invT = 1/np.array(temps)
    rows = []
    for x, row in P.iterrows():
        lnp = np.log(row.to_numpy(float))
        if not np.all(np.isfinite(lnp)):
            rows.append(dict(n=x, H=np.nan, H_err=np.nan, R2=np.nan, slope=np.nan, intercept=np.nan))
            continue
        r = linregress(invT, lnp)
        rows.append(dict(n=x, H=-R*r.slope/1000, H_err=R*r.stderr/1000 if len(temps) > 2 else np.nan,
                         R2=r.rvalue**2, slope=r.slope, intercept=r.intercept))
    return P, pd.DataFrame(rows).set_index("n")


def vant_hoff(temps, bs_per_T):
    """Straight line ln(b_i·p0) vs 1/T for each site: ΔH_i = −R·slope, ΔS_i = R·intercept."""
    x = 1/np.array(temps)
    out = []
    for i in range(len(bs_per_T[0])):
        y = np.log(np.array([b[i] for b in bs_per_T])*P0_BAR)
        r = linregress(x, y)
        ok = len(temps) > 2
        out.append(dict(H=-R*r.slope, H_err=R*r.stderr if ok else np.nan,
                        S=R*r.intercept, S_err=R*r.intercept_stderr if ok else np.nan,
                        R2=r.rvalue**2, x=x, y=y, slope=r.slope, intercept=r.intercept))
    return out


def langmuir_SI_set(data, temps, k, kind):
    """One set of Langmuir/DSL parameters: table + b for each T.
       kind = 'global' (Arrhenius global fit), 'vant_hoff' (nsat fixed from the global fit, b at each T)
       or 'shared' (simultaneous fit with shared nsat, b free at each T); the last two use van 't Hoff."""
    if kind == "shared":
        g = fit_langmuir_shared_nsat(data, temps, k)
        qs, eq = g["nsat"], g["nsat_err"]
    else:
        g = fit_langmuir_global(data, temps, k)
        qs = np.array([s["nsat"] for s in g["sites"]])
        eq = np.array([s["nsat_err"] for s in g["sites"]])
    if kind == "shared":
        bs_T = list(g["b"])
        vh = HS = vant_hoff(temps, bs_T)
    elif kind == "global":
        bs_T = [np.array([g["b"](T, i) for i in range(k)]) for T in temps]
        HS = [dict(H=s["H"], H_err=s["H_err"], S=s["S"], S_err=s["S_err"]) for s in g["sites"]]
        vh = None
    else:
        bs_T = []
        for T in temps:
            d = data[data.T_K == T]
            bs_T.append(fit_langmuir_one_T(d.n.to_numpy(), d.p_bar.to_numpy(), k, nsat_fixed=qs)[1])
        vh = HS = vant_hoff(temps, bs_T)
    cols, errs = {}, {}
    for T, bs in zip(temps, bs_T):
        c = {}
        d = data[data.T_K == T]
        n = d.n.to_numpy()
        n_pred = langmuir(d.p_bar.to_numpy(), qs, bs)
        for i in range(k):
            j = i + 1
            for key, (v, e) in site_rows(j, qs[i], eq[i]).items():
                c[key] = v; errs[key] = e
            c[f"b{j} (1/bar)"] = bs[i]
            c[f"−ΔG{j} (kJ/mol)"] = R*T*np.log(bs[i]*P0_BAR)/1000
            c[f"−ΔS{j} (J/mol·K)"] = -HS[i]["S"];        errs[f"−ΔS{j} (J/mol·K)"] = HS[i]["S_err"]
            c[f"−ΔH{j} (kJ/mol)"] = -HS[i]["H"]/1000;    errs[f"−ΔH{j} (kJ/mol)"] = HS[i]["H_err"]/1000
            if vh is not None:
                c[f"R² van 't Hoff, site {j}"] = vh[i]["R2"]
        c["R² fit of the isotherm"] = 1 - np.sum((n - n_pred)**2)/np.sum((n - n.mean())**2)
        cols[T_label(T)] = c
    tab = pd.DataFrame(cols)
    tab["standard error"] = pd.Series(errs)
    tab.index.name = "Parameter"
    return tab, bs_T, g


# ==============================================================================
# 3. RAW DATA
# Check: number of points, loading and pressure range of each isotherm, temperatures read.
# ==============================================================================

if METHOD not in METHODS:
    raise SystemExit(f"METHOD = {METHOD!r} is not known. Use one of {METHODS}")
if METHOD == "gab" and ADSORBATE != "H2O":
    raise SystemExit('METHOD = "gab" needs the saturation pressure of water: use it only with ADSORBATE = "H2O"')
if PRESSURE_UNIT.lower() not in PRESSURE_TO_BAR:
    raise SystemExit(f"PRESSURE_UNIT = {PRESSURE_UNIT!r} is not known. Use one of {list(PRESSURE_TO_BAR)}")
if TEMPERATURE_UNIT.upper() not in ("C", "K"):
    raise SystemExit('TEMPERATURE_UNIT must be "C" or "K"')
P_FACTOR = PRESSURE_TO_BAR[PRESSURE_UNIT.lower()]          # user pressure unit -> bar
MOLAR_MASS, H_REF, H_REF_LABEL = adsorbate_info()
MMOL_FACTOR = to_mmol_per_g(LOADING_UNIT, MOLAR_MASS)

if INPUT_FILE is None:                                     # file-selection window
    try:
        import tkinter as tk
        from tkinter import filedialog
        _root = tk.Tk(); _root.withdraw(); _root.attributes("-topmost", True)
        INPUT_FILE = filedialog.askopenfilename(
            title="Choose the file with the isotherms",
            filetypes=[("Excel or CSV", "*.xlsx *.xls *.xlsm *.csv"), ("All files", "*.*")])
        _root.destroy()
    except Exception:                                      # no window available: ask for the path
        INPUT_FILE = input("Path of the file with the isotherms: ").strip().strip('"')
    if not INPUT_FILE:
        raise SystemExit("No file selected.")
INPUT_FILE = Path(INPUT_FILE).resolve()
OUT_FOLDER = INPUT_FILE.parent                              # results go next to the input file
print(f"Input file: {INPUT_FILE}")
EXCEL_OUT = OUT_FOLDER / f"{INPUT_FILE.stem}_isosteric_enthalpy.xlsx"
FIGURE_FOLDER = OUT_FOLDER / f"{INPUT_FILE.stem}_figures"
FIGURE_FOLDER.mkdir(exist_ok=True)

all_data, layout = read_data(INPUT_FILE, SHEET)
excluded = np.zeros(len(all_data), bool)
for T_e, n_e in EXCLUDE:
    excluded |= np.isclose(all_data["T"], T_e) & np.isclose(all_data.n, n_e, rtol=1e-4)
if EXCLUDE and excluded.sum() != len(EXCLUDE):
    print("WARNING: some points listed in EXCLUDE were not found in the data")
all_data["excluded"] = excluded
data = all_data[~excluded].reset_index(drop=True)
TEMPS = [float(t) for t in sorted(data.T_K.unique())]
if len(TEMPS) < 2:
    raise SystemExit("At least two isotherms (two temperatures) are needed.")

print(f"Layout read: {layout}   |   temperatures: {[T_label(T) for T in TEMPS]}   |   "
      f"excluded points: {excluded.sum()}\n")
summary = data.groupby("T_K").agg(points=("n", "size"), n_min=("n", "min"), n_max=("n", "max"),
                                  p_min=("p", "min"), p_max=("p", "max"))
summary.index = [T_label(T) for T in summary.index]
show(summary)
if ADSORBATE == "H2O":
    aw = data.p_bar/p_sat_water_bar(data.T_K)
    if (aw > 1).any():
        print("WARNING: some points have p > p_sat of water: check PRESSURE_UNIT or the temperatures\n")

colors = dict(zip(TEMPS, plt.cm.viridis(np.linspace(0.1, 0.85, len(TEMPS)))))
P_LABEL = f"p ({PRESSURE_UNIT})"
N_LABEL = f"n ({LOADING_UNIT})"
fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for T in TEMPS:
    d = data[data.T_K == T]
    for a in ax:
        a.plot(d.p, d.n, "o-", color=colors[T], label=T_label(T))
e = all_data[all_data.excluded]
for a in ax:
    if len(e):
        a.plot(e.p, e.n, "rx", ms=10, label="excluded")
    a.set(xlabel=P_LABEL, ylabel=N_LABEL)
    a.legend(); a.grid(alpha=.3)
ax[0].set_title("Isotherms as read")
ax[1].set(xscale="log", title="Isotherms as read (log pressure axis)")
plt.tight_layout(); end_figure(1)
show(all_data[["T", "p", "n", "excluded"]].rename(
    columns={"T": f"T ({'°C' if TEMPERATURE_UNIT.upper() == 'C' else 'K'})", "p": P_LABEL, "n": N_LABEL}))


# ==============================================================================
# 4. INTERPOLATION / FIT OF EACH ISOTHERM
# Check: the curves must follow the points without oscillations (left);
#   pchip / linear: leave-one-out error (right): large errors = points too sparse or an outlier;
#   fitted models: small residuals without systematic trends, R² close to 1, sensible parameters.
# ==============================================================================

models, params, descr, GLOBAL = make_models(data, TEMPS, METHOD, FIX_NSAT_FROM_GLOBAL_FIT)
check = []
lang_tab = glob_err_tab = None
if METHOD in LANGMUIR_FAMILY:
    lang_tab = langmuir_table(METHOD, params, GLOBAL)
    if GLOBAL is not None:
        glob_err_tab = shared_errors_table(GLOBAL) if GLOBAL.get("kind") == "shared" else global_errors_table(GLOBAL)
for T in TEMPS:
    d = data[data.T_K == T]
    n, p = d.n.to_numpy(), d.p_bar.to_numpy()
    f = models[T]
    print(f"{T_label(T)}: {descr[T]}")
    if METHOD in FITTED:
        for ni, pi in zip(n, p):
            pm = float(f(ni))
            check.append({"T": T_label(T), N_LABEL: ni, f"p measured ({PRESSURE_UNIT})": pi/P_FACTOR,
                          f"p model ({PRESSURE_UNIT})": pm/P_FACTOR, "error on p (%)": 100*(pm/pi - 1)})
    else:
        for i in range(1, len(n) - 1):                     # internal points only
            keep = np.ones(len(n), bool); keep[i] = False
            fi, _, _ = build_model(n[keep], p[keep], T, METHOD)
            pm = float(fi(n[i]))
            check.append({"T": T_label(T), N_LABEL: n[i], f"p measured ({PRESSURE_UNIT})": p[i]/P_FACTOR,
                          f"p model ({PRESSURE_UNIT})": pm/P_FACTOR, "error on p (%)": 100*(pm/p[i] - 1)})
check = pd.DataFrame(check)
check_label = "fit residual" if METHOD in FITTED else "leave-one-out error"

fig, ax = plt.subplots(1, 2, figsize=(11, 4))
for T in TEMPS:
    d = data[data.T_K == T]
    nn = np.linspace(d.n.min(), d.n.max(), 400)
    ax[0].plot(d.n, d.p, "o", color=colors[T], label=T_label(T))
    ax[0].plot(nn, models[T](nn)/P_FACTOR, "-", color=colors[T])
    c = check[check["T"] == T_label(T)]
    ax[1].plot(c[N_LABEL], c["error on p (%)"], "o-", color=colors[T], label=T_label(T))
ax[0].set(yscale="log", xlabel=N_LABEL, ylabel=P_LABEL + "  (log scale)", title=f"Method: {METHOD}")
ax[1].axhline(0, color="k", lw=.8)
ax[1].set(xlabel=N_LABEL, ylabel="error on p (%)", title=check_label)
for a in ax:
    a.legend(); a.grid(alpha=.3)
plt.tight_layout(); end_figure(2)

if METHOD in FITTED:
    fp = pd.DataFrame(params)
    fp.insert(0, "T", [T_label(T) for T in fp.T_K]); fp = fp.drop(columns="T_K").set_index("T")
    print(f"Fitted parameters (loadings in {LOADING_UNIT}" + (", b in 1/bar):" if METHOD != "gab" else "):"))
    show(fp)
if lang_tab is not None:
    print("Langmuir parameters as a table (p0 = 1 bar; site 1 = higher affinity):")
    show(lang_tab)
    if glob_err_tab is not None:
        if GLOBAL.get("kind") == "shared":
            print("Simultaneous fit with shared nsat: nsat ± standard error; ΔH, ΔS from van 't Hoff of the b")
        else:
            print(f"Global fit (T_ref = {T_label(GLOBAL['T_ref'])}): values and standard errors")
        show(glob_err_tab)
    if METHOD in ("langmuir", "dsl"):
        print("Note: one isotherm only determines b_i(T), i.e. ΔG_i = ΔH_i − T·ΔS_i;\n"
              "      ΔH_i and ΔS_i separately need the global fit or the van 't Hoff plot (section 10).\n")
if len(check):
    print(f"{check_label}: max |error| = {check['error on p (%)'].abs().max():.2f} %")
    show(check.set_index(["T", N_LABEL]))


# ==============================================================================
# 5. LOADING RANGE
# Bars = measured range of each isotherm; grey = range covered by ALL isotherms (no extrapolation).
# Vertical lines = loadings where −ΔH_st is calculated (change LOADING_MIN/MAX, N_POINTS, LOADING_LIST).
# ==============================================================================

ranges = data.groupby("T_K").n.agg(["min", "max"])
n_lo, n_hi = ranges["min"].max(), ranges["max"].min()
if n_lo >= n_hi:
    raise SystemExit("The isotherms have no loading range in common: −ΔH_st cannot be calculated.")
lo = n_lo if LOADING_MIN is None else LOADING_MIN
hi = n_hi if LOADING_MAX is None else LOADING_MAX
GRID = np.asarray(LOADING_LIST, float) if LOADING_LIST is not None else np.linspace(lo, hi, N_POINTS)
outside = (GRID < n_lo) | (GRID > n_hi)

fig, ax = plt.subplots(figsize=(11, 2.2 + 0.35*len(TEMPS)))
ax.axvspan(n_lo, n_hi, color="0.88", label="common range")
for i, T in enumerate(TEMPS):
    d = data[data.T_K == T]
    ax.plot([d.n.min(), d.n.max()], [i, i], "-", lw=6, color=colors[T], alpha=.6)
    ax.plot(d.n, np.full(len(d), i), "o", color=colors[T])
ax.vlines(GRID[~outside], -0.6, len(TEMPS) - 0.4, color="k", lw=.8, label="loadings used")
if outside.any():
    ax.vlines(GRID[outside], -0.6, len(TEMPS) - 0.4, color="r", lw=1.2, label="outside common range (discarded)")
ax.set(yticks=range(len(TEMPS)), yticklabels=[T_label(T) for T in TEMPS], xlabel=N_LABEL)
ax.legend(loc="upper right", fontsize=8); plt.tight_layout(); end_figure(3)

print(f"Common loading range: {n_lo:.5g} – {n_hi:.5g} {LOADING_UNIT}")
if outside.any():
    print(f"WARNING: {outside.sum()} loadings outside the common range are discarded (no extrapolation)")
GRID = GRID[~outside]
if len(GRID) == 0:
    raise SystemExit("No loading left inside the common range: check LOADING_MIN, LOADING_MAX, LOADING_LIST.")
print(f"Number of loadings used: {len(GRID)}\n")


# ==============================================================================
# 6. ISOSTERES: PRESSURE AT CONSTANT LOADING
# The table usually made by hand: for each loading, the pressure read on each isotherm.
# Check that, at constant loading, the pressure increases with temperature.
# ==============================================================================

P, reg = isosteric_enthalpy(models, GRID, TEMPS)
not_increasing = ~(np.diff(P.to_numpy(), axis=1) > 0).all(axis=1)
if not_increasing.any():
    print(f"WARNING: at {not_increasing.sum()} loadings p does not increase with T:",
          np.round(GRID[not_increasing], 5))
show(P)


# ==============================================================================
# 7. CLAUSIUS–CLAPEYRON STRAIGHT LINES
# One straight line ln p vs 1/T for each loading. Points should be well aligned (R² close to 1).
# With 3 temperatures the standard error of the slope has only 1 degree of freedom: indicative only.
# ==============================================================================

invT = 1/np.array(TEMPS)
T_for_ref = (np.mean(TEMPS) if T_REFERENCE_H2O is None else
             T_REFERENCE_H2O + (273.15 if TEMPERATURE_UNIT.upper() == "C" else 0.0))
H_ref = None if H_REF is None else float(H_REF(T_for_ref))
if H_ref is not None and ADSORBATE == "H2O":
    H_REF_LABEL = f"ΔvapH water ({T_label(T_for_ref)})"

fig, ax = plt.subplots(figsize=(7, 5))
cmap = plt.cm.plasma(np.linspace(0, .9, len(P)))
xx = np.linspace(invT.min(), invT.max(), 2)
for (x, row), c in zip(P.iterrows(), cmap):
    ax.plot(invT*1000, np.log(row.to_numpy(float)), "o", color=c)
    ax.plot(xx*1000, reg.loc[x, "intercept"] + reg.loc[x, "slope"]*xx, "-", color=c, lw=.8)
sm = plt.cm.ScalarMappable(cmap="plasma", norm=plt.Normalize(GRID.min(), GRID.min() + (GRID.max() - GRID.min())/0.9))
plt.colorbar(sm, ax=ax, label=N_LABEL)
ax.set(xlabel="1000/T (1/K)", ylabel=f"ln p   (p in {PRESSURE_UNIT})", title="Isosteres")
ax.grid(alpha=.3)
plt.tight_layout(); end_figure(4)

cc = reg[["slope", "intercept", "R2", "H", "H_err"]].rename(columns={
    "slope": "slope (K)", "intercept": f"intercept (ln {PRESSURE_UNIT})", "R2": "R²",
    "H": "-ΔH_st (kJ/mol)", "H_err": "standard error (kJ/mol)"})
cc.index.name = N_LABEL
print(f"Lowest R²: {reg.R2.min():.5f}  (at n = {reg.R2.idxmin():.5g} {LOADING_UNIT})")
show(cc)


# ==============================================================================
# 8. RESULTS
# ==============================================================================

results = pd.DataFrame(index=pd.Index(GRID, name=N_LABEL))
results["-ΔH_st (kJ/mol)"] = reg.H.to_numpy()
results["standard error (kJ/mol)"] = reg.H_err.to_numpy()
results["R² Clausius-Clapeyron"] = reg.R2.to_numpy()
if MOLAR_MASS:
    results["-ΔH_st (kJ/kg of adsorbate)"] = reg.H.to_numpy()/MOLAR_MASS*1000
if MMOL_FACTOR is not None and LOADING_UNIT.lower().replace(" ", "") not in ("mmol/g", "mol/kg"):
    results.insert(0, "n (mmol/g)", GRID*MMOL_FACTOR)
if H_ref is not None:
    print(f"Reference enthalpy: {H_REF_LABEL} = {H_ref:.3f} kJ/mol")
    results["-ΔH_st − ΔH_ref (kJ/mol)"] = reg.H.to_numpy() - H_ref
    if MOLAR_MASS:
        results["-ΔH_st − ΔH_ref (kJ/kg of adsorbate)"] = (reg.H.to_numpy() - H_ref)/MOLAR_MASS*1000

fig, ax = plt.subplots(1, 2 if H_ref is not None else 1, figsize=(11 if H_ref is not None else 6.5, 4.2),
                       squeeze=False)
ax = ax[0]
ax[0].errorbar(GRID, reg.H, yerr=reg.H_err, fmt="o-", capsize=2, label="−ΔH$_{st}$")
if H_ref is not None:
    ax[0].axhline(H_ref, color="0.5", ls=":", label=H_REF_LABEL)
    ax[1].plot(GRID, reg.H - H_ref, "s-", color="C1")
    ax[1].set(xlabel=N_LABEL, ylabel="kJ/mol", title="−ΔH$_{st}$ − ΔH$_{ref}$")
    ax[1].grid(alpha=.3)
ax[0].set(xlabel=N_LABEL, ylabel="kJ/mol", title=f"Isosteric enthalpy of adsorption ({METHOD})")
ax[0].legend(); ax[0].grid(alpha=.3)
plt.tight_layout(); end_figure(5)


# ==============================================================================
# 9. COMPARISON BETWEEN METHODS
# Same data, same loadings: only the way p(n) is read on each isotherm changes.
# Where the curves coincide the result does not depend on the method.
# Before trusting a model look at R² of its fit to the ISOTHERMS (legend), not at the isosteres:
# a wrong model can give perfectly aligned isosteres and a wrong enthalpy.
# ==============================================================================

comparison = None
if COMPARE_METHODS:
    curves, legend_info, hidden, styles = {}, {}, set(), {}
    variants = [("pchip", "pchip", False, "o-"), ("linear", "linear", False, "^--"),
                ("gab", "gab", False, "s-"),
                ("langmuir", "langmuir", False, "x:"), ("langmuir (nsat fixed)", "langmuir", True, "1:"),
                ("langmuir_global", "langmuir_global", False, "+:"),
                ("langmuir_shared_nsat", "langmuir_shared_nsat", False, "*:"),
                ("dsl", "dsl", False, "D-"), ("dsl (nsat fixed)", "dsl", True, "d-"),
                ("dsl_shared_nsat", "dsl_shared_nsat", False, "P-."),
                ("dsl_global", "dsl_global", False, "v-")]
    chosen = METHOD + (" (nsat fixed)" if METHOD in ("langmuir", "dsl") and FIX_NSAT_FROM_GLOBAL_FIT else "")
    for name, m, fixed, style in variants:
        if m == "gab" and ADSORBATE != "H2O":
            continue                                    # GAB only for water
        styles[name] = style
        try:
            mod_m, par_m, _, _ = make_models(data, TEMPS, m, fixed)
            _, reg_m = isosteric_enthalpy(mod_m, GRID, TEMPS)
            curves[name] = reg_m.H
            fit_r2 = min(pm["R2"] for pm in par_m) if m in FITTED else None
            legend_info[name] = (f"lowest R² of the isotherm fits = {fit_r2:.4f}" if fit_r2 is not None
                                 else "passes through the points")
            if fit_r2 is not None and fit_r2 < R2_MIN_FOR_COMPARISON_PLOT:
                print(f"   {name}: lowest R² of the isotherm fits = {fit_r2:.3f} < {R2_MIN_FOR_COMPARISON_PLOT}"
                      " → not drawn (it stays in the table)")
                hidden.add(name)
        except Exception as ex:
            print(f"   {name}: cannot be calculated ({ex})")
    comparison = pd.DataFrame(curves)
    comparison.columns = [f"-ΔH_st (kJ/mol), {c}" for c in comparison.columns]
    comparison.index = pd.Index(GRID, name=N_LABEL)
    fig, ax = plt.subplots(figsize=(8.5, 5.5))
    for name, y in curves.items():
        if name in hidden:
            continue
        ax.plot(GRID, y, styles[name], ms=4, lw=2.5 if name == chosen else 1.2,
                label=f"{name}{'  (chosen)' if name == chosen else ''}  —  {legend_info[name]}")
    if H_ref is not None:
        ax.axhline(H_ref, color="0.5", ls=":", label=H_REF_LABEL)
    ax.set(xlabel=N_LABEL, ylabel="−ΔH$_{st}$ (kJ/mol)", title="Isosteric enthalpy: comparison between methods")
    ax.legend(fontsize=8); ax.grid(alpha=.3)
    plt.tight_layout(); end_figure(6)
    show(comparison)


# ==============================================================================
# 10. LANGMUIR / DUAL-SITE LANGMUIR PARAMETERS FOR THE SUPPORTING INFORMATION
#   A. DSL global fit             : nsat_i, ΔS_i, ΔH_i common to all temperatures (6 parameters)
#   B. DSL, nsat fixed from A     : b_i fitted at each T; ΔH_i, ΔS_i from the van 't Hoff line
#   C. DSL, shared nsat           : one simultaneous fit, nsat_i common, b_i free at each T;
#                                   ΔH_i, ΔS_i from the van 't Hoff line
#   D, E, F. single-site Langmuir : as A, B, C
# Errors of ΔH, ΔS in B, C, E, F come from the van 't Hoff regression only (nsat taken as exact).
# Figure 7: circles = b with nsat fixed from the global fit (B, E), squares = b from the shared-nsat
#           fit (C, F), solid/dash-dot lines = their van 't Hoff lines, dashed line = global fit (A, D).
#           If the points lie on the lines, the model is consistent across temperatures.
# ==============================================================================

SI_blocks, vh_points = [], []
if LANGMUIR_SI_PARAMETERS:
    definitions = [
        ("A. Dual-site Langmuir, global fit (nsat, ΔS, ΔH common to all temperatures)", 2, "global"),
        ("B. Dual-site Langmuir, nsat fixed from fit A, b fitted at each T, ΔH and ΔS from van 't Hoff", 2, "vant_hoff"),
        ("C. Dual-site Langmuir, nsat shared in a simultaneous fit, b free at each T, ΔH and ΔS from van 't Hoff",
         2, "shared"),
        ("D. Single-site Langmuir, global fit (nsat, ΔS, ΔH common to all temperatures)", 1, "global"),
        ("E. Single-site Langmuir, nsat fixed from fit D, b fitted at each T, ΔH and ΔS from van 't Hoff", 1, "vant_hoff"),
        ("F. Single-site Langmuir, nsat shared in a simultaneous fit, b free at each T, ΔH and ΔS from van 't Hoff",
         1, "shared")]
    done = {}
    for title, k, kind in definitions:
        try:
            tab, bs_T, g = langmuir_SI_set(data, TEMPS, k, kind)
        except Exception as ex:
            print(f"{title}: cannot be calculated ({ex})")
            continue
        SI_blocks.append((title, tab))
        done[(k, kind)] = (bs_T, g)
        print(title)
        show(tab)
        for T, bs in zip(TEMPS, bs_T):
            for i, b in enumerate(bs):
                vh_points.append({"set": title[0], "site": i + 1, "T": T_label(T), "T (K)": T,
                                  "1000/T (1/K)": 1000/T, "ln(b·p0)": np.log(b*P0_BAR)})
    print("Convention: b_i = exp(ΔS_i/R)·exp(−ΔH_i/(R·T))/p0, p0 = 1 bar; site 1 = higher affinity.\n"
          "−ΔG_i = R·T·ln(b_i·p0) is the only quantity a single isotherm determines.\n")

    fig, axs = plt.subplots(1, 2, figsize=(11, 7.5))
    xx = np.linspace(1/max(TEMPS), 1/min(TEMPS), 50)
    for ax, k, name in ((axs[0], 2, "Dual-site Langmuir"), (axs[1], 1, "Single-site Langmuir")):
        if (k, "vant_hoff") not in done or (k, "global") not in done:
            ax.set_visible(False)
            continue
        bs_T, _ = done[(k, "vant_hoff")]
        _, g = done[(k, "global")]
        vh = vant_hoff(TEMPS, bs_T)
        vh_sh = vant_hoff(TEMPS, done[(k, "shared")][0]) if (k, "shared") in done else None
        for i in range(k):
            c = f"C{i}"
            s = g["sites"][i]
            ax.plot(vh[i]["x"]*1000, vh[i]["y"], "o", color=c, label=f"site {i+1}: b, nsat fixed from global fit")
            ax.plot(xx*1000, vh[i]["intercept"] + vh[i]["slope"]*xx, "-", color=c, lw=1,
                    label=f"   van 't Hoff: −ΔH = {-vh[i]['H']/1000:.1f} kJ/mol, −ΔS = {-vh[i]['S']:.0f} J/mol·K")
            if vh_sh is not None:
                ax.plot(vh_sh[i]["x"]*1000, vh_sh[i]["y"], "s", mfc="none", color=c, ms=8,
                        label=f"site {i+1}: b, shared-nsat fit")
                ax.plot(xx*1000, vh_sh[i]["intercept"] + vh_sh[i]["slope"]*xx, "-.", color=c, lw=1,
                        label=f"   van 't Hoff: −ΔH = {-vh_sh[i]['H']/1000:.1f} kJ/mol, −ΔS = {-vh_sh[i]['S']:.0f} J/mol·K")
            ax.plot(xx*1000, s["S"]/R - s["H"]*xx/R, "--", color=c, lw=1,
                    label=f"site {i+1}, global fit: −ΔH = {-s['H']/1000:.1f} kJ/mol, −ΔS = {-s['S']:.0f} J/mol·K")
        ax.set(xlabel="1000/T (1/K)", ylabel="ln(b·p$_0$)   (p$_0$ = 1 bar)", title=name)
        ax.legend(fontsize=7, loc="upper center", bbox_to_anchor=(0.5, -0.13)); ax.grid(alpha=.3)
    plt.tight_layout(); end_figure(7)


# ==============================================================================
# 11. SAVING THE EXCEL FILE
# ==============================================================================

if SAVE_EXCEL:
    settings = {"INPUT_FILE": INPUT_FILE, "SHEET": SHEET, "layout read": layout,
                "TEMPERATURE_UNIT": TEMPERATURE_UNIT, "PRESSURE_UNIT": PRESSURE_UNIT, "LOADING_UNIT": LOADING_UNIT,
                "ADSORBATE": ADSORBATE, "molar mass (g/mol)": MOLAR_MASS,
                "reference enthalpy": f"{H_REF_LABEL} = {H_ref:.3f} kJ/mol" if H_ref is not None else None,
                "METHOD": METHOD, "FIX_NSAT_FROM_GLOBAL_FIT": FIX_NSAT_FROM_GLOBAL_FIT,
                "loading range used": f"{GRID.min():.5g} – {GRID.max():.5g} {LOADING_UNIT}",
                "N_POINTS": N_POINTS, "LOADING_LIST": LOADING_LIST, "EXCLUDE": EXCLUDE,
                "temperatures": ", ".join(T_label(T) for T in TEMPS)}
    with pd.ExcelWriter(EXCEL_OUT, engine="openpyxl") as w:
        pd.DataFrame({"setting": list(settings), "value": [str(v) for v in settings.values()]}
                     ).to_excel(w, sheet_name="settings", index=False)
        all_data[["T", "p", "n", "excluded"]].rename(columns={
            "T": f"T ({'°C' if TEMPERATURE_UNIT.upper() == 'C' else 'K'})", "p": P_LABEL, "n": N_LABEL}
        ).to_excel(w, sheet_name="data", index=False)
        if len(check):
            check.to_excel(w, sheet_name="fit_check", index=False)
        if METHOD in FITTED:
            fp.to_excel(w, sheet_name="fit_parameters")
        if lang_tab is not None:
            lang_tab.to_excel(w, sheet_name="langmuir_table")
        if glob_err_tab is not None:
            glob_err_tab.to_excel(w, sheet_name="langmuir_fit_errors")
        P.to_excel(w, sheet_name="isosteres")
        cc.to_excel(w, sheet_name="clausius_clapeyron")
        results.to_excel(w, sheet_name="results")
        if comparison is not None:
            comparison.to_excel(w, sheet_name="method_comparison")
        if SI_blocks:
            row = 0
            for title, tab in SI_blocks:
                pd.DataFrame([[title]]).to_excel(w, sheet_name="SI_langmuir_parameters", startrow=row,
                                                 header=False, index=False)
                tab.to_excel(w, sheet_name="SI_langmuir_parameters", startrow=row + 1)
                row += len(tab) + 4
            pd.DataFrame([["Convention: b_i = exp(ΔS_i/R)·exp(−ΔH_i/(R·T))/p0, p0 = 1 bar; site 1 = higher "
                           "affinity. Errors of ΔH, ΔS in B, C, E, F from the van 't Hoff regression only (nsat taken as exact)."]]
                         ).to_excel(w, sheet_name="SI_langmuir_parameters", startrow=row, header=False, index=False)
            pd.DataFrame(vh_points).to_excel(w, sheet_name="vant_Hoff_points", index=False)
        for ws in w.book.worksheets:                     # wider first column
            ws.column_dimensions["A"].width = 34
    print(f"Saved: {EXCEL_OUT}")
print(f"Figures saved in: {FIGURE_FOLDER}\n")
show(results)
