"""Draw the closing price with support and resistance lines."""

import matplotlib

matplotlib.use("Agg")  # save to file, no window needed
import matplotlib.pyplot as plt


def save_chart(df, supports, resistances, symbol: str, path: str):
    fig, ax = plt.subplots(figsize=(11, 5.5))
    ax.plot(df.index, df["Close"], color="#1f2937", linewidth=1.4, label="Close")

    for lv in supports:
        ax.axhline(lv.price, color="#16a34a", linestyle="--", linewidth=1)
        ax.text(df.index[0], lv.price, f" S {lv.price} ({lv.touches}x)", color="#16a34a", va="bottom", fontsize=9)
    for lv in resistances:
        ax.axhline(lv.price, color="#dc2626", linestyle="--", linewidth=1)
        ax.text(df.index[0], lv.price, f" R {lv.price} ({lv.touches}x)", color="#dc2626", va="bottom", fontsize=9)

    ax.set_title(f"{symbol} - Support (green) & Resistance (red)")
    ax.set_ylabel("Price")
    ax.grid(alpha=0.25)
    fig.tight_layout()
    fig.savefig(path, dpi=120)
    plt.close(fig)
    return path
