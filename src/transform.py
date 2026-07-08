from datetime import datetime, timezone


def transform_products(products):
    transformed = []
    for product in products:
        rating = product.get("rating") or {}
        rating_value = rating.get("rate") if isinstance(rating, dict) else None
        total_reviews = rating.get("count") if isinstance(rating, dict) else 0

        transformed.append(
            {
                "product_id": product.get("id"),
                "product_name": product.get("title"),
                "price": product.get("price"),
                "category": product.get("category"),
                "rating": rating_value,
                "total_reviews": total_reviews,
                "load_date": datetime.now(timezone.utc).isoformat(),
            }
        )
    return transformed
