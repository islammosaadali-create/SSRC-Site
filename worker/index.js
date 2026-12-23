// SSRC Worker: serves the static site from ./site and handles the paid course.
//
// Routes the Worker handles before static files (see run_worker_first in wrangler.toml):
//   POST /api/checkout  -> creates a Stripe Checkout Session and redirects to Stripe
//   GET  /api/verify    -> Stripe sends the student here after paying; checks the payment, signs them in
//   POST /api/login     -> emails a sign-in link to a student who already paid
//   GET  /api/magic     -> opens that sign-in link
//   GET  /api/logout    -> signs out
//   /learn/*            -> course content, only for signed-in students
//
// Secrets (set with `npx wrangler secret put NAME`, never committed):
//   STRIPE_SECRET_KEY   Stripe secret key (sk_live_... or sk_test_...)
//   SESSION_SECRET      any long random string, used to sign cookies and links
//   RESEND_API_KEY      optional, enables emailed sign-in links (resend.com)
// Plain settings in wrangler.toml [vars]: STRIPE_PRICE_ID, COURSE_ID, EMAIL_FROM

const COOKIE = "ssrc_course";
const ACCESS_DAYS = 365;
const LINK_MINUTES = 30;

export default {
  async fetch(request, env) {
    const url = new URL(request.url);
    const p = url.pathname;
    try {
      if (p === "/api/checkout" && request.method === "POST") return await checkout(url, env);
      if (p === "/api/verify") return await verify(url, env);
      if (p === "/api/login" && request.method === "POST") return await login(request, url, env);
      if (p === "/api/magic") return await magic(url, env);
      if (p === "/api/logout") return signedOut(url);
      if (p.startsWith("/api/")) return new Response("Not found", { status: 404 });
      if (p === "/learn" || p.startsWith("/learn/")) return await learn(request, url, env);
    } catch (err) {
      console.error(p, err && err.stack || err);
      return redirect(url, "/course-access.html?m=error");
    }
    return env.ASSETS.fetch(request);
  },
};

// ---------- Routes ----------

async function checkout(url, env) {
  // Until Stripe is connected, tell visitors enrolment opens soon instead of failing.
  if (!env.STRIPE_SECRET_KEY || !env.STRIPE_PRICE_ID) return redirect(url, "/course-access.html?m=soon");
  const s = await stripe(env, "POST", "checkout/sessions", {
    mode: "payment",
    "line_items[0][price]": env.STRIPE_PRICE_ID,
    "line_items[0][quantity]": "1",
    customer_creation: "always",
    allow_promotion_codes: "true",
    "metadata[course]": env.COURSE_ID,
    "payment_intent_data[metadata][course]": env.COURSE_ID,
    success_url: `${url.origin}/api/verify?session_id={CHECKOUT_SESSION_ID}`,
    cancel_url: `${url.origin}/course-access.html?m=cancel`,
  });
  return Response.redirect(s.url, 303);
}

async function verify(url, env) {
  const id = url.searchParams.get("session_id") || "";
  if (!/^cs_[A-Za-z0-9_]+$/.test(id)) return redirect(url, "/course-access.html?m=unpaid");
  const s = await stripe(env, "GET", `checkout/sessions/${id}`);
  const email = s.customer_details && s.customer_details.email;
  if (!isPaid(s, env) || !email) return redirect(url, "/course-access.html?m=unpaid");
  return signIn(url, env, email);
}

async function login(request, url, env) {
  const form = await request.formData();
  const typed = String(form.get("email") || "").trim();
  const email = typed.toLowerCase();
  // Always answer the same way so the form does not reveal who is enrolled.
  const done = redirect(url, "/course-access.html?m=sent");
  if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email) || email.length > 254) return done;
  // Stripe matches the email as the student typed it at checkout, so try both spellings.
  const paid = (await hasPaid(env, typed)) || (typed !== email && (await hasPaid(env, email)));
  if (!paid) return done;
  const token = await sign(env, `link|${email}|${Date.now() + LINK_MINUTES * 60e3}`);
  const link = `${url.origin}/api/magic?t=${encodeURIComponent(token)}`;
  await sendEmail(env, email, link);
  return done;
}

async function magic(url, env) {
  const v = await unsign(env, url.searchParams.get("t") || "");
  const [kind, email, exp] = (v || "").split("|");
  if (kind !== "link" || !email || Date.now() > Number(exp)) return redirect(url, "/course-access.html?m=expired");
  return signIn(url, env, email);
}

// Free sample: lesson 1 (with its assets and audio) is open to everyone. Keep in step with free_lesson in source/course.py.
const FREE = /^\/learn\/pft\/(m3-p1(\.html)?$|assets\/|audio\/m3-p1\/)/;

async function learn(request, url, env) {
  if (FREE.test(url.pathname)) return env.ASSETS.fetch(request);
  // Temporary open preview: OPEN_PREVIEW = "1" in wrangler.toml opens every lesson without sign-in.
  // Set it back to "0" (and open_preview to False in source/course.py) to restore the paid gate.
  if (env.OPEN_PREVIEW === "1") {
    const res = await env.ASSETS.fetch(request);
    const out = new Response(res.body, res);
    out.headers.set("Cache-Control", "no-store");
    out.headers.set("X-Robots-Tag", "noindex");
    return out;
  }
  const v = await unsign(env, readCookie(request, COOKIE));
  const [kind, , exp] = (v || "").split("|");
  if (kind !== "access" || Date.now() > Number(exp)) return redirect(url, "/course-access.html?m=signin");
  const res = await env.ASSETS.fetch(request);
  const out = new Response(res.body, res);
  out.headers.set("Cache-Control", "private, no-store");
  out.headers.set("X-Robots-Tag", "noindex");
  return out;
}

// ---------- Helpers ----------

function isPaid(s, env) {
  return s && s.payment_status === "paid" && s.metadata && s.metadata.course === env.COURSE_ID;
}

async function hasPaid(env, email) {
  const q = { status: "complete", limit: "100", "customer_details[email]": email };
  const list = await stripe(env, "GET", "checkout/sessions", q);
  return (list.data || []).some((s) => isPaid(s, env));
}

async function signIn(url, env, email) {
  const token = await sign(env, `access|${email.toLowerCase()}|${Date.now() + ACCESS_DAYS * 864e5}`);
  const res = redirect(url, "/learn/");
  res.headers.append("Set-Cookie", `${COOKIE}=${token}; Path=/; Max-Age=${ACCESS_DAYS * 86400}; HttpOnly; Secure; SameSite=Lax`);
  return res;
}

function signedOut(url) {
  const res = redirect(url, "/course.html");
  res.headers.append("Set-Cookie", `${COOKIE}=; Path=/; Max-Age=0; HttpOnly; Secure; SameSite=Lax`);
  return res;
}

function redirect(url, path) {
  return new Response(null, { status: 303, headers: { Location: new URL(path, url.origin).href } });
}

function readCookie(request, name) {
  const h = request.headers.get("Cookie") || "";
  for (const part of h.split(/;\s*/)) {
    const i = part.indexOf("=");
    if (i > 0 && part.slice(0, i) === name) return part.slice(i + 1);
  }
  return "";
}

async function stripe(env, method, path, params = {}) {
  if (!env.STRIPE_SECRET_KEY) throw new Error("STRIPE_SECRET_KEY is not set");
  const body = new URLSearchParams(params).toString();
  const u = `https://api.stripe.com/v1/${path}` + (method === "GET" && body ? `?${body}` : "");
  const r = await fetch(u, {
    method,
    headers: {
      Authorization: `Bearer ${env.STRIPE_SECRET_KEY}`,
      "Content-Type": "application/x-www-form-urlencoded",
    },
    body: method === "GET" ? undefined : body,
  });
  const data = await r.json();
  if (!r.ok) throw new Error(`Stripe ${r.status}: ${data.error && data.error.message}`);
  return data;
}

async function sendEmail(env, to, link) {
  if (!env.RESEND_API_KEY) {
    console.warn("RESEND_API_KEY is not set, so the sign-in link was not emailed");
    return;
  }
  const r = await fetch("https://api.resend.com/emails", {
    method: "POST",
    headers: { Authorization: `Bearer ${env.RESEND_API_KEY}`, "Content-Type": "application/json" },
    body: JSON.stringify({
      from: env.EMAIL_FROM,
      to: [to],
      subject: "Your SSRC course sign-in link",
      html: `<p>Hello,</p><p>Use this link to open your SSRC course. It works for ${LINK_MINUTES} minutes.</p><p><a href="${link}">Open my course</a></p><p>If you did not ask for this, you can ignore this email.</p>`,
    }),
  });
  if (!r.ok) console.error("Resend", r.status, await r.text());
}

// Signed tokens: base64url(value).base64url(HMAC-SHA256(value))
const enc = new TextEncoder();
const b64 = (buf) => btoa(String.fromCharCode(...new Uint8Array(buf))).replace(/\+/g, "-").replace(/\//g, "_").replace(/=+$/, "");
const unb64 = (s) => Uint8Array.from(atob(s.replace(/-/g, "+").replace(/_/g, "/")), (c) => c.charCodeAt(0));

async function key(env) {
  if (!env.SESSION_SECRET || env.SESSION_SECRET.length < 32) throw new Error("SESSION_SECRET is missing or too short");
  return crypto.subtle.importKey("raw", enc.encode(env.SESSION_SECRET), { name: "HMAC", hash: "SHA-256" }, false, ["sign", "verify"]);
}

async function sign(env, value) {
  const v = enc.encode(value);
  const mac = await crypto.subtle.sign("HMAC", await key(env), v);
  return `${b64(v)}.${b64(mac)}`;
}

async function unsign(env, token) {
  const [v, mac] = String(token).split(".");
  if (!v || !mac) return null;
  try {
    const data = unb64(v);
    const ok = await crypto.subtle.verify("HMAC", await key(env), unb64(mac), data);
    return ok ? new TextDecoder().decode(data) : null;
  } catch {
    return null;
  }
}
