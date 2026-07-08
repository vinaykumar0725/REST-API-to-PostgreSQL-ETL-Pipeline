import csv
import os
from config.database import get_connection
from config.settings import DATA_DIR


def save_to_csv(records):
    os.makedirs(DATA_DIR, exist_ok=True)
    output_path = os.path.join(DATA_DIR, "products.csv")
    with open(output_path, "w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=["product_id", "product_name", "price", "category", "rating", "total_reviews", "load_date"])
        writer.writeheader()
        writer.writerows(records)
    return output_path


def load_to_postgres(records):
    try:
        conn = get_connection()
        cur = conn.cursor()
        for record in records:
            cur.execute(
                """
                INSERT INTO products (product_id, product_name, price, category, rating, total_reviews, load_date)
                VALUES (%s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (product_id) DO NOTHING
                """,
                (
                    record["product_id"],
                    record["product_name"],
                    record["price"],
                    record["category"],
                    record["rating"],
                    record["total_reviews"],
                    record["load_date"],
                ),
            )
        conn.commit()
        cur.close()
        conn.close()
        return True
    except Exception:
        return False
