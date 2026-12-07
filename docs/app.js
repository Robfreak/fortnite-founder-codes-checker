const CLIENT_ID = "ec684b8c687f479eadea3cb2ad83f5c6";
const CLIENT_SECRET = "e1f31c211f28413186262d37a13fc84d";
const AUTH_URL = `https://www.epicgames.com/id/api/redirect?clientId=${CLIENT_ID}&responseType=code`;
const TOKEN_URL = "https://account-public-service-prod.ol.epicgames.com/account/api/oauth/token";
const CODES_BASE = "https://fngw-mcp-gc-livefn.ol.epicgames.com/fortnite/api/game/v2/friendcodes";

const openAuthBtn = document.getElementById("openAuth");
const authCodeInput = document.getElementById("authCode");
const checkBtn = document.getElementById("checkBtn");
const resultSection = document.getElementById("result");
const statusEl = document.getElementById("status");
const codesEl = document.getElementById("codes");
const fallbackEl = document.getElementById("fallback");

openAuthBtn.addEventListener("click", () => {
  window.open(AUTH_URL, "_blank", "noopener,noreferrer");
  authCodeInput.focus();
});

authCodeInput.addEventListener("input", () => {
  checkBtn.disabled = authCodeInput.value.trim().length < 10;
});

authCodeInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !checkBtn.disabled) checkBtn.click();
});

checkBtn.addEventListener("click", async () => {
  const code = authCodeInput.value.trim();
  if (!code) return;

  const type = document.querySelector('input[name="codeType"]:checked').value;

  resultSection.hidden = false;
  fallbackEl.hidden = true;
  codesEl.innerHTML = "";
  statusEl.className = "loading";
  statusEl.textContent = "Versuche Token zu holen…";
  checkBtn.disabled = true;

  try {
    // Versuch 1: Direkter Call (scheitert meist an CORS)
    const basic = btoa(`${CLIENT_ID}:${CLIENT_SECRET}`);
    const body = new URLSearchParams({
      grant_type: "authorization_code",
      code: code,
    });

    const tokenRes = await fetch(TOKEN_URL, {
      method: "POST",
      headers: {
        "Content-Type": "application/x-www-form-urlencoded",
        Authorization: `Basic ${basic}`,
      },
      body: body.toString(),
    });

    if (!tokenRes.ok) {
      const err = await tokenRes.json().catch(() => ({}));
      throw new Error(err.errorMessage || err.error || `HTTP ${tokenRes.status}`);
    }

    const tokenData = await tokenRes.json();
    const { access_token, account_id, displayName } = tokenData;

    statusEl.className = "success";
    statusEl.textContent = `Angemeldet als ${displayName || account_id}`;

    const types = type === "both" ? ["epic", "xbox"] : [type];
    let found = false;

    for (const t of types) {
      statusEl.textContent = `Lade Codes (${t})…`;

      const codesRes = await fetch(`${CODES_BASE}/${account_id}/${t}`, {
        headers: { Authorization: `Bearer ${access_token}` },
      });

      if (!codesRes.ok) continue;

      const codesData = await codesRes.json();
      if (Array.isArray(codesData) && codesData.length > 0) {
        found = true;
        const title = document.createElement("div");
        title.style.cssText = "margin:1rem 0 0.5rem;color:var(--muted);font-size:0.85rem";
        title.textContent = `Codes (${t}) – ${codesData.length} gefunden`;
        codesEl.appendChild(title);

        const ul = document.createElement("ul");
        ul.className = "code-list";

        codesData.forEach((entry) => {
          const li = document.createElement("li");
          li.className = "code-item";
          const main = typeof entry === "object"
            ? (entry.code || entry.friendCode || entry.codeValue || JSON.stringify(entry))
            : entry;
          li.innerHTML = `<div class="label">${t}</div>${escapeHtml(String(main))}`;
          ul.appendChild(li);
        });

        codesEl.appendChild(ul);
      }
    }

    if (!found) {
      statusEl.className = "";
      statusEl.innerHTML = `<strong>Keine Codes gefunden.</strong><br>
        <span style="color:var(--muted);font-size:0.9rem">
          Mögliche Gründe: Keine Founder-Edition, Codes bereits verbraucht oder nie generiert.
        </span>`;
    } else {
      statusEl.className = "success";
      statusEl.textContent = `Fertig – Codes für ${displayName || "deinen Account"}`;
    }
  } catch (err) {
    console.error(err);
    statusEl.className = "error";
    statusEl.textContent = "API-Aufruf blockiert (CORS) oder Code abgelaufen.";

    // Fallback: fertige curl-Befehle anzeigen
    showFallback(code, type);
  } finally {
    checkBtn.disabled = false;
  }
});

function showFallback(code, type) {
  fallbackEl.hidden = false;

  const types = type === "both" ? ["epic", "xbox"] : [type];

  let html = `
    <p style="margin-top:1.25rem;color:var(--muted);font-size:0.9rem">
      Weil GitHub Pages keine Backend-Proxy erlaubt und Epic CORS blockiert,
      kannst du die Befehle manuell im Terminal ausführen:
    </p>

    <p style="margin-top:1rem;font-size:0.85rem;color:var(--muted)">1. Token holen:</p>
    <pre>curl -X POST "https://account-public-service-prod.ol.epicgames.com/account/api/oauth/token" \\
  -u "${CLIENT_ID}:${CLIENT_SECRET}" \\
  -H "Content-Type: application/x-www-form-urlencoded" \\
  -d "grant_type=authorization_code&code=${escapeHtml(code)}"</pre>

    <p style="margin-top:1rem;font-size:0.85rem;color:var(--muted)">
      2. Aus der Antwort <code>access_token</code> und <code>account_id</code> kopieren und dann:
    </p>`;

  types.forEach((t) => {
    html += `
    <pre>curl -H "Authorization: Bearer DEIN_ACCESS_TOKEN" \\
  "https://fngw-mcp-gc-livefn.ol.epicgames.com/fortnite/api/game/v2/friendcodes/DEINE_ACCOUNT_ID/${t}"</pre>`;
  });

  html += `
    <p style="margin-top:1.25rem;font-size:0.9rem">
      <strong>Bessere Alternative:</strong><br>
      Lade das Repo und starte die lokale Version (kein CORS-Problem):
    </p>
    <pre>git clone https://github.com/Robfreak/fortnite-founder-codes-checker.git
cd fortnite-founder-codes-checker
python web_server.py</pre>
    <p style="font-size:0.85rem;color:var(--muted)">
      Dann öffne <code>http://localhost:8765</code>
    </p>`;

  fallbackEl.innerHTML = html;
}

function escapeHtml(str) {
  return String(str)
    .replace(/&/g, "&")
    .replace(/</g, "<")
    .replace(/>/g, ">")
    .replace(/"/g, """);
}
