const CLIENT_ID = "ec684b8c687f479eadea3cb2ad83f5c6";
const CLIENT_SECRET = "e1f31c211f28413186262d37a13fc84d";
const AUTH_URL = `https://www.epicgames.com/id/api/redirect?clientId=${CLIENT_ID}&responseType=code`;
const TOKEN_URL = "https://account-public-service-prod.ol.epicgames.com/account/api/oauth/token";
const CODES_URL = "https://fngw-mcp-gc-livefn.ol.epicgames.com/fortnite/api/game/v2/friendcodes";

const openAuthBtn = document.getElementById("openAuth");
const authCodeInput = document.getElementById("authCode");
const checkBtn = document.getElementById("checkBtn");
const resultSection = document.getElementById("result");
const statusEl = document.getElementById("status");
const codesEl = document.getElementById("codes");

openAuthBtn.addEventListener("click", () => {
  window.open(AUTH_URL, "_blank", "noopener,noreferrer");
  authCodeInput.focus();
});

authCodeInput.addEventListener("input", () => {
  checkBtn.disabled = authCodeInput.value.trim().length < 10;
});

authCodeInput.addEventListener("keydown", (e) => {
  if (e.key === "Enter" && !checkBtn.disabled) {
    checkBtn.click();
  }
});

checkBtn.addEventListener("click", async () => {
  const code = authCodeInput.value.trim();
  if (!code) return;

  const type = document.querySelector('input[name="codeType"]:checked').value;

  resultSection.hidden = false;
  statusEl.className = "loading";
  statusEl.textContent = "Tausche Code gegen Token…";
  codesEl.innerHTML = "";
  checkBtn.disabled = true;

  try {
    // 1. Token austauschen
    const tokenRes = await fetch("/api/token", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ code }),
    });

    const tokenData = await tokenRes.json();

    if (!tokenRes.ok) {
      throw new Error(tokenData.error || tokenData.errorMessage || "Token-Austausch fehlgeschlagen");
    }

    const { access_token, account_id, displayName } = tokenData;
    statusEl.className = "success";
    statusEl.textContent = `Angemeldet als ${displayName || account_id}`;

    // 2. Codes abrufen
    const types = type === "both" ? ["epic", "xbox"] : [type];
    let found = false;

    for (const t of types) {
      statusEl.textContent = `Lade Codes (${t})…`;

      const codesRes = await fetch(
        `/api/codes?account_id=${encodeURIComponent(account_id)}&type=${t}`,
        {
          headers: { Authorization: `Bearer ${access_token}` },
        }
      );

      const codesData = await codesRes.json();

      if (!codesRes.ok) {
        console.warn(`Fehler bei ${t}:`, codesData);
        continue;
      }

      if (Array.isArray(codesData) && codesData.length > 0) {
        found = true;
        const title = document.createElement("div");
        title.style.margin = "1rem 0 0.5rem";
        title.style.color = "var(--muted)";
        title.style.fontSize = "0.85rem";
        title.textContent = `Codes (${t}) – ${codesData.length} gefunden`;
        codesEl.appendChild(title);

        const ul = document.createElement("ul");
        ul.className = "code-list";

        codesData.forEach((entry) => {
          const li = document.createElement("li");
          li.className = "code-item";

          if (typeof entry === "object" && entry !== null) {
            const main = entry.code || entry.friendCode || entry.codeValue || JSON.stringify(entry);
            li.innerHTML = `<div class="label">${t}</div>${escapeHtml(String(main))}`;
          } else {
            li.textContent = String(entry);
          }
          ul.appendChild(li);
        });

        codesEl.appendChild(ul);
      }
    }

    if (!found) {
      statusEl.className = "";
      statusEl.innerHTML = `
        <strong>Keine Codes gefunden.</strong><br />
        <span style="color:var(--muted);font-size:0.9rem">
          Mögliche Gründe: Keine Founder-Edition, Codes bereits verbraucht,
          oder Codes wurden nie generiert (STW-Menü nie geöffnet).
        </span>`;
    } else {
      statusEl.className = "success";
      statusEl.textContent = `Fertig – Codes für ${displayName || "deinen Account"}`;
    }
  } catch (err) {
    console.error(err);
    statusEl.className = "error";
    statusEl.textContent = err.message || "Ein Fehler ist aufgetreten.";

    // Fallback-Hinweis wenn der Proxy nicht läuft
    if (err.message.includes("Failed to fetch") || err.message.includes("NetworkError")) {
      statusEl.innerHTML += `<br><br><span style="font-size:0.85rem;color:var(--muted)">
        Scheint so, als ob der lokale Server nicht läuft.<br>
        Starte ihn mit: <code>python web_server.py</code>
      </span>`;
    }
  } finally {
    checkBtn.disabled = false;
  }
});

function escapeHtml(str) {
  return str
    .replace(/&/g, "&")
    .replace(/</g, "<")
    .replace(/>/g, ">")
    .replace(/"/g, """);
}
