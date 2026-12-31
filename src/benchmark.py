import json
import time
import tracemalloc
import pandas as pd
from mlxtend.preprocessing import TransactionEncoder
from mlxtend.frequent_patterns import apriori, fpgrowth, association_rules
from scipy.stats import fisher_exact
from statsmodels.stats.multitest import multipletests


def load_transactions(csv_path: str, invoice_col: str, item_col: str) -> pd.DataFrame:
    """Loads retail CSV data and returns a one-hot encoded transaction matrix."""
    df = pd.read_csv(csv_path, encoding="unicode_escape").dropna(subset=[invoice_col, item_col])
    df[invoice_col] = df[invoice_col].astype(str)
    df[item_col] = df[item_col].astype(str).str.strip()

    # Remove cancelled orders (common in UCI Online Retail)
    df = df[~df[invoice_col].str.startswith("C")]

    transactions = df.groupby(invoice_col)[item_col].apply(list).tolist()
    te = TransactionEncoder()
    te_array = te.fit(transactions).transform(transactions)
    return pd.DataFrame(te_array, columns=te.columns_)


def benchmark_algorithm(algo_func, basket_df: pd.DataFrame, min_support: float, name: str):
    """Measures runtime (seconds) and peak memory (MB) for a mining algorithm."""
    tracemalloc.start()
    t0 = time.perf_counter()
    freq_itemsets = algo_func(basket_df, min_support=min_support, use_colnames=True)
    elapsed = time.perf_counter() - t0
    _, peak_bytes = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    return freq_itemsets, {
        "algorithm": name,
        "min_support": min_support,
        "num_itemsets": len(freq_itemsets),
        "runtime_sec": round(elapsed, 4),
        "peak_memory_mb": round(peak_bytes / (1024 * 1024), 4),
    }


def add_significance_tests(rules: pd.DataFrame, n_transactions: int) -> pd.DataFrame:
    """Adds Fisher's exact test p-values and Benjamini-Hochberg adjusted q-values."""
    if rules.empty:
        return rules

    p_values = []
    for _, row in rules.iterrows():
        n_ab = int(round(row["support"] * n_transactions))
        n_a = int(round(row["antecedent support"] * n_transactions))
        n_b = int(round(row["consequent support"] * n_transactions))

        table = [
            [n_ab, max(n_a - n_ab, 0)],
            [max(n_b - n_ab, 0), max(n_transactions - n_a - n_b + n_ab, 0)],
        ]
        _, p_val = fisher_exact(table, alternative="greater")
        p_values.append(p_val)

    rules = rules.copy()
    rules["p_value"] = p_values
    _, q_values, _, _ = multipletests(p_values, alpha=0.05, method="fdr_bh")
    rules["q_value_bh"] = q_values
    rules["significant_fdr_05"] = q_values < 0.05
    return rules


def export_for_dashboard(rules: pd.DataFrame, out_path: str, top_k: int = 50):
    """Exports top statistically significant rules to JS format for the dashboard."""
    sig_rules = rules[rules["significant_fdr_05"]].sort_values("lift", ascending=False).head(top_k)
    records = []
    for _, r in sig_rules.iterrows():
        records.append({
            "antecedents": sorted(list(r["antecedents"])),
            "consequents": sorted(list(r["consequents"])),
            "support": round(float(r["support"]), 4),
            "confidence": round(float(r["confidence"]), 4),
            "lift": round(float(r["lift"]), 4),
            "q_value": float(f"{r['q_value_bh']:.2e}"),
        })

    with open(out_path, "w", encoding="utf-8") as f:
        f.write(f"const ASSOCIATION_RULES = {json.dumps(records, indent=2)};\n")


if __name__ == "__main__":
    # Example with UCI Online Retail Dataset (rename columns if using Instacart)
    basket = load_transactions("data/online_retail.csv", "InvoiceNo", "Description")
    n_tx = len(basket)
    print(f"Loaded {n_tx} transactions across {basket.shape[1]} unique items.")

    results = []
    last_itemsets = None
    for min_sup in [0.02, 0.015, 0.01]:
        itemsets_ap, metrics_ap = benchmark_algorithm(apriori, basket, min_sup, "Apriori")
        itemsets_fp, metrics_fp = benchmark_algorithm(fpgrowth, basket, min_sup, "FP-Growth")
        results.extend([metrics_ap, metrics_fp])
        last_itemsets = itemsets_fp

    summary_df = pd.DataFrame(results)
    summary_df.to_csv("results/benchmark_summary.csv", index=False)
    print("\nBenchmark Summary:\n", summary_df.to_string(index=False))

    rules = association_rules(last_itemsets, metric="confidence", min_threshold=0.2)
    rules = add_significance_tests(rules, n_tx)
    rules.to_csv("results/significant_rules.csv", index=False)
    export_for_dashboard(rules, "dashboard/js/data.js")
    print(f"\nExported {rules['significant_fdr_05'].sum()} FDR-significant rules.")
