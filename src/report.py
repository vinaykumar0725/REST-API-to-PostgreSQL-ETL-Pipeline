from pathlib import Path
from config.settings import REPORT_PATH


def generate_report(records):
    Path(REPORT_PATH).parent.mkdir(parents=True, exist_ok=True)
    if not records:
        summary = "Products Loaded : 0\nCategories : 0\nAverage Price : 0\nHighest Price : 0\nLowest Price : 0\nPipeline Status : SUCCESS\n"
    else:
        prices = [float(r["price"]) for r in records]
        categories = {r["category"] for r in records}
        summary = (
            f"Products Loaded : {len(records)}\n"
            f"Categories : {len(categories)}\n"
            f"Average Price : {sum(prices) / len(prices):.2f}\n"
            f"Highest Price : {max(prices):.2f}\n"
            f"Lowest Price : {min(prices):.2f}\n"
            f"Pipeline Status : SUCCESS\n"
        )

    with open(REPORT_PATH, "w", encoding="utf-8") as file:
        file.write(summary)

    return summary
