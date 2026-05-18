async function loadGroups() {

    const res = await fetch("http://127.0.0.1:8000/groups")
    const groups = await res.json()

    const container = document.getElementById("groups")

    container.innerHTML = ""

    groups.forEach(group => {

        const div = document.createElement("div")

        div.innerHTML = `
            <h3>${group.name}</h3>
        `

        div.style.padding = "10px"
        div.style.margin = "10px"
        div.style.background = "#f2f2f2"

        container.appendChild(div)
    })
}

loadGroups()


async function loadBalances() {

    const res = await fetch(
        "http://127.0.0.1:8000/balances/1"
    )

    const data = await res.json()

    const container = document.getElementById("groups")

    container.innerHTML = "<h2>Balances</h2>"

    data.forEach(user => {

        const div = document.createElement("div")

        div.innerHTML = `
            <h3>${user.name}</h3>
            <p>
                Balance:
                ₹${user.balance_paise / 100}
            </p>
        `

        div.style.padding = "10px"
        div.style.margin = "10px"
        div.style.background = "#e8f5e9"

        container.appendChild(div)
    })
}

loadBalances()

async function loadSettlements() {

    const res = await fetch(
        "http://127.0.0.1:8000/settle/1"
    )

    const data = await res.json()

    const container = document.getElementById("groups")

    container.innerHTML += "<h2>Settlements</h2>"

    data.transactions.forEach(t => {

        const div = document.createElement("div")

        div.innerHTML = `
            <p>
                User ${t.from}
                pays
                User ${t.to}
                ₹${t.amount_paise / 100}
            </p>
        `

        container.appendChild(div)
    })
}

loadSettlements()

async function loadBalances() {

    try {
        const res = await fetch("http://127.0.0.1:8000/balances/1")

        const data = await res.json()

        const output = document.getElementById("output")

        output.innerHTML = "<h2>Balances</h2>"

        data.forEach(user => {

            const div = document.createElement("div")

            div.innerHTML = `
                <p>
                    ${user.name} :
                    ₹${user.balance_paise / 100}
                </p>
            `

            output.appendChild(div)
        })

    } catch (err) {
        console.log("ERROR:", err)
    }
}

function buildEqualSplit(amount, participants) {

    const share = Math.floor(amount / participants.length)

    let shares = participants.map(p => ({
        name: p,
        share_amount_paise: share
    }))

    return shares
}

async function saveExpense(amount, description, participants) {

    const shares = buildEqualSplit(amount, participants)

    const payload = {
        group_id: 1,
        payer_id: 1,
        amount_paise: amount,
        description: description,
        currency: "INR",
        shares: shares.map(s => ({
            user_id: 1, // TEMP FIX (we will improve later)
            share_amount_paise: s.share_amount_paise
        }))
    }

    const res = await fetch("http://127.0.0.1:8000/expenses", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(payload)
    })

    const data = await res.json()

    alert("Expense saved!")
}

