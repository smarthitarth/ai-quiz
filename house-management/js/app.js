/* ===================== House Management App ===================== */
/* All data is stored in localStorage — no backend required. */

const STORAGE_KEY = "casa.houseManagement.v1";

const MEMBER_COLORS = ["#6a5cff", "#17a673", "#e5484d", "#d68a00", "#0ea5e9", "#d946ef"];

/* ---------- State ---------- */

function loadState() {
  try {
    const raw = localStorage.getItem(STORAGE_KEY);
    if (raw) return JSON.parse(raw);
  } catch (e) {
    console.warn("Failed to load saved data, starting fresh.", e);
  }
  return seedState();
}

function seedState() {
  const alex = uid(), sam = uid(), jo = uid();
  const today = new Date();
  return {
    members: [
      { id: alex, name: "Alex", color: MEMBER_COLORS[0] },
      { id: sam, name: "Sam", color: MEMBER_COLORS[1] },
      { id: jo, name: "Jo", color: MEMBER_COLORS[2] },
    ],
    chores: [
      { id: uid(), title: "Take out the trash", assignee: alex, frequency: "weekly", due: addDays(today, 1), done: false },
      { id: uid(), title: "Vacuum living room", assignee: sam, frequency: "weekly", due: addDays(today, 3), done: false },
      { id: uid(), title: "Clean bathroom", assignee: jo, frequency: "weekly", due: addDays(today, -1), done: false },
    ],
    expenses: [
      { id: uid(), desc: "Groceries", amount: 64.5, payer: alex, split: [alex, sam, jo], date: addDays(today, -2) },
      { id: uid(), desc: "Internet bill", amount: 45, payer: sam, split: [alex, sam, jo], date: addDays(today, -5) },
    ],
    shopping: [
      { id: uid(), name: "Milk", qty: 2, checked: false },
      { id: uid(), name: "Paper towels", qty: 1, checked: true },
    ],
    announcements: [
      { id: uid(), text: "Welcome to Casa! Add your housemates and start splitting chores & bills.", author: alex, date: today.toISOString(), pinned: true },
    ],
  };
}

function saveState() {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(state));
}

function uid() {
  return Math.random().toString(36).slice(2, 10) + Date.now().toString(36).slice(-4);
}

function addDays(date, days) {
  const d = new Date(date);
  d.setDate(d.getDate() + days);
  return d.toISOString().slice(0, 10);
}

function todayStr() {
  return new Date().toISOString().slice(0, 10);
}

function fmtMoney(n) {
  return "$" + n.toFixed(2);
}

function fmtDate(iso) {
  if (!iso) return "";
  const d = new Date(iso);
  return d.toLocaleDateString(undefined, { month: "short", day: "numeric" });
}

let state = loadState();
let choreFilter = "all";

/* ---------- Member helpers ---------- */

function getMember(id) {
  return state.members.find((m) => m.id === id);
}

function memberName(id) {
  const m = getMember(id);
  return m ? m.name : "Unknown";
}

function initials(name) {
  return name
    .split(/\s+/)
    .map((p) => p[0])
    .slice(0, 2)
    .join("")
    .toUpperCase();
}

function avatarHTML(memberId) {
  const m = getMember(memberId);
  if (!m) return "";
  return `<span class="avatar" style="background:${m.color}">${initials(m.name)}</span>`;
}

/* ---------- Toast ---------- */

let toastTimer = null;
function showToast(msg) {
  const el = document.getElementById("toast");
  el.textContent = msg;
  el.hidden = false;
  clearTimeout(toastTimer);
  toastTimer = setTimeout(() => (el.hidden = true), 2200);
}

/* ---------- Navigation ---------- */

const VIEW_TITLES = {
  dashboard: "Dashboard",
  chores: "Chores",
  expenses: "Expenses",
  shopping: "Shopping List",
  announcements: "Announcements",
  members: "Household",
};

function switchView(view) {
  document.querySelectorAll(".nav-item").forEach((btn) => {
    btn.classList.toggle("active", btn.dataset.view === view);
  });
  document.querySelectorAll(".view").forEach((sec) => {
    sec.hidden = sec.id !== `view-${view}`;
  });
  document.getElementById("view-title").textContent = VIEW_TITLES[view];
  renderAll();
}

/* ===================== Rendering ===================== */

function renderAll() {
  populateMemberSelects();
  renderDashboard();
  renderChores();
  renderExpenses();
  renderShopping();
  renderAnnouncements();
  renderMembers();
}

function populateMemberSelects() {
  const selects = [
    document.getElementById("chore-assignee"),
    document.getElementById("expense-payer"),
    document.getElementById("announcement-author"),
  ];
  selects.forEach((sel) => {
    if (!sel) return;
    const prev = sel.value;
    sel.innerHTML = state.members
      .map((m) => `<option value="${m.id}">${escapeHTML(m.name)}</option>`)
      .join("");
    if (state.members.some((m) => m.id === prev)) sel.value = prev;
  });

  const splitBox = document.getElementById("expense-split-checkboxes");
  const checkedIds = new Set(
    Array.from(splitBox.querySelectorAll("input:checked")).map((i) => i.value)
  );
  splitBox.innerHTML = state.members
    .map(
      (m) => `
      <label>
        <input type="checkbox" value="${m.id}" ${checkedIds.size === 0 || checkedIds.has(m.id) ? "checked" : ""}>
        ${escapeHTML(m.name)}
      </label>`
    )
    .join("");
}

function escapeHTML(str) {
  const div = document.createElement("div");
  div.textContent = str;
  return div.innerHTML;
}

/* ---------- Dashboard ---------- */

function renderDashboard() {
  const openChores = state.chores.filter((c) => !c.done);
  const overdue = openChores.filter((c) => c.due < todayStr());

  document.getElementById("stat-open-chores").textContent = openChores.length;
  document.getElementById("stat-overdue-chores").textContent = overdue.length;

  const monthPrefix = todayStr().slice(0, 7);
  const monthlySpend = state.expenses
    .filter((e) => e.date.slice(0, 7) === monthPrefix)
    .reduce((sum, e) => sum + e.amount, 0);
  document.getElementById("stat-monthly-spend").textContent = fmtMoney(monthlySpend);

  document.getElementById("stat-shopping-left").textContent = state.shopping.filter((i) => !i.checked).length;

  const upcomingList = document.getElementById("dash-upcoming-chores");
  const upcoming = [...openChores].sort((a, b) => a.due.localeCompare(b.due)).slice(0, 5);
  upcomingList.innerHTML =
    upcoming
      .map(
        (c) => `
      <li class="list-item">
        <span class="item-main">${avatarHTML(c.assignee)}<span class="txt">${escapeHTML(c.title)}</span></span>
        ${choreDueBadge(c)}
      </li>`
      )
      .join("") || `<li class="empty-hint">No open chores. Nice work! 🎉</li>`;

  const balances = computeBalances();
  const balList = document.getElementById("dash-balances");
  const settlements = simplifyBalances(balances);
  balList.innerHTML =
    settlements
      .slice(0, 5)
      .map(
        (s) => `
      <li class="list-item">
        <span class="item-main">${avatarHTML(s.from)}<span class="txt">${escapeHTML(memberName(s.from))} → ${escapeHTML(memberName(s.to))}</span></span>
        <span class="badge badge-warning">${fmtMoney(s.amount)}</span>
      </li>`
      )
      .join("") || `<li class="empty-hint">Everyone's settled up. ✨</li>`;

  const annList = document.getElementById("dash-announcements");
  const recent = [...state.announcements].sort((a, b) => (b.pinned - a.pinned) || b.date.localeCompare(a.date)).slice(0, 4);
  annList.innerHTML =
    recent
      .map(
        (a) => `
      <li class="list-item">
        <span class="item-main">${avatarHTML(a.author)}<span class="txt">${escapeHTML(a.text)}</span></span>
        ${a.pinned ? '<span class="badge badge-neutral">📌</span>' : ""}
      </li>`
      )
      .join("") || `<li class="empty-hint">No announcements yet.</li>`;
}

function choreDueBadge(c) {
  if (c.due < todayStr()) return `<span class="badge badge-danger">Overdue</span>`;
  if (c.due === todayStr()) return `<span class="badge badge-warning">Today</span>`;
  return `<span class="badge badge-neutral">${fmtDate(c.due)}</span>`;
}

/* ---------- Chores ---------- */

function renderChores() {
  const list = document.getElementById("chores-list");
  let items = [...state.chores];

  if (choreFilter === "open") items = items.filter((c) => !c.done);
  else if (choreFilter === "done") items = items.filter((c) => c.done);
  else if (choreFilter === "overdue") items = items.filter((c) => !c.done && c.due < todayStr());

  items.sort((a, b) => Number(a.done) - Number(b.done) || a.due.localeCompare(b.due));

  list.innerHTML =
    items
      .map((c) => {
        const overdue = !c.done && c.due < todayStr();
        return `
        <div class="card ${c.done ? "done" : ""}" data-id="${c.id}">
          <div class="card-header">
            <span class="card-title ${c.done ? "strike" : ""}">${escapeHTML(c.title)}</span>
            ${c.done ? '<span class="badge badge-success">Done</span>' : overdue ? '<span class="badge badge-danger">Overdue</span>' : '<span class="badge badge-neutral">' + capitalize(c.frequency) + "</span>"}
          </div>
          <div class="card-meta">
            ${avatarHTML(c.assignee)}
            <span>${escapeHTML(memberName(c.assignee))}</span>
            <span>· due ${fmtDate(c.due)}</span>
          </div>
          <div class="card-actions">
            <button class="btn btn-primary btn-sm" data-action="toggle-chore" data-id="${c.id}" style="padding:0.35rem 0.75rem;font-size:0.8rem;">
              ${c.done ? "Mark open" : "Mark done"}
            </button>
            <button class="btn-icon" data-action="delete-chore" data-id="${c.id}" title="Delete">🗑</button>
          </div>
        </div>`;
      })
      .join("") || `<p class="empty-hint">No chores match this filter.</p>`;
}

function capitalize(s) {
  return s.charAt(0).toUpperCase() + s.slice(1);
}

/* ---------- Expenses ---------- */

function computeBalances() {
  const balances = {};
  state.members.forEach((m) => (balances[m.id] = 0));

  state.expenses.forEach((e) => {
    const participants = e.split && e.split.length ? e.split : state.members.map((m) => m.id);
    const share = e.amount / participants.length;
    participants.forEach((pid) => {
      if (balances[pid] === undefined) balances[pid] = 0;
      balances[pid] -= share;
    });
    if (balances[e.payer] === undefined) balances[e.payer] = 0;
    balances[e.payer] += e.amount;
  });

  return balances;
}

// Greedy debt simplification: minimizes number of transactions.
function simplifyBalances(balances) {
  const creditors = [];
  const debtors = [];
  Object.entries(balances).forEach(([id, amt]) => {
    if (amt > 0.005) creditors.push({ id, amt });
    else if (amt < -0.005) debtors.push({ id, amt: -amt });
  });
  creditors.sort((a, b) => b.amt - a.amt);
  debtors.sort((a, b) => b.amt - a.amt);

  const settlements = [];
  let i = 0, j = 0;
  while (i < debtors.length && j < creditors.length) {
    const pay = Math.min(debtors[i].amt, creditors[j].amt);
    settlements.push({ from: debtors[i].id, to: creditors[j].id, amount: pay });
    debtors[i].amt -= pay;
    creditors[j].amt -= pay;
    if (debtors[i].amt < 0.01) i++;
    if (creditors[j].amt < 0.01) j++;
  }
  return settlements;
}

function renderExpenses() {
  const balances = computeBalances();
  const balList = document.getElementById("expense-balances");
  balList.innerHTML =
    state.members
      .map((m) => {
        const amt = balances[m.id] || 0;
        const label = amt > 0.005 ? "is owed" : amt < -0.005 ? "owes" : "is settled up";
        const badgeClass = amt > 0.005 ? "badge-success" : amt < -0.005 ? "badge-danger" : "badge-neutral";
        return `
        <li class="list-item">
          <span class="item-main">${avatarHTML(m.id)}<span class="txt">${escapeHTML(m.name)} ${label}</span></span>
          <span class="badge ${badgeClass}">${fmtMoney(Math.abs(amt))}</span>
        </li>`;
      })
      .join("") || `<li class="empty-hint">Add housemates to track balances.</li>`;

  const settlements = simplifyBalances(balances);
  document.getElementById("expense-settlements").innerHTML =
    settlements
      .map(
        (s) => `
      <li class="list-item">
        <span class="item-main">${avatarHTML(s.from)}<span class="txt">${escapeHTML(memberName(s.from))} pays ${escapeHTML(memberName(s.to))}</span></span>
        <span class="badge badge-warning">${fmtMoney(s.amount)}</span>
      </li>`
      )
      .join("") || `<li class="empty-hint">No payments needed — all settled! ✨</li>`;

  const expList = document.getElementById("expenses-list");
  const sorted = [...state.expenses].sort((a, b) => b.date.localeCompare(a.date));
  expList.innerHTML =
    sorted
      .map(
        (e) => `
      <li class="list-item">
        <span class="item-main">${avatarHTML(e.payer)}<span class="txt">${escapeHTML(e.desc)} — paid by ${escapeHTML(memberName(e.payer))} · split ${e.split.length} way${e.split.length === 1 ? "" : "s"} · ${fmtDate(e.date)}</span></span>
        <span style="display:flex;align-items:center;gap:0.5rem;">
          <span class="badge badge-neutral">${fmtMoney(e.amount)}</span>
          <button class="btn-icon" data-action="delete-expense" data-id="${e.id}" title="Delete">🗑</button>
        </span>
      </li>`
      )
      .join("") || `<li class="empty-hint">No expenses logged yet.</li>`;
}

/* ---------- Shopping ---------- */

function renderShopping() {
  const openList = document.getElementById("shopping-open");
  const doneList = document.getElementById("shopping-done");

  const open = state.shopping.filter((i) => !i.checked);
  const done = state.shopping.filter((i) => i.checked);

  openList.innerHTML =
    open
      .map(
        (i) => `
      <li class="list-item">
        <label class="item-main" style="cursor:pointer;">
          <input type="checkbox" data-action="toggle-shopping" data-id="${i.id}">
          <span class="txt">${escapeHTML(i.name)}${i.qty > 1 ? ` ×${i.qty}` : ""}</span>
        </label>
        <button class="btn-icon" data-action="delete-shopping" data-id="${i.id}" title="Remove">🗑</button>
      </li>`
      )
      .join("") || `<li class="empty-hint">Nothing to buy — you're all stocked up.</li>`;

  doneList.innerHTML =
    done
      .map(
        (i) => `
      <li class="list-item">
        <label class="item-main" style="cursor:pointer;">
          <input type="checkbox" data-action="toggle-shopping" data-id="${i.id}" checked>
          <span class="txt" style="text-decoration:line-through;color:var(--text-muted);">${escapeHTML(i.name)}${i.qty > 1 ? ` ×${i.qty}` : ""}</span>
        </label>
        <button class="btn-icon" data-action="delete-shopping" data-id="${i.id}" title="Remove">🗑</button>
      </li>`
      )
      .join("") || `<li class="empty-hint">Nothing checked off yet.</li>`;
}

/* ---------- Announcements ---------- */

function renderAnnouncements() {
  const list = document.getElementById("announcements-list");
  const sorted = [...state.announcements].sort((a, b) => (b.pinned - a.pinned) || b.date.localeCompare(a.date));
  list.innerHTML =
    sorted
      .map(
        (a) => `
      <div class="card">
        <div class="card-header">
          <span class="card-meta">${avatarHTML(a.author)} <strong>${escapeHTML(memberName(a.author))}</strong></span>
          ${a.pinned ? '<span class="badge badge-neutral">📌 Pinned</span>' : ""}
        </div>
        <p style="margin:0;font-size:0.92rem;">${escapeHTML(a.text)}</p>
        <div class="card-meta">${fmtDate(a.date)}</div>
        <div class="card-actions">
          <button class="btn-icon" data-action="delete-announcement" data-id="${a.id}" title="Delete">🗑</button>
        </div>
      </div>`
      )
      .join("") || `<p class="empty-hint">No announcements yet. Post the first one!</p>`;
}

/* ---------- Members ---------- */

function renderMembers() {
  const list = document.getElementById("members-list");
  list.innerHTML =
    state.members
      .map((m) => {
        const openChores = state.chores.filter((c) => c.assignee === m.id && !c.done).length;
        const balance = computeBalances()[m.id] || 0;
        return `
        <div class="card">
          <div class="card-header">
            <span class="card-meta">${avatarHTML(m.id)} <strong>${escapeHTML(m.name)}</strong></span>
            <button class="btn-icon" data-action="delete-member" data-id="${m.id}" title="Remove">🗑</button>
          </div>
          <div class="card-meta">${openChores} open chore${openChores === 1 ? "" : "s"}</div>
          <div class="card-meta">${balance > 0.005 ? `owed ${fmtMoney(balance)}` : balance < -0.005 ? `owes ${fmtMoney(-balance)}` : "settled up"}</div>
        </div>`;
      })
      .join("") || `<p class="empty-hint">Add your first housemate above.</p>`;
}

/* ===================== Event wiring ===================== */

document.querySelectorAll(".nav-item").forEach((btn) => {
  btn.addEventListener("click", () => switchView(btn.dataset.view));
});

// Chore form
document.getElementById("form-chore").addEventListener("submit", (e) => {
  e.preventDefault();
  const title = document.getElementById("chore-title").value.trim();
  const assignee = document.getElementById("chore-assignee").value;
  const frequency = document.getElementById("chore-frequency").value;
  const due = document.getElementById("chore-due").value;
  if (!title || !assignee || !due) return;
  state.chores.push({ id: uid(), title, assignee, frequency, due, done: false });
  saveState();
  e.target.reset();
  document.getElementById("chore-due").value = "";
  renderAll();
  showToast("Chore added");
});

document.getElementById("chores-list").addEventListener("click", (e) => {
  const btn = e.target.closest("button[data-action]");
  if (!btn) return;
  const id = btn.dataset.id;
  if (btn.dataset.action === "toggle-chore") {
    const chore = state.chores.find((c) => c.id === id);
    if (!chore) return;
    chore.done = !chore.done;
    if (chore.done && chore.frequency !== "once") {
      const days = chore.frequency === "daily" ? 1 : chore.frequency === "weekly" ? 7 : 30;
      state.chores.push({ id: uid(), title: chore.title, assignee: chore.assignee, frequency: chore.frequency, due: addDays(todayStr(), days), done: false });
    }
    saveState();
    renderAll();
  } else if (btn.dataset.action === "delete-chore") {
    state.chores = state.chores.filter((c) => c.id !== id);
    saveState();
    renderAll();
  }
});

document.querySelectorAll(".filter-row .chip").forEach((chip) => {
  chip.addEventListener("click", () => {
    choreFilter = chip.dataset.filter;
    document.querySelectorAll(".filter-row .chip").forEach((c) => c.classList.toggle("active", c === chip));
    renderChores();
  });
});

// Expense form
document.getElementById("form-expense").addEventListener("submit", (e) => {
  e.preventDefault();
  const desc = document.getElementById("expense-desc").value.trim();
  const amount = parseFloat(document.getElementById("expense-amount").value);
  const payer = document.getElementById("expense-payer").value;
  const date = document.getElementById("expense-date").value || todayStr();
  const split = Array.from(document.querySelectorAll("#expense-split-checkboxes input:checked")).map((i) => i.value);
  if (!desc || !amount || !payer || split.length === 0) {
    showToast("Pick at least one person to split with");
    return;
  }
  state.expenses.push({ id: uid(), desc, amount, payer, split, date });
  saveState();
  e.target.reset();
  renderAll();
  showToast("Expense added");
});

document.getElementById("expenses-list").addEventListener("click", (e) => {
  const btn = e.target.closest("button[data-action='delete-expense']");
  if (!btn) return;
  state.expenses = state.expenses.filter((x) => x.id !== btn.dataset.id);
  saveState();
  renderAll();
});

// Shopping form
document.getElementById("form-shopping").addEventListener("submit", (e) => {
  e.preventDefault();
  const name = document.getElementById("shopping-item").value.trim();
  const qty = parseInt(document.getElementById("shopping-qty").value, 10) || 1;
  if (!name) return;
  state.shopping.push({ id: uid(), name, qty, checked: false });
  saveState();
  e.target.reset();
  document.getElementById("shopping-qty").value = 1;
  renderAll();
  showToast("Item added");
});

function shoppingClickHandler(e) {
  const toggle = e.target.closest("input[data-action='toggle-shopping']");
  const del = e.target.closest("button[data-action='delete-shopping']");
  if (toggle) {
    const item = state.shopping.find((i) => i.id === toggle.dataset.id);
    if (item) {
      item.checked = !item.checked;
      saveState();
      renderAll();
    }
  } else if (del) {
    state.shopping = state.shopping.filter((i) => i.id !== del.dataset.id);
    saveState();
    renderAll();
  }
}
document.getElementById("shopping-open").addEventListener("click", shoppingClickHandler);
document.getElementById("shopping-done").addEventListener("click", shoppingClickHandler);

document.getElementById("btn-clear-checked").addEventListener("click", () => {
  state.shopping = state.shopping.filter((i) => !i.checked);
  saveState();
  renderAll();
  showToast("Cleared checked items");
});

// Announcement form
document.getElementById("form-announcement").addEventListener("submit", (e) => {
  e.preventDefault();
  const author = document.getElementById("announcement-author").value;
  const text = document.getElementById("announcement-text").value.trim();
  const pinned = document.getElementById("announcement-pin").checked;
  if (!author || !text) return;
  state.announcements.push({ id: uid(), author, text, pinned, date: new Date().toISOString() });
  saveState();
  e.target.reset();
  renderAll();
  showToast("Posted");
});

document.getElementById("announcements-list").addEventListener("click", (e) => {
  const btn = e.target.closest("button[data-action='delete-announcement']");
  if (!btn) return;
  state.announcements = state.announcements.filter((a) => a.id !== btn.dataset.id);
  saveState();
  renderAll();
});

// Member form
document.getElementById("form-member").addEventListener("submit", (e) => {
  e.preventDefault();
  const name = document.getElementById("member-name").value.trim();
  const color = document.getElementById("member-color").value;
  if (!name) return;
  state.members.push({ id: uid(), name, color });
  saveState();
  e.target.reset();
  document.getElementById("member-color").value = MEMBER_COLORS[state.members.length % MEMBER_COLORS.length];
  renderAll();
  showToast("Housemate added");
});

document.getElementById("members-list").addEventListener("click", (e) => {
  const btn = e.target.closest("button[data-action='delete-member']");
  if (!btn) return;
  const id = btn.dataset.id;
  if (state.chores.some((c) => c.assignee === id) || state.expenses.some((ex) => ex.payer === id || ex.split.includes(id))) {
    if (!confirm("This person has chores or expenses linked to them. Remove them anyway?")) return;
  }
  state.members = state.members.filter((m) => m.id !== id);
  saveState();
  renderAll();
});

// Theme toggle
function applyTheme(theme) {
  document.documentElement.setAttribute("data-theme", theme);
  document.getElementById("theme-toggle").textContent = theme === "dark" ? "☀️ Light mode" : "🌙 Dark mode";
  localStorage.setItem("casa.theme", theme);
}

document.getElementById("theme-toggle").addEventListener("click", () => {
  const current = document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
  applyTheme(current === "dark" ? "light" : "dark");
});

/* ===================== Init ===================== */

(function init() {
  const savedTheme = localStorage.getItem("casa.theme") || (window.matchMedia("(prefers-color-scheme: dark)").matches ? "dark" : "light");
  applyTheme(savedTheme);

  document.getElementById("chore-due").value = todayStr();
  document.getElementById("expense-date").value = todayStr();
  document.getElementById("member-color").value = MEMBER_COLORS[state.members.length % MEMBER_COLORS.length];

  renderAll();
})();
