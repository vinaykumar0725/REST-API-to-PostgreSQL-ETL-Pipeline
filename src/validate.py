def validate_products(products):
    valid = []
    seen_ids = set()

    for product in products:
        if not isinstance(product, dict):
            continue

        product_id = product.get("id")
        if product_id is None or product_id in seen_ids:
            continue

        seen_ids.add(product_id)

        title = product.get("title", "")
        price = product.get("price")
        category = product.get("category", "")
        rating = product.get("rating") or {}
        rating_value = rating.get("rate") if isinstance(rating, dict) else None

        if not title:
            continue
        if not isinstance(price, (int, float)) or price <= 0:
            continue
        if not category:
            continue
        if not isinstance(rating_value, (int, float)):
            continue

        valid.append(product)

    return valid
