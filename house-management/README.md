# Casa — House Management

A lightweight, client-side house management web app for roommates/housemates. No backend or build step required — just static HTML/CSS/JS.

## Features

- **Dashboard** — at-a-glance stats: open/overdue chores, monthly spend, shopping items left, upcoming chores, balances, and recent announcements.
- **Chores** — create tasks, assign to a housemate, set a due date and recurrence (one-time, daily, weekly, monthly). Completing a recurring chore automatically schedules the next occurrence. Filter by all / open / done / overdue.
- **Expenses** — log shared expenses, choose who paid and who it's split between. Automatically computes each person's balance and suggests the minimal set of payments to settle up.
- **Shopping list** — add items with quantities, check them off, and clear the cart.
- **Announcements** — a household notice board, with pinning.
- **Household** — manage the list of housemates (name + color), see each person's open chores and balance.

Data is persisted in the browser's `localStorage`, so it's private to whoever opens the page and survives refreshes. Dark mode is supported (auto-detects system preference, toggle in the sidebar).

## Running it

No install needed — just open `index.html` in a browser, or serve the folder:

```bash
cd house-management
python3 -m http.server 8080
# then visit http://localhost:8080
```
