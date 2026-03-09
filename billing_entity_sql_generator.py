import streamlit as st
import re

st.set_page_config(
    page_title="Billing Entity Setup",
    page_icon="⬡",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:ital,opsz,wght@0,9..40,300;0,9..40,400;0,9..40,500;0,9..40,600&family=DM+Mono:wght@400;500&display=swap');

/* ─── Reset & Base ─────────────────────────────────────────── */
*, *::before, *::after { box-sizing: border-box; }

html, body, [class*="css"], .stApp {
    font-family: 'DM Sans', sans-serif !important;
    background: #F7F8FA !important;
    color: #111827 !important;
}

.stApp { min-height: 100vh; }

/* ─── Hide Streamlit chrome ─────────────────────────────────── */
#MainMenu, footer, header { visibility: hidden; }
.block-container {
    padding: 0 !important;
    max-width: 100% !important;
}

/* ─── Top nav bar ───────────────────────────────────────────── */
.topbar {
    background: #fff;
    border-bottom: 1px solid #E5E7EB;
    padding: 0 40px;
    height: 56px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    position: sticky;
    top: 0;
    z-index: 100;
}
.topbar-brand {
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 15px;
    font-weight: 600;
    color: #111827;
    letter-spacing: -0.2px;
}
.topbar-brand .dot {
    width: 28px; height: 28px;
    background: #1D4ED8;
    border-radius: 7px;
    display: flex; align-items: center; justify-content: center;
    font-size: 14px; color: white;
}
.topbar-badge {
    font-size: 11px;
    font-weight: 500;
    background: #EEF2FF;
    color: #4F46E5;
    padding: 3px 9px;
    border-radius: 20px;
    border: 1px solid #C7D2FE;
}

/* ─── Page layout ───────────────────────────────────────────── */
.page-wrap {
    max-width: 1080px;
    margin: 0 auto;
    padding: 40px 40px 80px;
}

/* ─── Page header ───────────────────────────────────────────── */
.page-header {
    margin-bottom: 32px;
}
.page-header h1 {
    font-size: 22px !important;
    font-weight: 600 !important;
    color: #111827 !important;
    margin: 0 0 6px !important;
    letter-spacing: -0.4px;
}
.page-header p {
    font-size: 14px;
    color: #6B7280;
    margin: 0;
    font-weight: 400;
}

/* ─── Cards ─────────────────────────────────────────────────── */
.card {
    background: #fff;
    border: 1px solid #E5E7EB;
    border-radius: 10px;
    padding: 24px;
    margin-bottom: 20px;
}
.card-header {
    display: flex;
    align-items: center;
    gap: 10px;
    margin-bottom: 20px;
    padding-bottom: 16px;
    border-bottom: 1px solid #F3F4F6;
}
.card-icon {
    width: 32px; height: 32px;
    border-radius: 8px;
    display: flex; align-items: center; justify-content: center;
    font-size: 15px;
    flex-shrink: 0;
}
.icon-blue  { background: #EFF6FF; }
.icon-green { background: #F0FDF4; }
.icon-amber { background: #FFFBEB; }
.icon-purple{ background: #F5F3FF; }

.card-title {
    font-size: 13px !important;
    font-weight: 600 !important;
    color: #111827 !important;
    margin: 0 !important;
    letter-spacing: -0.1px;
}
.card-subtitle {
    font-size: 12px;
    color: #9CA3AF;
    margin: 0;
    font-weight: 400;
}

/* ─── Field labels ──────────────────────────────────────────── */
label, .stTextInput label, .stTextArea label {
    font-size: 12.5px !important;
    font-weight: 500 !important;
    color: #374151 !important;
    margin-bottom: 5px !important;
    font-family: 'DM Sans', sans-serif !important;
    letter-spacing: 0 !important;
}

/* ─── Inputs ────────────────────────────────────────────────── */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: #fff !important;
    border: 1px solid #D1D5DB !important;
    border-radius: 7px !important;
    color: #111827 !important;
    font-family: 'DM Sans', sans-serif !important;
    font-size: 13.5px !important;
    font-weight: 400 !important;
    padding: 8px 12px !important;
    transition: border-color 0.15s, box-shadow 0.15s !important;
    box-shadow: 0 1px 2px rgba(0,0,0,0.04) !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #2563EB !important;
    box-shadow: 0 0 0 3px rgba(37,99,235,0.1) !important;
    outline: none !important;
}
.stTextInput > div > div > input::placeholder,
.stTextArea > div > div > textarea::placeholder {
    color: #9CA3AF !important;
    font-weight: 400 !important;
}

/* ─── Buttons ───────────────────────────────────────────────── */
.stButton > button {
    background: #1D4ED8 !important;
    color: #fff !important;
    border: none !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    font-size: 13.5px !important;
    padding: 9px 20px !important;
    border-radius: 7px !important;
    letter-spacing: 0 !important;
    box-shadow: 0 1px 3px rgba(29,78,216,0.3) !important;
    transition: background 0.15s, box-shadow 0.15s, transform 0.1s !important;
    width: auto !important;
}
.stButton > button:hover {
    background: #1E40AF !important;
    box-shadow: 0 3px 8px rgba(29,78,216,0.35) !important;
    transform: translateY(-1px) !important;
}
.stButton > button:active {
    transform: translateY(0) !important;
}

/* Parse button variant */
div[data-testid="column"]:last-child .stButton > button {
    background: #F9FAFB !important;
    color: #374151 !important;
    border: 1px solid #D1D5DB !important;
    box-shadow: 0 1px 2px rgba(0,0,0,0.05) !important;
    font-size: 13px !important;
}
div[data-testid="column"]:last-child .stButton > button:hover {
    background: #F3F4F6 !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.08) !important;
    transform: none !important;
}

/* ─── Form container override ───────────────────────────────── */
div[data-testid="stForm"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}

/* ─── Address parser strip ──────────────────────────────────── */
.parser-strip {
    background: #EFF6FF;
    border: 1px solid #BFDBFE;
    border-radius: 10px;
    padding: 16px 20px;
    margin-bottom: 20px;
    display: flex;
    align-items: center;
    gap: 10px;
}
.parser-label {
    font-size: 12px;
    font-weight: 600;
    color: #1D4ED8;
    text-transform: uppercase;
    letter-spacing: 0.5px;
    white-space: nowrap;
}
.parser-hint {
    font-size: 12px;
    color: #6B7280;
}

/* ─── SQL output ────────────────────────────────────────────── */
.stTabs [data-baseweb="tab-list"] {
    gap: 0 !important;
    background: #F3F4F6 !important;
    padding: 3px !important;
    border-radius: 8px !important;
    border: none !important;
    margin-bottom: 16px !important;
}
.stTabs [data-baseweb="tab"] {
    background: transparent !important;
    border: none !important;
    font-size: 12.5px !important;
    font-weight: 500 !important;
    color: #6B7280 !important;
    padding: 6px 16px !important;
    border-radius: 6px !important;
    font-family: 'DM Sans', sans-serif !important;
}
.stTabs [aria-selected="true"] {
    background: #fff !important;
    color: #111827 !important;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1) !important;
}
.stTabs [data-baseweb="tab-panel"] {
    padding: 0 !important;
}

/* Code blocks */
.stCodeBlock, pre {
    background: #0F172A !important;
    border: 1px solid #1E293B !important;
    border-radius: 8px !important;
    font-family: 'DM Mono', monospace !important;
    font-size: 12.5px !important;
}
code {
    font-family: 'DM Mono', monospace !important;
}

/* ─── Download button ───────────────────────────────────────── */
.stDownloadButton > button {
    background: #F9FAFB !important;
    color: #374151 !important;
    border: 1px solid #D1D5DB !important;
    font-family: 'DM Sans', sans-serif !important;
    font-weight: 500 !important;
    font-size: 13px !important;
    padding: 8px 16px !important;
    border-radius: 7px !important;
    box-shadow: 0 1px 2px rgba(0,0,0,0.05) !important;
    width: auto !important;
}
.stDownloadButton > button:hover {
    background: #F3F4F6 !important;
    border-color: #9CA3AF !important;
}

/* ─── Success / error ───────────────────────────────────────── */
.stSuccess {
    background: #F0FDF4 !important;
    border: 1px solid #BBF7D0 !important;
    border-radius: 8px !important;
    color: #166534 !important;
    font-size: 13.5px !important;
}
.stAlert {
    border-radius: 8px !important;
    font-size: 13.5px !important;
    font-family: 'DM Sans', sans-serif !important;
}

/* ─── Columns gap ───────────────────────────────────────────── */
[data-testid="column"] { padding-left: 8px !important; padding-right: 8px !important; }

/* ─── Divider ───────────────────────────────────────────────── */
hr { border-color: #F3F4F6 !important; margin: 4px 0 20px !important; }

/* ─── Result header ─────────────────────────────────────────── */
.result-bar {
    background: #fff;
    border: 1px solid #E5E7EB;
    border-radius: 10px;
    padding: 16px 20px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    margin-bottom: 16px;
}
.result-bar-left {
    display: flex;
    align-items: center;
    gap: 10px;
}
.result-pill {
    font-size: 11px;
    font-weight: 600;
    background: #D1FAE5;
    color: #065F46;
    padding: 3px 10px;
    border-radius: 20px;
}

/* ─── Field group label ─────────────────────────────────────── */
.field-group-label {
    font-size: 11px;
    font-weight: 600;
    text-transform: uppercase;
    letter-spacing: 0.6px;
    color: #9CA3AF;
    margin-bottom: 14px;
    display: block;
}
</style>
""", unsafe_allow_html=True)

# ── Constants ──────────────────────────────────────────────────────────────
DEFAULT_SIGNATURE = "https://firebasestorage.googleapis.com/v0/b/harold-prod-v2.appspot.com/o/signatures%2FHarold%20Signature.jpg?alt=media&token=46d16e28-acfc-4d30-adc8-116f945ebf31"
DEFAULT_PHONE = "+1-789-489-789"

# ── Address Parser ─────────────────────────────────────────────────────────
def parse_address(raw: str):
    result = {"street": "", "city": "", "state": "", "zip_code": "", "country": ""}
    if not raw.strip():
        return result
    us_with_country = re.match(r"^(.+?),\s*(.+?),\s*([A-Z]{2})\s+(\d{5}(?:-\d{4})?),\s*(.+)$", raw)
    if us_with_country:
        result.update({"street": us_with_country.group(1).strip(), "city": us_with_country.group(2).strip(),
                        "state": us_with_country.group(3).strip(), "zip_code": us_with_country.group(4).strip(),
                        "country": us_with_country.group(5).strip()})
        return result
    us_no_country = re.match(r"^(.+?),\s*(.+?),\s*([A-Z]{2})\s+(\d{5}(?:-\d{4})?)$", raw)
    if us_no_country:
        result.update({"street": us_no_country.group(1).strip(), "city": us_no_country.group(2).strip(),
                        "state": us_no_country.group(3).strip(), "zip_code": us_no_country.group(4).strip()})
        return result
    intl = re.match(r"^(.+?),\s*([A-Za-z\s]+)\s+(\d{4,10})(?:,\s*(.+))?$", raw)
    if intl:
        result.update({"street": intl.group(1).strip(), "city": intl.group(2).strip(),
                        "zip_code": intl.group(3).strip(), "country": intl.group(4).strip() if intl.group(4) else ""})
        return result
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    if len(parts) >= 3:
        result.update({"street": parts[0], "city": parts[1], "country": parts[-1]})
    elif len(parts) == 2:
        result.update({"street": parts[0], "city": parts[1]})
    elif parts:
        result["street"] = parts[0]
    return result

def auto_email(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]", "", value.lower())
    return f"{slug}@info.net" if slug else ""

def sql_val(v):
    if v is None or str(v).strip() == "":
        return "NULL"
    return "'" + str(v).replace("'", "''") + "'"

# ── Session state ──────────────────────────────────────────────────────────
for k in ["ps", "pc", "pst", "pz", "pco"]:
    if k not in st.session_state:
        st.session_state[k] = ""

# ── Top nav ────────────────────────────────────────────────────────────────
st.markdown("""
<div class="topbar">
  <div class="topbar-brand">
    <div class="dot">⬡</div>
    Jules AI — Demo Setup
  </div>
  <span class="topbar-badge">Billing Entity Tool</span>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="page-wrap">', unsafe_allow_html=True)

# ── Page header ────────────────────────────────────────────────────────────
st.markdown("""
<div class="page-header">
  <h1>New Billing Entity</h1>
  <p>Generate the INSERT and UPDATE SQL statements to set up a new billing entity across schemas.</p>
</div>
""", unsafe_allow_html=True)

# ── Address parser card ────────────────────────────────────────────────────
st.markdown("""
<div class="card">
  <div class="card-header">
    <div class="card-icon icon-blue">📍</div>
    <div>
      <p class="card-title">Smart Address Parser</p>
      <p class="card-subtitle">Paste a full address to auto-fill the fields below</p>
    </div>
  </div>
""", unsafe_allow_html=True)

col_addr, col_btn = st.columns([5, 1])
with col_addr:
    raw_address = st.text_input(
        "Full address",
        placeholder="e.g.  2382 NW 147th St, Opa-locka, FL 33054, United States",
        key="raw_address_input",
        label_visibility="collapsed"
    )
with col_btn:
    st.write("")
    parse_clicked = st.button("Parse →", key="parse_btn")

if parse_clicked and raw_address:
    p = parse_address(raw_address)
    st.session_state.update({"ps": p["street"], "pc": p["city"], "pst": p["state"],
                              "pz": p["zip_code"], "pco": p["country"]})
    st.success(f"✓ Parsed — Street: {p['street'] or '–'}  ·  City: {p['city'] or '–'}  ·  ZIP: {p['zip_code'] or '–'}  ·  Country: {p['country'] or '–'}")

st.markdown("</div>", unsafe_allow_html=True)

# ── Main form ──────────────────────────────────────────────────────────────
with st.form("billing_entity_form", clear_on_submit=False):

    # CONFIG card
    st.markdown("""
    <div class="card">
      <div class="card-header">
        <div class="card-icon icon-purple">⚙</div>
        <div>
          <p class="card-title">Configuration</p>
          <p class="card-subtitle">PostgreSQL schema target</p>
        </div>
      </div>
    """, unsafe_allow_html=True)
    schema = st.text_input("Schema name", value="anonymous_40_lotr_extr",
                           placeholder="e.g. anonymous_40_lotr_extr")
    st.markdown("</div>", unsafe_allow_html=True)

    # IDENTITY card
    st.markdown("""
    <div class="card">
      <div class="card-header">
        <div class="card-icon icon-blue">🏢</div>
        <div>
          <p class="card-title">Identity</p>
          <p class="card-subtitle">Core billing entity information</p>
        </div>
      </div>
      <span class="field-group-label">Company</span>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        value      = st.text_input("Value *", placeholder="e.g. GLE Scrap")
    with c2:
        legal_name = st.text_input("Legal Name", placeholder="e.g. GLE Scrap LLC")
    with c3:
        legal_form = st.text_input("Legal Form", placeholder="Inc / LLC / Ltd")

    st.markdown('<span class="field-group-label" style="margin-top:16px;display:block;">Contact</span>', unsafe_allow_html=True)
    c4, c5, c6, c7 = st.columns(4)
    with c4:
        email    = st.text_input("Email", placeholder="Auto-generated if empty")
    with c5:
        phone    = st.text_input("Phone", value=DEFAULT_PHONE)
    with c6:
        fax      = st.text_input("Fax", placeholder="Optional")
    with c7:
        tax_code = st.text_input("Tax Code", placeholder="Optional")

    st.markdown("</div>", unsafe_allow_html=True)

    # ADDRESS card
    st.markdown("""
    <div class="card">
      <div class="card-header">
        <div class="card-icon icon-green">🗺</div>
        <div>
          <p class="card-title">Address</p>
          <p class="card-subtitle">Pre-filled from the parser above when used</p>
        </div>
      </div>
    """, unsafe_allow_html=True)

    address = st.text_input("Full address (stored as-is)", value=raw_address or "",
                             placeholder="Complete address line")

    c8, c9, c10 = st.columns(3)
    with c8:
        custom_address  = st.text_input("Street", value=st.session_state["ps"], placeholder="Street line 1")
        custom_address2 = st.text_input("Street line 2", placeholder="Optional")
    with c9:
        city     = st.text_input("City",    value=st.session_state["pc"], placeholder="e.g. New York")
        state    = st.text_input("State",   value=st.session_state["pst"], placeholder="e.g. NY")
    with c10:
        zip_code = st.text_input("ZIP Code", value=st.session_state["pz"], placeholder="e.g. 10001")
        country  = st.text_input("Country",  value=st.session_state["pco"], placeholder="e.g. United States")
    region = st.text_input("Region", placeholder="Optional")

    st.markdown("</div>", unsafe_allow_html=True)

    # MEDIA card
    st.markdown("""
    <div class="card">
      <div class="card-header">
        <div class="card-icon icon-amber">🖼</div>
        <div>
          <p class="card-title">Media</p>
          <p class="card-subtitle">Logo and signature URLs</p>
        </div>
      </div>
    """, unsafe_allow_html=True)

    cm1, cm2 = st.columns(2)
    with cm1:
        logo_url      = st.text_input("Logo URL", placeholder="https://…")
    with cm2:
        signature_url = st.text_input("Signature URL", value=DEFAULT_SIGNATURE)

    st.markdown("</div>", unsafe_allow_html=True)

    # Submit
    col_sub1, col_sub2 = st.columns([1, 5])
    with col_sub1:
        submitted = st.form_submit_button("Generate SQL →")

# ── SQL generation ─────────────────────────────────────────────────────────
if submitted:
    if not value.strip():
        st.error("Value is required to generate SQL.")
    elif not schema.strip():
        st.error("Schema name is required.")
    else:
        v = value.strip()
        s = schema.strip()
        final_email = email.strip() if email.strip() else auto_email(v)

        insert_sql = f"""INSERT INTO {s}.billing_entities (
    value,
    email,
    address,
    "legalName",
    "legalForm",
    "customAddress",
    "customAddress2",
    city,
    country,
    region,
    "zipCode",
    "taxCode",
    "phoneNumber",
    fax,
    state,
    "logoUrl",
    "signatureUrl"
) VALUES (
    {sql_val(v)},
    {sql_val(final_email)},
    {sql_val(address)},
    {sql_val(legal_name)},
    {sql_val(legal_form)},
    {sql_val(custom_address)},
    {sql_val(custom_address2)},
    {sql_val(city)},
    {sql_val(country)},
    {sql_val(region)},
    {sql_val(zip_code)},
    {sql_val(tax_code)},
    {sql_val(phone)},
    {sql_val(fax)},
    {sql_val(state)},
    {sql_val(logo_url)},
    {sql_val(signature_url)}
);"""

        update_sql = f"""UPDATE {s}.companies   SET "billingEntity" = {sql_val(v)};
UPDATE {s}.sites      SET "billingEntity" = {sql_val(v)};
UPDATE {s}.invoices   SET "billingEntity" = {sql_val(v)};
UPDATE {s}.bookings   SET "billingEntity" = {sql_val(v)};
UPDATE {s}.operations SET "billingEntity" = {sql_val(v)};"""

        full_sql = insert_sql + "\n\n-- ─── Update existing records ──────────────────\n" + update_sql

        st.markdown(f"""
        <div class="card" style="margin-top:8px;">
          <div class="card-header" style="margin-bottom:0;padding-bottom:0;border-bottom:none;">
            <div class="card-icon icon-green">✓</div>
            <div style="flex:1;">
              <p class="card-title">Generated SQL</p>
              <p class="card-subtitle">Entity: <strong>{v}</strong> &nbsp;·&nbsp; Schema: <strong>{s}</strong> &nbsp;·&nbsp; Email: <strong>{final_email}</strong></p>
            </div>
            <span class="result-pill">Ready</span>
          </div>
        </div>
        """, unsafe_allow_html=True)

        st.markdown('<div class="card">', unsafe_allow_html=True)
        tab1, tab2, tab3 = st.tabs(["INSERT", "UPDATE", "Full script"])
        with tab1:
            st.code(insert_sql, language="sql")
        with tab2:
            st.code(update_sql, language="sql")
        with tab3:
            st.code(full_sql, language="sql")
            st.download_button(
                "⬇  Download .sql",
                data=full_sql,
                file_name=f"billing_entity_{v.lower().replace(' ', '_')}.sql",
                mime="text/plain"
            )
        st.markdown("</div>", unsafe_allow_html=True)

st.markdown("</div>", unsafe_allow_html=True)
