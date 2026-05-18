import re


def parse_bill_text(raw_text):

    lines = raw_text.splitlines()

    items = []
    total = None

    for line in lines:

        line = line.strip()

        if not line:
            continue

        # Match item + price
        match = re.match(r"(.+?)\s+(\d+)$", line)

        if match:

            item_name = match.group(1)
            price = int(match.group(2))

            if "total" in item_name.lower():

                total = price

            else:

                items.append({
                    "name": item_name,
                    "price": price
                })

    return {
        "items": items,
        "total": total
    }
    