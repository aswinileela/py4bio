"""Module 10: GWAS on Lactose Intolerance (sgkit-free version).

All runnable code uses numpy / pandas / xarray / scipy / matplotlib on a small,
deterministic synthetic 1000-Genomes-like dataset shipped as data/datasets/m10_*.csv
"""

# ---------------------------------------------------------------------------
# Re-usable code pieces (each example / exercise must be self-contained,
# so the pieces are concatenated into the code that students see).
# ---------------------------------------------------------------------------

LOAD_PHENO = r'''import numpy as np
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

df = pd.read_csv("m10_phenotype.csv", sep=",", index_col="Sample")
'''

LOAD_DS = r'''import numpy as np
import pandas as pd
import xarray as xr
import seaborn as sns
import matplotlib.pyplot as plt
from scipy import stats

# --- phenotype table, variant table and the three genotype-level tables ---
df = pd.read_csv("m10_phenotype.csv", sep=",", index_col="Sample")
variants = pd.read_csv("m10_variants.csv")
gt = pd.read_csv("m10_genotypes.csv", index_col="variant_id")    # GT strings
dp = pd.read_csv("m10_depth.csv", index_col="variant_id")        # read depth
ad = pd.read_csv("m10_alt_reads.csv", index_col="variant_id")    # alt-allele reads

# GT string -> alternate allele count (-1 = missing) -> two alleles per call
dosage = gt.apply(lambda col: col.map({"0/0": 0, "0/1": 1, "1/1": 2, "./.": -1})).values
genotype = np.stack([(dosage == 2).astype(int), (dosage >= 1).astype(int)], axis=-1)
genotype[dosage < 0] = -1                      # shape (variants, samples, ploidy)

ds = xr.Dataset(
    {
        "call_genotype": (("variants", "samples", "ploidy"), genotype),
        "call_DP": (("variants", "samples"), dp.values),
        "call_AD_alt": (("variants", "samples"), ad.values),
        "variant_id": ("variants", variants["variant_id"].values),
        "variant_contig_name": ("variants", variants["contig"].values),
        "variant_position": ("variants", variants["position"].values),
        "variant_ref": ("variants", variants["ref"].values),
        "variant_alt": ("variants", variants["alt"].values),
    },
    coords={"samples": gt.columns.values},
)

# merge the phenotype table (Sample, Continent, isFemale, HydrogenTest)
ds_annotations = df.to_xarray().rename({"Sample": "samples"})
ds = ds.merge(ds_annotations, join="left")
'''

SAMPLE_QC = r'''
# --- Sample QC: call rate and mean depth per sample ---
called = (ds.call_genotype >= 0).all(dim="ploidy")           # True where the call is not missing
ds["sample_call_rate"] = called.mean(dim="variants")
dp_valid = ds.call_DP.where(ds.call_DP >= 0)                  # filter out missing
ds["sample_dp_mean"] = dp_valid.mean(dim="variants")

ds = ds.sel(samples=((ds.sample_dp_mean >= 4) & (ds.sample_call_rate >= 0.97)))
print(f"After filter, {len(ds.samples)}/200 samples remain.")
'''

VARIANT_QC = r'''
# --- Variant QC: call rate and mean depth per variant ---
ds["variant_call_rate"] = (ds.call_genotype >= 0).all(dim="ploidy").mean(dim="samples")
ds["variant_dp_mean"] = ds.call_DP.where(ds.call_DP >= 0).mean(dim="samples")

original = len(ds.variants)
ds = ds.sel(variants=((ds.variant_dp_mean >= 3) & (ds.variant_call_rate >= 0.90)))
print(f"After filter, {len(ds.variants)}/{original} variants remain.")
'''

GENO_AB = r'''
# --- Genotype QC: alternate-allele read fraction "ab" ---
ad1 = ds.call_AD_alt.where(ds.call_AD_alt >= 0)       # negative = missing
adsum = ds.call_DP.where(ds.call_DP > 0)              # total reads (0 reads -> NaN)
ab = ad1 / adsum

GT = ds.call_genotype
hom_ref = (GT == 0).all(dim="ploidy")
het = GT[:, :, 0] != GT[:, :, 1]
hom_alt = (GT == 1).all(dim="ploidy")

filter_condition_ab = ((hom_ref & (ab <= 0.1)) |
                       (het & (ab > 0.25) & (ab < 0.75)) |
                       (hom_alt & (ab >= 0.9)))
'''

GENO_NEW = r'''
filter_hom_ref = (ab <= 0.1)
filter_het = ((ab > 0.25) & (ab < 0.75))
filter_hom_alt = (ab >= 0.9)

new_gen = xr.where(filter_hom_ref, xr.DataArray([0, 0]), -1)
new_gen = xr.where(filter_het, xr.DataArray([0, 1]), new_gen)
new_gen = xr.where(filter_hom_alt, xr.DataArray([1, 1]), new_gen)
new_gen = new_gen.rename({"dim_0": "ploidy"}).transpose("variants", "samples", "ploidy")

ds["call_genotype"] = new_gen      # replace the old genotype calls with the corrected ones
'''

HWE_FUNC = r'''
def hardy_weinberg_test(ds):
    """Alt allele frequency and a 1-d.f. chi-square test of Hardy-Weinberg equilibrium."""
    # dosage = number of alternate alleles (NaN if the call is missing)
    dosage = ds.call_genotype.where(ds.call_genotype >= 0).sum(dim="ploidy", skipna=False)
    ds["call_dosage"] = dosage
    n0 = (dosage == 0).sum(dim="samples").values
    n1 = (dosage == 1).sum(dim="samples").values
    n2 = (dosage == 2).sum(dim="samples").values
    n = n0 + n1 + n2
    p = (n1 + 2 * n2) / (2 * n)                 # alternate allele frequency
    exp0, exp1, exp2 = n * (1 - p) ** 2, n * 2 * p * (1 - p), n * p ** 2
    with np.errstate(divide="ignore", invalid="ignore"):
        chi2 = (n0 - exp0) ** 2 / exp0 + (n1 - exp1) ** 2 / exp1 + (n2 - exp2) ** 2 / exp2
    hwe_p = stats.chi2.sf(chi2, 1)
    hwe_p = np.where(np.isnan(hwe_p), 1.0, hwe_p)   # monomorphic variants: nothing to test
    ds["variant_allele_frequency"] = ("variants", p)
    ds["variant_hwe_p_value"] = ("variants", hwe_p)
    return ds
'''

GWAS_FUNCS = r'''
def gwas_linear_regression(ds, covariates=None, trait="HydrogenTest"):
    """One linear regression per variant: trait ~ intercept + covariates + dosage."""
    X = ds.call_dosage.values.astype(float)                       # (variants, samples)
    X = np.where(np.isnan(X), np.nanmean(X, axis=1, keepdims=True), X)   # mean-impute missing
    y = ds[trait].values.astype(float)
    cols = [np.ones(len(y))] + [np.asarray(c, dtype=float) for c in (covariates or [])]
    C = np.column_stack(cols)
    Q, _ = np.linalg.qr(C)                                        # orthonormal basis of covariates
    y_res = y - Q @ (Q.T @ y)                                     # remove the covariates
    X_res = X - (X @ Q) @ Q.T
    ss = (X_res ** 2).sum(axis=1)
    beta = X_res @ y_res / ss
    dof = len(y) - C.shape[1] - 1
    resid = y_res[None, :] - beta[:, None] * X_res
    se = np.sqrt((resid ** 2).sum(axis=1) / dof / ss)
    t = beta / se
    out = ds.copy()
    out["variant_linreg_beta"] = ("variants", beta)
    out["variant_linreg_t_value"] = ("variants", t)
    out["variant_linreg_p_value"] = ("variants", 2 * stats.t.sf(np.abs(t), dof))
    return out


def manhattan_plot(ds):
    d = pd.DataFrame({
        "chrom": ds.variant_contig_name.values,
        "pos": ds.variant_position.values.astype(np.int64),
        "logp": -np.log10(ds.variant_linreg_p_value.values),
    })
    d["chrom_num"] = d["chrom"].str.replace("chr", "").astype(int)
    running_pos, cumulative = 0, []
    for chrom, group in d.groupby("chrom_num"):
        cumulative.append(group["pos"] + running_pos)
        running_pos += group["pos"].max()
    d["cumulative_pos"] = pd.concat(cumulative)
    fig, ax = plt.subplots(figsize=(11, 4))
    for chrom, group in d.groupby("chrom_num"):
        ax.scatter(group["cumulative_pos"], group["logp"], s=12,
                   color="steelblue" if chrom % 2 == 0 else "darkorange")
    ax.axhline(-np.log10(5e-8), color="red", linestyle="--", linewidth=1)
    ticks = d.groupby("chrom")["cumulative_pos"].median()
    ax.set_xticks(ticks.values)
    ax.set_xticklabels(ticks.index)
    ax.set_xlabel("Chromosome")
    ax.set_ylabel("-log10(p)")
    plt.show()


def qq_plot(ds):
    p = np.sort(ds.variant_linreg_p_value.values)
    n = len(p)
    expected = -np.log10(np.arange(1, n + 1) / n)
    observed = -np.log10(p)
    max_val = np.ceil(max(expected.max(), observed.max()))
    fig, ax = plt.subplots(figsize=(5, 5))
    ax.scatter(expected, observed, s=10)
    ax.plot([0, max_val], [0, max_val], color="red")
    ax.set_xlim(0, max_val)
    ax.set_ylim(0, max_val)
    ax.set_xlabel("Expected -log10(p)")
    ax.set_ylabel("Observed -log10(p)")
    plt.show()
'''

HWE_FILTER = r'''
ds = hardy_weinberg_test(ds)
ds = ds.sel(variants=((ds.variant_allele_frequency > 0.01) & (ds.variant_hwe_p_value > 1e-6)))
print(f"Samples: {len(ds.samples)}  Variants: {len(ds.variants)}")
'''

PCA_CODE = r'''
# --- PCA on standardised dosages (variants kept: <=5% missing and not constant) ---
dos = ds.call_dosage.values.astype(float)
keep = (np.isnan(dos).mean(axis=1) <= 0.05) & (np.nanstd(dos, axis=1) > 0)
dos = dos[keep]
dos = np.where(np.isnan(dos), np.nanmean(dos, axis=1, keepdims=True), dos)   # mean-impute
Z = (dos - dos.mean(axis=1, keepdims=True)) / dos.std(axis=1, keepdims=True)
U, s, Vt = np.linalg.svd(Z.T, full_matrices=False)    # samples x components
projection = U * s                                     # sample PCA projection
for k in range(4):
    ds["sample_pca_projection_%d" % k] = ("samples", projection[:, k])
'''

# code up to (and including) the HWE filter, i.e. the state at "Let's do a GWAS!"
UPTO_QC = LOAD_DS + SAMPLE_QC + VARIANT_QC + GENO_AB + GENO_NEW
UPTO_HWE = UPTO_QC + HWE_FUNC + HWE_FILTER
UPTO_LR = UPTO_HWE + GWAS_FUNCS + '''
ds_lr = gwas_linear_regression(ds, covariates=[])
'''
UPTO_PCA = UPTO_LR + PCA_CODE
LR_PCA = '''
covs = [ds.isFemale.values] + [ds["sample_pca_projection_%d" % k].values for k in range(4)]
ds_lr2 = gwas_linear_regression(ds, covariates=covs)
'''

# ---------------------------------------------------------------------------

MODULE = {
    "id": "m10",
    "title": "Module 10: GWAS on Lactose Intolerance",
    "icon": "🥛",
    "summary": "Run a genome-wide association study (GWAS) on lactose intolerance: explore the phenotype, "
               "quality-control samples, variants and genotypes, correct for ancestry with PCA, and read a Manhattan plot.",
    "exercises": [
        {
            "id": "m10_e1",
            "title": "Histogram of hydrogen levels",
            "question": "Load the phenotype table `m10_phenotype.csv` (it is already read into `df`). "
                        "Create a histogram of the hydrogen levels (ppm) using seaborn (`sns.histplot`). "
                        "Is the trait normally distributed, or do you see more than one peak?",
            "starter_code": LOAD_PHENO + "\n# Your code here: histogram of the HydrogenTest column\n",
            "check_type": "runs",
            "expected_output": "",
            "expected_description": "A histogram is drawn without errors.",
            "hints": ["`sns.histplot(data=df, x=\"HydrogenTest\")` draws a histogram of one column.",
                      "Finish with `plt.show()`. Two peaks suggest a mixture of tolerant and intolerant people."],
            "solution": LOAD_PHENO + "\nsns.histplot(data=df, x=\"HydrogenTest\")\nplt.show()\n",
            "topic": "seaborn histogram, exploratory analysis",
        },
        {
            "id": "m10_e2",
            "title": "Proportion of lactose-intolerant individuals",
            "question": "From the dataframe, print the proportion of individuals that are lactose intolerant "
                        "based on their hydrogen levels. If the hydrogen level is **> 20 ppm** the person is lactose "
                        "intolerant. Print the proportion as a number (e.g. `0.25`).",
            "starter_code": LOAD_PHENO + "\n# Your code here\n",
            "check_type": "number",
            "expected_output": "0.405",
            "expected_description": "The proportion 0.405.",
            "hints": ["`df[\"HydrogenTest\"] > 20` gives True/False for every person.",
                      "The mean of a True/False column is the proportion of True values - or use `len()` of the filtered table divided by `len(df)`."],
            "solution": LOAD_PHENO + "\nintolerant_count = len(df.loc[df[\"HydrogenTest\"] > 20])\ntotal_count = len(df)\nprint(intolerant_count / total_count)\n",
            "topic": "pandas filtering, proportions",
        },
        {
            "id": "m10_e3",
            "title": "Intolerance by continent",
            "question": "Print the proportion of lactose-intolerant individuals (> 20 ppm) in **each continent**, "
                        "one line per continent in alphabetical order, in the form `AFR 0.625` "
                        "(continent, then the proportion rounded to 3 decimals). Does your observation fit the literature?",
            "starter_code": LOAD_PHENO + "\n# Your code here\n",
            "check_type": "contains",
            "expected_output": "AFR 0.625\nAMR 0.2\nEAS 0.875\nEUR 0.02\nSAS 0.371",
            "expected_description": "One line per continent, e.g. `AFR 0.625`, `AMR 0.2`, `EAS 0.875`, `EUR 0.02`, `SAS 0.371`.",
            "hints": ["Loop over `sorted(set(df[\"Continent\"]))`.",
                      "For each continent: `sub = df[df[\"Continent\"] == cont]` and then the proportion of `sub[\"HydrogenTest\"] > 20`.",
                      "`print(cont, round(prop, 3))`"],
            "solution": LOAD_PHENO + "\nfor cont in sorted(set(df[\"Continent\"])):\n    sub = df.loc[df[\"Continent\"] == cont]\n    intolerant_count = len(sub.loc[sub[\"HydrogenTest\"] > 20])\n    print(cont, round(intolerant_count / len(sub), 3))\n",
            "topic": "pandas groupby, loops",
        },
        {
            "id": "m10_e4",
            "title": "Variant quality control",
            "question": "Repeat the quality-control procedure done on the sample dimension, now on the **variant** dimension. "
                        "Compute `variant_call_rate` and `variant_dp_mean`, then filter out variants that have "
                        "**dp_mean < 3 or call_rate < 0.90** (keep the rest). "
                        "Print `After filter, X/Y variants remain.`",
            "starter_code": LOAD_DS + SAMPLE_QC + "\n# Your code here: variant QC\n",
            "check_type": "contains",
            "expected_output": "288/300 variants remain",
            "expected_description": "`After filter, 288/300 variants remain.`",
            "hints": ["A call is missing when `ds.call_genotype < 0`. The call rate per variant is the fraction of non-missing calls over the `samples` dimension.",
                      "`ds[\"variant_dp_mean\"] = ds.call_DP.where(ds.call_DP >= 0).mean(dim=\"samples\")`",
                      "Filter with `ds.sel(variants=((ds.variant_dp_mean >= 3) & (ds.variant_call_rate >= 0.90)))`."],
            "solution": LOAD_DS + SAMPLE_QC + VARIANT_QC,
            "topic": "xarray, quality control",
        },
        {
            "id": "m10_e5",
            "title": "Correct the genotype calls",
            "question": "Make sure every genotype call matches its alternate-allele read fraction `ab` "
                        "(hom-ref: ab <= 0.1, het: 0.25 < ab < 0.75, hom-alt: ab >= 0.9). "
                        "Create `new_gen` with `xr.where()`: calls that fit none of the rules become missing (-1, -1). "
                        "Then print how many genotype calls are missing (-1) in `new_gen`.",
            "starter_code": LOAD_DS + SAMPLE_QC + VARIANT_QC + GENO_AB + "\n# Your code here: build new_gen, then print the number of missing calls\n",
            "check_type": "number",
            "expected_output": "1625",
            "expected_description": "The number of missing genotype calls after correction (1625).",
            "hints": ["Start with `new_gen = xr.where(ab <= 0.1, xr.DataArray([0, 0]), -1)`.",
                      "Add the het rule (`[0, 1]`) and the hom-alt rule (`[1, 1]`) with two more `xr.where` calls, passing the previous `new_gen` as the 'else' value; rename `dim_0` to `ploidy`.",
                      "A call is missing when its first allele is -1: `print(int((new_gen.values[:, :, 0] == -1).sum()))`."],
            "solution": LOAD_DS + SAMPLE_QC + VARIANT_QC + GENO_AB + GENO_NEW + "\nprint(int((new_gen.values[:, :, 0] == -1).sum()))\n",
            "topic": "xarray where, genotype QC",
        },
        {
            "id": "m10_e6",
            "title": "Fraction of corrected genotypes",
            "question": "Print the percentage of genotype entries we have corrected (or that were originally missing). "
                        "Hint: use the `filter_condition_ab` variable - entries where it is False fail the read-fraction rules. "
                        "Print `Corrected/originally missing X% genotype entries.` with the percentage rounded to 2 decimals.",
            "starter_code": LOAD_DS + SAMPLE_QC + VARIANT_QC + GENO_AB + "\n# Your code here\n",
            "check_type": "contains",
            "expected_output": "5.05%",
            "expected_description": "About 5.05 percent.",
            "hints": ["`~filter_condition_ab` is True where the genotype fails the rules.",
                      "The mean of a True/False array is the fraction of True values; multiply by 100.",
                      "`print(f\"Corrected/originally missing {fraction_corrected * 100:.2f}% genotype entries.\")`"],
            "solution": LOAD_DS + SAMPLE_QC + VARIANT_QC + GENO_AB + "\nfraction_corrected = float((~filter_condition_ab).mean())\nprint(f\"Corrected/originally missing {fraction_corrected * 100:.2f}% genotype entries.\")\n",
            "topic": "xarray boolean masks",
        },
        {
            "id": "m10_e7",
            "title": "Common variants in Hardy-Weinberg equilibrium",
            "question": "Run `hardy_weinberg_test(ds)` (already defined for you) and subset `ds` to the variants with "
                        "**allele frequency > 0.01** and **hwe p-value > 1e-6** (variables `variant_allele_frequency` and "
                        "`variant_hwe_p_value`). Print `Samples: S  Variants: V`.",
            "starter_code": UPTO_QC + HWE_FUNC + "\n# Your code here\n",
            "check_type": "contains",
            "expected_output": "Variants: 276",
            "expected_description": "`Samples: 192  Variants: 276`",
            "hints": ["`ds = hardy_weinberg_test(ds)` adds the two new variables to `ds`.",
                      "Combine the two conditions with `&` inside `ds.sel(variants=...)`.",
                      "`print(f\"Samples: {len(ds.samples)}  Variants: {len(ds.variants)}\")`"],
            "solution": UPTO_QC + HWE_FUNC + HWE_FILTER,
            "topic": "Hardy-Weinberg, allele frequency filtering",
        },
        {
            "id": "m10_e8",
            "title": "Variants usable for PCA",
            "question": "PCA cannot handle missing values or constant variants. From `ds.call_dosage`, keep only variants that have "
                        "**at most 5% missing dosages** and whose dosage **standard deviation is not 0** (use `np.isnan(...).mean(axis=1)` and `np.nanstd`). "
                        "Print the number of variants kept.",
            "starter_code": UPTO_LR + "\ndos = ds.call_dosage.values.astype(float)   # shape (variants, samples)\n# Your code here\n",
            "check_type": "number",
            "expected_output": "249",
            "expected_description": "The number of variants kept (249).",
            "hints": ["The fraction of missing values per variant: `np.isnan(dos).mean(axis=1)`.",
                      "Build a boolean mask: `keep = (missing <= 0.05) & (np.nanstd(dos, axis=1) > 0)`.",
                      "`print(int(keep.sum()))`"],
            "solution": UPTO_LR + "\ndos = ds.call_dosage.values.astype(float)\nkeep = (np.isnan(dos).mean(axis=1) <= 0.05) & (np.nanstd(dos, axis=1) > 0)\nprint(int(keep.sum()))\n",
            "topic": "numpy masks, PCA preparation",
        },
        {
            "id": "m10_e9",
            "title": "Top two SNPs",
            "question": "Using the ancestry-corrected regression `ds_lr2` (covariates: sex and the first four PCs), identify the two SNPs with the "
                        "smallest p-value (`variant_linreg_p_value`). Print their `variant_id`s on one line, separated by a space, best SNP first.",
            "starter_code": UPTO_PCA + LR_PCA + "\n# Your code here\n",
            "check_type": "contains",
            "expected_output": "rs4988235 rs182549",
            "expected_description": "`rs4988235 rs182549`",
            "hints": ["`np.argsort(ds_lr2.variant_linreg_p_value.values)` orders the variants from smallest to largest p-value.",
                      "Take the first two indices and look up `ds_lr2.variant_id.values[idx]`.",
                      "`print(*ids)` prints the elements separated by a space."],
            "solution": UPTO_PCA + LR_PCA + "\norder = np.argsort(ds_lr2.variant_linreg_p_value.values)[:2]\nprint(*ds_lr2.variant_id.values[order])\n",
            "topic": "numpy argsort, GWAS hits",
        },
        {
            "id": "m10_e10",
            "title": "Allele frequency of the top SNP per continent",
            "question": "For the top SNP (`rs4988235`) print the alternate allele frequency in each continent "
                        "(alt alleles divided by 2 x the number of called samples), one line per continent in alphabetical order, "
                        "in the form `EUR 0.66` (rounded to 2 decimals). Use `ds.call_dosage`.",
            "starter_code": UPTO_LR + "\n# Your code here\n",
            "check_type": "contains",
            "expected_output": "AFR 0.27\nAMR 0.4\nEAS 0.27\nEUR 0.66\nSAS 0.45",
            "expected_description": "Five lines: `AFR 0.27`, `AMR 0.4`, `EAS 0.27`, `EUR 0.66`, `SAS 0.45`.",
            "hints": ["Select the SNP: `snp = ds.sel(variants=(ds.variant_id == \"rs4988235\")).squeeze()` or find its index with `list(ds.variant_id.values).index(...)`.",
                      "For each continent keep the samples with that `Continent`, then take the mean of the dosage (ignoring NaN) divided by 2.",
                      "`print(cont, round(freq, 2))`"],
            "solution": UPTO_LR + "\ni = list(ds.variant_id.values).index(\"rs4988235\")\ndosage = ds.call_dosage.values[i]\ncont = ds.Continent.values\nfor c in sorted(set(cont)):\n    freq = np.nanmean(dosage[cont == c]) / 2\n    print(c, round(freq, 2))\n",
            "topic": "allele frequency, population structure",
        },
        {
            "id": "m10_e11",
            "title": "Variance explained by the top SNP",
            "question": "For the top SNP `rs4988235`, use `scipy.stats.linregress` to regress `HydrogenTest` on the dosage "
                        "(use only samples with a called genotype) and print the **R squared** value rounded to 3 decimals. "
                        "What proportion of the variance in HydrogenTest does the SNP explain? What other factors might affect lactose intolerance?",
            "starter_code": UPTO_LR + "\n# Your code here\n",
            "check_type": "number",
            "expected_output": "0.470",
            "expected_description": "R squared of about 0.47.",
            "hints": ["Get the dosage row of the SNP and the HydrogenTest values; drop the samples where the dosage is NaN.",
                      "`result = stats.linregress(x, y)` returns `result.rvalue`.",
                      "R squared = `result.rvalue ** 2`."],
            "solution": UPTO_LR + "\ni = list(ds.variant_id.values).index(\"rs4988235\")\nx = ds.call_dosage.values[i]\ny = ds.HydrogenTest.values\nok = ~np.isnan(x)\nresult = stats.linregress(x[ok], y[ok])\nprint(round(result.rvalue ** 2, 3))\n",
            "topic": "scipy linregress, R squared",
        },
    ],
}

# ---------------------------------------------------------------------------

LESSON = {
    "intro": (
        "Lactose intolerance, technically known as **hypolactasia**, is frequent in many populations. "
        "Lactase is the enzyme that digests the lactose in milk, and while there is plenty of it around in mammalian "
        "infants, including most humans, lactase activity generally declines after weaning. In some individuals, though, "
        "lactase activity persists at a high level throughout adult life, enabling them to digest lactose as adults. "
        "This dominantly inherited genetic trait is known as **lactase persistence**; the more evolutionarily \"normal\" "
        "lowered level of lactase can lead to the inability to digest lactose as an adult and thus lactose (and milk) intolerance.\n\n"
        "Lactose intolerance typically increases with age, and a reasonable percentage of individuals with symptoms of "
        "irritable bowel syndrome may actually be lactose intolerant. Note that different populations differ in the SNP "
        "associated with hypolactasia, and not all SNPs associated with lactose intolerance have been discovered (yet).\n\n"
        "In this practical, we look at a 1000 Genomes style Variant Call File which has been modified to simulate a "
        "**Genome Wide Association** of a few SNPs to lactose intolerance.\n\n"
        "> **Note for this app:** the original course notebook uses the library `sgkit` and downloads a 20 MB VCF file. "
        "Neither is available here, so every runnable example uses **numpy, pandas, xarray, scipy and matplotlib** on a small "
        "synthetic dataset (200 samples, 300 variants on 5 chromosomes, 5 continental ancestries) that is generated with a fixed "
        "seed. The workflow, the order of the steps and the biology are exactly the same as in the notebook - and the "
        "`sgkit` code is shown in code blocks so you can recognise it later."
    ),
    "sections": [
        {
            "heading": "Exploratory analysis",
            "content": (
                "Before we dive deep into the 1000 Genomes dataset, let us take a look at the phenotype data collected from the samples.\n\n"
                "In the original notebook this table is downloaded with `wget` (prefixing a line with `!` makes Colab run it as a "
                "Linux command). Here the table is a small file, `m10_phenotype.csv`, that is already in your working folder. "
                "It has one row per sample with its `Continent` (ancestry), `isFemale` and the `HydrogenTest` result.\n\n"
                "Lactose tolerance tests measure the ability of your intestines to break down a type of sugar called lactose. "
                "This sugar is found in milk and other dairy products. If your body cannot break down this sugar, you are said to "
                "have lactose intolerance. This can cause gassiness, abdominal pain, cramps, and diarrhea.\n\n"
                "The **Hydrogen test** is the most common way to detect lactose intolerance. It measures the amount of hydrogen in the "
                "air you breathe out.\n\n"
                "- You will be asked to breathe into a balloon-type container.\n"
                "- You will then drink a flavored liquid containing lactose.\n"
                "- Samples of your breath are taken at set times and the hydrogen level is measured in parts per million (ppm).\n"
                "- Normally, very little hydrogen is in your breath. But if your body has trouble breaking down and absorbing lactose, "
                "breath hydrogen levels increase. This is because lactose intolerance can cause the bacteria in the colon (large "
                "intestine) to produce more hydrogen than normal.\n\n"
                "If your breath contains a large amount of hydrogen (more than 20 ppm above your baseline) after consuming the lactose "
                "solution, it is likely that you are lactose intolerant.\n\n"
                "Before we dive into our GWAS analysis, let's do some exploratory data analysis on the phenotype dataset. "
                "We can look at the distribution of the Hydrogen Test results from the 200 individuals (Exercise 1). "
                "Is it normally distributed? Or do you observe multiple peaks? "
                "Then work out the proportion of lactose-intolerant people overall (Exercise 2) and per continent (Exercise 3). "
                "Does your observation fit with the current literature "
                "([Lancet Gastroenterology & Hepatology, 2017](https://www.thelancet.com/journals/langas/article/PIIS2468-1253(17)30154-1/fulltext))?"
            ),
            "examples": [
                {
                    "title": "Read the phenotype table",
                    "code": LOAD_PHENO + "\nprint(df.head())\nprint(df.shape)\n",
                    "note": "The `Sample` column is used as the index, exactly as in the notebook.",
                },
                {
                    "title": "Histogram of the HydrogenTest (Exercise 1 answer)",
                    "code": LOAD_PHENO + "\nsns.histplot(data=df, x=\"HydrogenTest\")\nplt.show()\n",
                    "note": "Several peaks: the tolerant people cluster at low ppm, the intolerant ones at high ppm.",
                },
                {
                    "title": "Proportion intolerant per continent (Exercise 3 answer)",
                    "code": LOAD_PHENO + "\nfor cont in sorted(set(df[\"Continent\"])):\n    total_count = len(df.loc[df[\"Continent\"] == cont])\n    intolerant_count = len(df.loc[(df[\"Continent\"] == cont) & (df[\"HydrogenTest\"] > 20)])\n    print(\"The proportion of lactose intolerant individuals in\", cont, \"is\", round(intolerant_count / total_count, 3))\n",
                    "note": "Intolerance is strongly structured by ancestry - remember this, it will matter later (confounding).",
                },
            ],
        },
        {
            "heading": "Introduction to the VCF format and the GWAS data",
            "content": (
                "Next, we are going to identify genome-wide SNPs that are associated with the lactose intolerance phenotype. "
                "Each of the individuals listed in the phenotype file was genotyped for millions of SNPs in the 1000 Genomes Project. "
                "The genotypes are stored in a **Variant Call Format (VCF)** file: a text file containing genotype information for each "
                "individual on each SNP. For further details of the format see the "
                "[EBI VCF tutorial](https://www.ebi.ac.uk/training/online/courses/human-genetic-variation-introduction/variant-identification-and-analysis/understanding-vcf-format/). "
                "Do not worry about the nuts and bolts of the file format - it is not necessary to know everything to work through this module.\n\n"
                "The 1000 Genomes VCF used in the notebook is a shortened version of the original: a small portion of the SNPs was "
                "subsetted to run the GWAS quickly (in practice you will probably run this on a High Performance Cluster). "
                "In this app the same information is split in small tables:\n\n"
                "| File | Content |\n"
                "|---|---|\n"
                "| `m10_phenotype.csv` | Sample, Continent, isFemale, HydrogenTest |\n"
                "| `m10_variants.csv` | variant_id, contig (chromosome), position, ref, alt |\n"
                "| `m10_genotypes.csv` | the **GT** field: one genotype string per variant and sample |\n"
                "| `m10_depth.csv` | the **DP** field: read depth |\n"
                "| `m10_alt_reads.csv` | the alternate-allele part of the **AD** field |\n\n"
                "The VCF fields we use:\n\n"
                "- **GT** represents the genotype, encoded as allele values separated by `/` or `|`. If the allele value is 0 it equals the "
                "reference allele (the REF field), if 1 it equals the alternative allele (the first allele in ALT). So `1/1` is homozygous "
                "for the ALT allele, `0/1` is heterozygous and `0/0` is homozygous for the reference. `./.` means the call is missing.\n"
                "- **DP** is the filtered depth at the sample level: the total read depth at the given position.\n"
                "- **GQ** is the conditional genotype quality, encoded as a phred quality -10 log(p). It is how confident the caller is of "
                "the genotype being correct.\n"
                "- **AD** is the unfiltered allele depth, i.e. the number of reads that support each of the reported alleles.\n"
            ),
            "examples": [
                {
                    "title": "Peek at the variant table and the GT strings",
                    "code": "import pandas as pd\n\nvariants = pd.read_csv(\"m10_variants.csv\")\nprint(variants.head())\nprint()\n\ngt = pd.read_csv(\"m10_genotypes.csv\", index_col=\"variant_id\")\nprint(gt.iloc[:5, :6])\nprint()\nprint(gt.stack().value_counts())\n",
                    "note": "Genotype strings: `0/0`, `0/1`, `1/1` and `./.` for missing calls.",
                },
            ],
        },
        {
            "heading": "Introduction to sgkit",
            "content": (
                "**sgkit** is a general purpose toolkit for quantitative and population genetics. The primary goal of sgkit is to take "
                "advantage of powerful tools in the PyData ecosystem to facilitate interactive analysis of large-scale datasets. "
                "The main libraries it builds on are:\n\n"
                "- **Xarray**: N-D labeling for arrays and datasets\n"
                "- **Dask**: parallel computing on chunked arrays\n"
                "- **Zarr**: storage for chunked arrays\n"
                "- **NumPy**: N-D in-memory array manipulation\n"
                "- **Pandas**: tabular data frame manipulation\n"
                "- **CuPy**: NumPy-like array interface for CUDA GPUs\n\n"
                "In the Colab notebook sgkit is installed and imported like this (not runnable here, sgkit is not installed):\n\n"
                "```python\n"
                "!pip install sgkit\n"
                "!pip install sgkit[vcf]\n"
                "import sgkit as sg\n"
                "from sgkit.io.vcf import vcf_to_zarr\n"
                "```\n\n"
                "Then the 1000 Genomes data is downloaded and converted from VCF to **Zarr**, a storage format that is more suitable for "
                "larger datasets. We pass a few arguments so only the first alternate allele is converted (`max_alt_alleles=1`) and the "
                "extra VCF fields we are interested in (GT, DP, GQ, AD) are loaded:\n\n"
                "```python\n"
                "vcf_to_zarr('/content/1kg.vcf.gz', \"1kg_sims.zarr\", max_alt_alleles=1,\n"
                "            fields=[\"FORMAT/GT\", \"FORMAT/DP\", \"FORMAT/GQ\", \"FORMAT/AD\"],\n"
                "            field_defs={\"FORMAT/AD\": {\"Number\": \"R\"}})\n"
                "ds = sg.load_dataset(\"1kg_sims.zarr\")\n"
                "```\n\n"
                "The result, `ds`, is an **xarray Dataset**: a collection of labelled N-dimensional arrays that share named dimensions. "
                "For genotype data the dimensions are:\n\n"
                "| Dimension | Meaning |\n"
                "|---|---|\n"
                "| `variants` | one entry per SNP |\n"
                "| `samples` | one entry per individual |\n"
                "| `ploidy` | the two alleles of a diploid genotype |\n"
                "| `alleles` | reference / alternate (used by AD) |\n\n"
                "and the most important data variables are `call_genotype` (variants, samples, ploidy), `call_DP`, `call_GQ`, `call_AD`, "
                "`variant_contig`, `variant_position`, `variant_id` and `variant_allele`.\n\n"
                "The sgkit functions we use in the notebook, and what we do in this app instead:\n\n"
                "| Step | sgkit | Here (numpy / pandas / xarray / scipy) |\n"
                "|---|---|---|\n"
                "| Sample QC | `sg.sample_stats(ds)` | call rate and mean depth computed with xarray |\n"
                "| Variant QC | `sg.variant_stats(ds)` | call rate and mean depth computed with xarray |\n"
                "| HWE | `sg.hardy_weinberg_test(ds)` | chi-square test with `scipy.stats.chi2` |\n"
                "| PCA | `sg.pca(ds)` | SVD with `numpy.linalg.svd` |\n"
                "| Regression | `sg.gwas_linear_regression(...)` | per-variant OLS with `scipy.stats.t` |\n\n"
                "To use xarray you only need a few ideas: `ds[\"name\"]` gets a variable, `ds.sel(...)` selects (filters) along a dimension "
                "using a boolean mask - just like mask-based indexing in pandas -, `.where(cond)` replaces values by NaN, and "
                "aggregations such as `.mean(dim=\"samples\")` or `.sum(dim=\"ploidy\")` collapse one dimension.\n\n"
                "Before using the tools we also set the xarray display options (purely to keep the printed output tidy):\n\n"
                "```python\n"
                "xr.set_options(display_expand_attrs=False, display_expand_data_vars=True);\n"
                "```\n"
            ),
            "examples": [
                {
                    "title": "A tiny xarray Dataset (the same structure sgkit uses)",
                    "code": (
                        "import numpy as np\nimport xarray as xr\n\n"
                        "# 3 variants x 4 samples x 2 alleles; -1 = missing\n"
                        "genotype = np.array([\n"
                        "    [[0, 0], [0, 1], [1, 1], [-1, -1]],\n"
                        "    [[0, 0], [0, 0], [0, 1], [0, 1]],\n"
                        "    [[1, 1], [1, 1], [0, 1], [0, 0]],\n"
                        "])\n"
                        "toy = xr.Dataset(\n"
                        "    {\"call_genotype\": ((\"variants\", \"samples\", \"ploidy\"), genotype)},\n"
                        "    coords={\"samples\": [\"S1\", \"S2\", \"S3\", \"S4\"]},\n"
                        ")\n"
                        "print(toy)\n\n"
                        "# number of alternate alleles per call (NaN where the call is missing)\n"
                        "dosage = toy.call_genotype.where(toy.call_genotype >= 0).sum(dim=\"ploidy\", skipna=False)\n"
                        "print(dosage.values)\n\n"
                        "# select (filter) samples with a boolean mask\n"
                        "call_rate = (toy.call_genotype >= 0).all(dim=\"ploidy\").mean(dim=\"variants\")\n"
                        "print(call_rate.values)\n"
                        "print(toy.sel(samples=(call_rate == 1.0)).samples.values)\n"
                    ),
                    "note": "`where`, `sum(dim=...)`, `mean(dim=...)` and `sel(...)` are the xarray tools used in the rest of the module.",
                },
            ],
        },
        {
            "heading": "Understanding VCF and importing data from VCF",
            "content": (
                "In the notebook, `vcf_to_zarr` does the work of reading the VCF. Here we read the small tables with pandas and build "
                "the xarray Dataset ourselves, so you can see exactly what is inside `ds`:\n\n"
                "- the **GT** strings are converted to a number of alternate alleles (`0/0` -> 0, `0/1` -> 1, `1/1` -> 2, `./.` -> -1) and "
                "then to two alleles per call, giving `call_genotype` with shape (variants, samples, ploidy);\n"
                "- depth and alternate reads become `call_DP` and `call_AD_alt` (-1 where the call is missing);\n"
                "- chromosome, position, ID, REF and ALT become the `variant_*` variables;\n"
                "- the sample names become the `samples` coordinate.\n\n"
                "The code block below is the **setup code** that every later example starts with. You will see it repeated at the top "
                "of the following examples, because each example runs on its own."
            ),
            "examples": [
                {
                    "title": "Build the xarray Dataset from the tables",
                    "code": LOAD_DS + "\nprint(ds.sizes)\nprint(list(ds.data_vars))\n",
                    "note": "Compare with sgkit: `ds = sg.load_dataset(\"1kg_sims.zarr\")`.",
                },
            ],
        },
        {
            "heading": "Getting to know our data",
            "content": (
                "To start with we look at some summary data from the dataset. The simplest thing is to look at the dimensions and data "
                "variables in the xarray Dataset.\n\n"
                "sgkit does not store the contig names in an easily readable form (it stores an index into `ds.contigs`). In the notebook "
                "a new variable `variant_contig_name` is computed:\n\n"
                "```python\n"
                "ds[\"variant_contig_name\"] = (\"variants\", [ds.contigs[contig] for contig in ds[\"variant_contig\"].values])\n"
                "ds2 = ds.set_index({\"variants\": (\"variant_contig_name\", \"variant_position\", \"variant_id\")})\n"
                "sg.display_genotypes(ds2, max_variants=10, max_samples=5)\n"
                "```\n\n"
                "When you create a new xarray variable in a dataset, the pattern is "
                "`ds[\"name of new variable\"] = (\"name of dimension\", numpy array or Python list)`. "
                "Our `variant_contig_name` already exists, so we can go straight to a display of the first genotypes. "
                "The `variant_*` variables can be turned into a pandas table, and the sample IDs are shown by slicing: "
                "`ds.samples[:5].values`.\n\n"
                "Note that the human reference genome has more contigs than the 23 chromosomes (unplaced and mitochondrial sequences); "
                "variants on those were removed from the notebook VCF. Our synthetic dataset has variants on chromosomes 1-5 only."
            ),
            "examples": [
                {
                    "title": "Dimensions, variables and a genotype display",
                    "code": LOAD_DS + (
                        "\nprint(ds)\n\n"
                        "# first variants and samples as GT strings\n"
                        "display = ds.call_genotype.isel(variants=slice(0, 6), samples=slice(0, 5)).values\n"
                        "labels = {(0, 0): \"0/0\", (0, 1): \"0/1\", (1, 1): \"1/1\", (-1, -1): \"./.\"}\n"
                        "table = pd.DataFrame([[labels[tuple(c)] for c in row] for row in display],\n"
                        "                     index=ds.variant_id.values[:6], columns=ds.samples.values[:5])\n"
                        "print(table)\n"
                    ),
                    "note": "`isel` selects by position, `sel` selects by label or boolean mask.",
                },
                {
                    "title": "Variant table and the first five sample IDs",
                    "code": LOAD_DS + (
                        "\ndf_variant = ds[[v for v in ds.data_vars if v.startswith(\"variant_\")]].to_dataframe()\n"
                        "print(df_variant.head(5))\n\n"
                        "print(ds.samples[:5].values)\n"
                    ),
                    "note": "`to_dataframe()` converts xarray variables that share a dimension into a pandas table.",
                },
            ],
        },
        {
            "heading": "Adding phenotype data",
            "content": (
                "Xarray datasets can have any number of variables added to them, possibly loaded from different sources. "
                "We can merge the dataframe imported from the phenotype file with the `ds` xarray Dataset object.\n\n"
                "The notebook converts the pandas table to xarray, renames the `Sample` index to `samples` (the dimension name used in `ds`), "
                "and merges with `join=\"left\"`:\n\n"
                "```python\n"
                "ds_annotations = pd.DataFrame.to_xarray(df).rename({\"Sample\": \"samples\"})\n"
                "ds = ds.set_index({\"samples\": \"sample_id\"})\n"
                "ds = ds.merge(ds_annotations, join=\"left\")\n"
                "```\n\n"
                "Before we merge, there must be **sample coordinates** (the index, in pandas terminology) listing each sample ID. "
                "This is so that xarray knows to merge on the basis of the sample IDs. "
                "After the merge, `ds` also has the variables `Continent`, `isFemale` and `HydrogenTest`, all along the `samples` dimension. "
                "This is exactly what the setup code in the previous section did in its last two lines."
            ),
            "examples": [
                {
                    "title": "Merge the phenotype table into the Dataset",
                    "code": LOAD_DS + (
                        "\nprint(ds_annotations)\nprint()\n"
                        "print(ds[[\"Continent\", \"isFemale\", \"HydrogenTest\"]])\n"
                    ),
                    "note": "The merge matches rows on the sample ID, not on their position.",
                },
            ],
        },
        {
            "heading": "Query functions",
            "content": (
                "We can look at some statistics of the data by converting the relevant dataset variable to a Pandas series, then using "
                "its built-in summary functions. Annotation data is usually small enough to load into memory, which is why it is fine to "
                "use pandas here.\n\n"
                "Here is the population distribution by continent, the distribution of the `HydrogenTest` variable, and an example of an "
                "ad hoc query that uncovers a biological insight: the number of each of the 12 possible SNP types "
                "(4 choices for the reference base x 3 choices for the alternate base).\n\n"
                "Often we also want to plot the data, to get a feel for how it is distributed. Below we show the distribution of the "
                "read depth (DP) field, filtering out the missing values first."
            ),
            "examples": [
                {
                    "title": "Continents, HydrogenTest and SNP types",
                    "code": LOAD_DS + (
                        "\nprint(ds_annotations.Continent.to_series().value_counts())\nprint()\n"
                        "print(ds_annotations.HydrogenTest.to_series().describe())\nprint()\n"
                        "snp_types = ds.variant_ref.to_series() + \">\" + ds.variant_alt.to_series()\n"
                        "print(snp_types.value_counts())\n"
                    ),
                    "note": "Transitions (A<->G, C<->T) are more common than transversions in real genomes.",
                },
                {
                    "title": "Distribution of the read depth (DP)",
                    "code": LOAD_DS + (
                        "\ndp_valid = ds.call_DP.where(ds.call_DP >= 0)    # filter out missing\n"
                        "plt.hist(dp_valid.values.ravel()[~np.isnan(dp_valid.values.ravel())], range=(0, 40), bins=40, edgecolor=\"black\")\n"
                        "plt.xlabel(\"DP\")\nplt.ylabel(\"count\")\nplt.show()\n"
                    ),
                    "note": "Most calls are supported by 10-25 reads; the low-depth tail is where genotype calls are unreliable.",
                },
            ],
        },
        {
            "heading": "Quality control",
            "content": (
                "QC is the process of filtering out poor quality data before running an analysis. This is usually an iterative process.\n\n"
                "The `sample_stats` function in sgkit computes a collection of useful metrics for each sample and stores them in new "
                "variables (`sample_call_rate`, `sample_n_called`, ...):\n\n"
                "```python\n"
                "ds = sg.sample_stats(ds)\n"
                "```\n\n"
                "We will first do our QC on **samples**. Here we compute the two metrics we need ourselves: the **call rate** (the fraction of "
                "variants with a genotype call that is not missing) and the **mean depth** per sample. Plotting one against the other "
                "shows a few samples with clearly poor data. The notebook then removes the outliers using an arbitrary cutoff - mean depth "
                ">= 4 and call rate >= 0.97:\n\n"
                "```python\n"
                "ds = ds.sel(samples=((ds.sample_dp_mean >= 4) & (ds.sample_call_rate >= 0.97)))\n"
                "print(f\"After filter, {len(ds.samples)}/200 samples remain.\")\n"
                "```"
            ),
            "examples": [
                {
                    "title": "Sample QC: plot and filter outliers",
                    "code": LOAD_DS + (
                        "\ncalled = (ds.call_genotype >= 0).all(dim=\"ploidy\")\n"
                        "ds[\"sample_call_rate\"] = called.mean(dim=\"variants\")\n"
                        "dp_valid = ds.call_DP.where(ds.call_DP >= 0)\n"
                        "ds[\"sample_dp_mean\"] = dp_valid.mean(dim=\"variants\")\n\n"
                        "sns.scatterplot(x=ds[\"sample_dp_mean\"].values, y=ds[\"sample_call_rate\"].values, s=30)\n"
                        "plt.xlabel(\"sample_dp_mean\")\nplt.ylabel(\"sample_call_rate\")\n"
                        "plt.axvline(4, color=\"red\")\nplt.axhline(0.97, color=\"red\")\nplt.show()\n\n"
                        "ds = ds.sel(samples=((ds.sample_dp_mean >= 4) & (ds.sample_call_rate >= 0.97)))\n"
                        "print(f\"After filter, {len(ds.samples)}/200 samples remain.\")\n"
                    ),
                    "note": "The red lines are the cutoffs: samples in the lower-left corner are removed.",
                },
            ],
        },
        {
            "heading": "Variant QC",
            "content": (
                "Variant QC is similar. This time sgkit uses the `variant_stats` function (`ds = sg.variant_stats(ds)`), which adds "
                "`variant_call_rate`, `variant_allele_frequency` and more. We compute call rate and mean depth per **variant** over the "
                "(remaining) samples, look at their histograms, and plot them against each other.\n\n"
                "**Exercise 4** asks you to repeat the same QC procedure on the variant dimension: print the same plots as for samples and "
                "filter out variants that have **dp_mean < 3 or call_rate < 0.90** (variants failing either the depth or the call-rate criterion "
                "are removed). The exercise below checks the number of variants that remain."
            ),
            "examples": [
                {
                    "title": "Variant QC plots and filter (Exercise 4 answer)",
                    "code": LOAD_DS + SAMPLE_QC + (
                        "\nds[\"variant_call_rate\"] = (ds.call_genotype >= 0).all(dim=\"ploidy\").mean(dim=\"samples\")\n"
                        "ds[\"variant_dp_mean\"] = ds.call_DP.where(ds.call_DP >= 0).mean(dim=\"samples\")\n\n"
                        "fig, axes = plt.subplots(1, 3, figsize=(14, 4))\n"
                        "axes[0].hist(ds.variant_call_rate.values, bins=40, edgecolor=\"black\")\n"
                        "axes[0].set_xlabel(\"variant_call_rate\")\n"
                        "axes[1].hist(ds.variant_dp_mean.values, bins=40, edgecolor=\"black\")\n"
                        "axes[1].set_xlabel(\"variant_dp_mean\")\n"
                        "axes[2].scatter(ds.variant_dp_mean.values, ds.variant_call_rate.values, s=15)\n"
                        "axes[2].set_xlabel(\"variant_dp_mean\")\naxes[2].set_ylabel(\"variant_call_rate\")\n"
                        "plt.show()\n\n"
                        "original = len(ds.variants)\n"
                        "ds = ds.sel(variants=((ds.variant_dp_mean >= 3) & (ds.variant_call_rate >= 0.90)))\n"
                        "print(f\"After filter, {len(ds.variants)}/{original} variants remain.\")\n"
                    ),
                    "note": "A small cluster of variants with both low depth and low call rate is removed.",
                },
            ],
        },
        {
            "heading": "Genotype QC",
            "content": (
                "**Correcting genotypes based on more stringent criteria.** Genotype quality is determined by the number and fraction of "
                "reads that are mapped to that SNP. This metric is captured by the **AD** (allele depth) field in the VCF format. "
                "In sgkit `call_AD` has the shape (variants, samples, alleles): the first allele count is the number of reads supporting the "
                "reference allele and the second the number supporting the alternate allele. Here we use `call_AD_alt` (alternate reads) and "
                "`call_DP` (total reads).\n\n"
                "Genotype QC is more complicated. First we calculate a variable `ab`, the fraction of reads that were the alternate allele:\n\n"
                "```python\n"
                "ad1 = ds.call_AD.sel(alleles=1)          # alternate allele column\n"
                "ad1 = ad1.where(ad1 >= 0, np.nan)        # negative allele depth = missing\n"
                "adsum = ds.call_AD.sum(dim=\"alleles\")    # total reads\n"
                "adsum = adsum.where(adsum != 0)          # 0 reads -> NaN\n"
                "ab = ad1 / adsum\n"
                "```\n\n"
                "Genotype calls are usually made on the basis of the number of reads mapped to either the reference or alternate allele. "
                "If the alternate allele has more reads that support it compared to the reference, then the genotype is more likely to be "
                "homozygous alternate, and vice versa. If the number of reads are roughly balanced between the two, we call it heterozygous.\n\n"
                "Say we would like to assign our own criteria for genotype calls:\n\n"
                "- Homozygous reference: <= 10% of reads mapped to the alternate allele\n"
                "- Homozygous alternate: <= 10% of reads mapped to the reference allele (ab >= 0.9)\n"
                "- Heterozygous: 25% < reads mapped to alternate < 75%\n\n"
                "We can assess these rules via the `ab` variable. For each call we find out whether it is hom-ref, het or hom-alt "
                "(`.all(dim=\"ploidy\")` is True when both alleles are 0, or both 1), and whether it **fulfils its own criterion** "
                "(`filter_condition_ab`).\n\n"
                "**Exercise 5**: if the genotype call does not correspond to the alternate-allele fraction, we assign a new genotype call. "
                "If a call fulfils none of the criteria it becomes *missing*, `(-1, -1)`. Create `new_gen` with `xr.where()`.\n\n"
                "**Exercise 6**: print the proportion of genotype entries that we have corrected (or that were originally missing), "
                "using `filter_condition_ab`."
            ),
            "examples": [
                {
                    "title": "Alternate-read fraction and the read-fraction rules",
                    "code": LOAD_DS + SAMPLE_QC + VARIANT_QC + GENO_AB + (
                        "\nprint(ab.shape)\n"
                        "print(\"hom-ref calls   :\", int(hom_ref.sum()))\n"
                        "print(\"het calls       :\", int(het.sum()))\n"
                        "print(\"hom-alt calls   :\", int(hom_alt.sum()))\n"
                        "print(\"calls passing ab rules:\", int(filter_condition_ab.sum()))\n"
                        "plt.hist(ab.values.ravel()[~np.isnan(ab.values.ravel())], bins=50, edgecolor=\"black\")\n"
                        "plt.xlabel(\"alternate read fraction (ab)\")\nplt.show()\n"
                    ),
                    "note": "Three peaks at ab ~ 0, 0.5 and 1 correspond to hom-ref, het and hom-alt calls.",
                },
                {
                    "title": "Reassign genotypes with xr.where (Exercise 5 answer)",
                    "code": LOAD_DS + SAMPLE_QC + VARIANT_QC + GENO_AB + (
                        "\nfilter_hom_ref = (ab <= 0.1)\n"
                        "filter_het = ((ab > 0.25) & (ab < 0.75))\n"
                        "filter_hom_alt = ((ab >= 0.9))\n\n"
                        "# start with -1 (missing); the rest of the array stays missing if no rule applies\n"
                        "new_gen = xr.where(filter_hom_ref, xr.DataArray([0, 0]), -1)\n"
                        "new_gen = xr.where(filter_het, xr.DataArray([0, 1]), new_gen)\n"
                        "new_gen = xr.where(filter_hom_alt, xr.DataArray([1, 1]), new_gen)\n"
                        "# rename the new dimension so that there are no name conflicts when added to the dataset\n"
                        "new_gen = new_gen.rename({\"dim_0\": \"ploidy\"}).transpose(\"variants\", \"samples\", \"ploidy\")\n\n"
                        "print(new_gen.shape)\n"
                        "print(np.unique(new_gen.values, return_counts=True))\n\n"
                        "fraction_corrected = float((~filter_condition_ab).mean())\n"
                        "print(f\"Corrected/originally missing {fraction_corrected * 100:.2f}% genotype entries.\")\n\n"
                        "ds[\"call_genotype\"] = new_gen    # replace the old genotype calls with the corrected ones\n"
                    ),
                    "note": "If `new_gen` is wrong, the later steps will throw errors - so check its shape and counts.",
                },
            ],
        },
        {
            "heading": "Let's do a GWAS!",
            "content": (
                "First we need to restrict to **common variants** (1% cutoff), and not far from **Hardy-Weinberg equilibrium**.\n\n"
                "The Hardy-Weinberg (dis)equilibrium (HWE) law concerns the relation between allele and genotype frequencies. "
                "It assumes an indefinitely large population, with no selection, mutation, or migration. The law states that the genotype "
                "and the allele frequencies are constant over generations. Violation of the HWE law indicates that genotype frequencies are "
                "significantly different from expectations (e.g. if the frequency of allele A = 0.20 and the frequency of allele T = 0.80, "
                "the expected frequency of genotype AT is 2 x 0.2 x 0.8 = 0.32) and the observed frequency should not be significantly "
                "different. In GWAS, it is generally assumed that deviations from HWE are the result of genotyping errors "
                "([Frontiers in Genetics, 2020](https://www.frontiersin.org/articles/10.3389/fgene.2020.00210/full)). "
                "The HWE thresholds in cases are often less stringent than those in controls, as the violation of the HWE law in cases can be "
                "indicative of true genetic association with disease risk.\n\n"
                "In sgkit: `ds = sg.hardy_weinberg_test(ds)`, which adds `variant_hwe_p_value` (and allele frequency). "
                "Our `hardy_weinberg_test(ds)` function does the same with a chi-square test on the genotype counts (it also adds "
                "`call_dosage`, the number of alternate alleles per call). The same function is defined in the code block of the example.\n\n"
                "**Exercise 7**: subset `ds` to just variants that have frequency > 0.01 and hwe_p_value > 1e-6.\n\n"
                "Next we run a **linear regression** of dosage (the number of alternate alleles, 0/1/2) against the `HydrogenTest` trait, "
                "one regression for every variant. In sgkit:\n\n"
                "```python\n"
                "ds[\"call_dosage\"] = ds.call_genotype.sum(dim=\"ploidy\")\n"
                "ds_lr = sg.gwas_linear_regression(ds, dosage=\"call_dosage\",\n"
                "                                  add_intercept=True, covariates=[], traits=[\"HydrogenTest\"])\n"
                "```\n\n"
                "New variables are added: `variant_linreg_p_value`, `variant_linreg_t_value` and `variant_linreg_beta`. Our "
                "`gwas_linear_regression(ds, covariates=[...])` returns the same three variables.\n\n"
                "Since sgkit does not have any plotting utilities, we implement **Manhattan plots** and **QQ plots** ourselves "
                "(`manhattan_plot(ds)`, `qq_plot(ds)`).\n\n"
                "In the Manhattan plot you can observe a significant peak in Chromosome 2. However, we cannot immediately conclude that the "
                "position is the causal position for lactose intolerance. We have to first check whether there is any **confounding** in the "
                "data by looking at the QQ plot of `variant_linreg_p_value`."
            ),
            "examples": [
                {
                    "title": "Hardy-Weinberg test and common variants (Exercise 7 answer)",
                    "code": UPTO_QC + HWE_FUNC + HWE_FILTER + (
                        "\nprint(ds.variant_allele_frequency.values[:5].round(3))\n"
                        "print(ds.variant_hwe_p_value.values[:5].round(3))\n"
                    ),
                    "note": "Monomorphic and rare variants, and variants far from HWE, are removed.",
                },
                {
                    "title": "Linear regression and Manhattan plot",
                    "code": UPTO_LR + (
                        "\nprint(ds_lr[[\"variant_linreg_beta\", \"variant_linreg_t_value\", \"variant_linreg_p_value\"]])\n\n"
                        "manhattan_plot(ds_lr)\n\n"
                        "order = np.argsort(ds_lr.variant_linreg_p_value.values)[:5]\n"
                        "print(ds_lr.variant_id.values[order])\n"
                        "print(ds_lr.variant_linreg_p_value.values[order])\n"
                    ),
                    "note": "The dashed red line is the genome-wide significance threshold of 5e-8.",
                },
            ],
        },
        {
            "heading": "Confounded!",
            "content": (
                "Look at the QQ plot: most of the observed p-values are lower than the expected p-values. The data contain a **confounder**.\n\n"
                "Since ancestry-relatedness can confound the data, it is necessary to include ancestry as a covariate in the linear "
                "regression. Some allele frequency differences are due to **population structure** (geographical separation) alone, so "
                "spurious associations between SNPs and the phenotype under investigation can arise purely because of geographical separation. "
                "Here intolerance differs strongly between continents, and so do many allele frequencies.\n\n"
                "Instead of using the reported ancestry in the phenotype table, we use the **principal components** from running a PCA on "
                "the genotype data. Before running the PCA we need the number of alternate alleles for each variant in each sample "
                "(sgkit: `sg.stats.pca.count_call_alternate_alleles(ds)` creates `call_alternate_allele_count`, with shape "
                "(variants, samples); a count < 0 signifies a missing call). To run PCA we need to filter out variants with missing alternate "
                "allele counts or where the counts are the same for all samples.\n\n"
                "**Exercise 8**: filter out these variants. (sgkit hint: `Dataset.sel`, mask-based indexing and aggregating functions "
                "such as `DataArray.std()`. Here: boolean masks on the dosage array; we tolerate up to 5% missing values and fill them with "
                "the variant mean.)\n\n"
                "```python\n"
                "variant_mask = ((ds_pca.call_alternate_allele_count < 0).any(dim=\"samples\")) | (ds_pca.call_alternate_allele_count.std(dim=\"samples\") == 0.0)\n"
                "ds_pca = ds_pca.sel(variants=~variant_mask)\n"
                "ds_pca = sg.pca(ds_pca)\n"
                "ds_pca.sample_pca_projection.values\n"
                "```\n\n"
                "Let's plot the first two components. Notice how they **cluster by ancestry**.\n\n"
                "Now we can rerun our linear regression, controlling for sample sex and the first principal components (the notebook "
                "passes `covariates=[\"isFemale\", \"sample_pca_projection_0\", \"sample_pca_projection_1\"]`; with five continents "
                "we use the first four components):\n\n"
                "```python\n"
                "ds_lr = sg.gwas_linear_regression(ds, dosage=\"call_dosage\", add_intercept=True,\n"
                "                                  covariates=[\"isFemale\", \"sample_pca_projection_0\", \"sample_pca_projection_1\"],\n"
                "                                  traits=[\"HydrogenTest\"])\n"
                "```\n\n"
                "Notice how the QQ plot now contains more p-values that follow the expectation compared to before we accounted for "
                "ancestry confounding. The peak at Chromosome 2 is still present: we can conclude that there is a true positive locus "
                "in chromosome 2 implicated with lactose intolerance!\n\n"
                "**Exercise 9**: identify the top two SNPs with the smallest p-values from the Manhattan plot, using "
                "`variant_linreg_p_value`.\n\n"
                "**Exercise 10**: for the top SNP, print the allele frequency in each continent.\n\n"
                "**Exercise 11**: for the top SNP, use `scipy.stats.linregress` to calculate the R squared value of the regression with "
                "the `HydrogenTest` variable. What proportion of the variance in HydrogenTest is explained by the SNP? What other factors "
                "do you think may affect lactose intolerance?"
            ),
            "examples": [
                {
                    "title": "QQ plot before correction",
                    "code": UPTO_LR + (
                        "\nqq_plot(ds_lr)\n"
                        "chi2_obs = stats.chi2.isf(ds_lr.variant_linreg_p_value.values, 1)\n"
                        "print(\"genomic inflation factor:\", round(float(np.median(chi2_obs) / 0.4549), 2))\n"
                    ),
                    "note": "A factor much larger than 1 and points far above the red line indicate confounding.",
                },
                {
                    "title": "PCA clusters by ancestry",
                    "code": UPTO_PCA + (
                        "\nprint(\"samples x PCs:\", projection.shape, \" variants used:\", int(keep.sum()))\n"
                        "sns.scatterplot(x=ds.sample_pca_projection_0.values, y=ds.sample_pca_projection_1.values,\n"
                        "                hue=ds.Continent.values, s=40)\n"
                        "plt.xlabel(\"PC 0\")\nplt.ylabel(\"PC 1\")\nplt.show()\n"
                        "print(pd.Series(s[:6] ** 2 / (s ** 2).sum()).round(3).to_dict())\n"
                    ),
                    "note": "The samples form clear clusters by continent; the printed values are the variance explained by the first PCs.",
                },
                {
                    "title": "Re-run the GWAS controlling for sex and ancestry",
                    "code": UPTO_PCA + LR_PCA + (
                        "\nqq_plot(ds_lr2)\n"
                        "chi2_obs = stats.chi2.isf(ds_lr2.variant_linreg_p_value.values, 1)\n"
                        "print(\"genomic inflation factor:\", round(float(np.median(chi2_obs) / 0.4549), 2))\n"
                        "manhattan_plot(ds_lr2)\n\n"
                        "order = np.argsort(ds_lr2.variant_linreg_p_value.values)[:5]\n"
                        "print(ds_lr2.variant_id.values[order])\n"
                        "print(ds_lr2.variant_linreg_p_value.values[order])\n"
                    ),
                    "note": "The QQ plot is now much closer to the diagonal and the chromosome 2 peak remains.",
                },
                {
                    "title": "Significant hits and frequencies per continent",
                    "code": UPTO_PCA + LR_PCA + (
                        "\nsig = ds_lr2.where(ds_lr2.variant_linreg_p_value < 5e-8, drop=True)\n"
                        "print(sig.variant_id.values, sig.variant_position.values, sig.variant_contig_name.values)\n\n"
                        "i = list(ds.variant_id.values).index(\"rs4988235\")\n"
                        "dosage = ds.call_dosage.values[i]\n"
                        "cont = ds.Continent.values\n"
                        "for c in sorted(set(cont)):\n"
                        "    sel = cont == c\n"
                        "    print(c, int(sel.sum()), round(float(np.nanmean(dosage[sel]) / 2), 2),\n"
                        "          round(float(ds.HydrogenTest.values[sel].mean()), 1))\n\n"
                        "x, y = dosage, ds.HydrogenTest.values\n"
                        "ok = ~np.isnan(x)\n"
                        "print(\"R squared:\", round(stats.linregress(x[ok], y[ok]).rvalue ** 2, 3))\n"
                    ),
                    "note": "The persistence allele is frequent in Europeans and rare in East Asians - matching the phenotype differences from the start of the module.",
                },
            ],
        },
        {
            "heading": "Further Reading",
            "content": (
                "**GWAS Databases**\n\n"
                "- [GWAS Catalog (EBI)](https://www.ebi.ac.uk/gwas/) - browse all published GWAS associations; search **rs4988235** to see real lactase results\n"
                "- [dbSNP (NCBI)](https://www.ncbi.nlm.nih.gov/snp/) - look up any SNP by rsID; includes allele frequencies and nearby genes\n"
                "- [OpenGWAS / MR-Base](https://gwas.mrcieu.ac.uk) - thousands of GWAS summary statistics\n\n"
                "**Tools**\n\n"
                "- [sgkit documentation](https://pystatgen.github.io/sgkit/latest/) - the toolkit used in the original notebook\n"
                "- [Xarray documentation](https://docs.xarray.dev/)\n"
                "- [LocusZoom](https://locuszoom.org) - regional association plots\n"
                "- [PLINK](https://www.cog-genomics.org/plink/) - the standard GWAS software\n\n"
                "**Key Papers**\n\n"
                "- Wellcome Trust Case Control Consortium (2007) Genome-wide association study of 14,000 cases. *Nature* 447:661-678. "
                "[doi:10.1038/nature05911](https://doi.org/10.1038/nature05911)\n"
                "- Enattah NS *et al.* (2002) Identification of a variant associated with adult-type hypolactasia. *Nat Genet* 30:233-237. "
                "[doi:10.1038/ng826](https://doi.org/10.1038/ng826)\n"
                "- Price AL *et al.* (2006) Principal components analysis corrects for stratification in genome-wide association studies. "
                "*Nat Genet* 38:904-909. [doi:10.1038/ng1847](https://doi.org/10.1038/ng1847)\n"
            ),
            "examples": [],
        },
    ],
}
