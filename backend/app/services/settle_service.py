from app.services.balance_service import calculate_group_balances


def minimize_transactions(db, group_id):

    balances = calculate_group_balances(db, group_id)

    creditors = []
    debtors = []

    for user_id, amount in balances.items():

        if amount > 0:
            creditors.append([user_id, amount])

        elif amount < 0:
            debtors.append([user_id, -amount])

    settlements = []

    i = 0
    j = 0

    while i < len(debtors) and j < len(creditors):

        debtor_id, debt_amount = debtors[i]
        creditor_id, credit_amount = creditors[j]

        settled_amount = min(debt_amount, credit_amount)

        settlements.append({
            "from_user": debtor_id,
            "to_user": creditor_id,
            "amount_paise": settled_amount
        })

        debtors[i][1] -= settled_amount
        creditors[j][1] -= settled_amount

        if debtors[i][1] == 0:
            i += 1

        if creditors[j][1] == 0:
            j += 1

    return settlements