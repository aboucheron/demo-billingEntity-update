import streamlit as st
import re

st.set_page_config(
    page_title="Billing Entity SQL Generator",
    page_icon="🗄️",
    layout="wide"
)

st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=JetBrains+Mono:wght@400;600&family=Syne:wght@400;600;800&display=swap');
    html, body, [class*="css"] { font-family: 'Syne', sans-serif; }
    .stApp { background: #0d0f14; color: #e8e8e8; }
    h1, h2, h3 { font-family: 'Syne', sans-serif !important; font-weight: 800 !important; }
    .title-block {
        background: linear-gradient(135deg, #1a1f2e 0%, #0d1117 100%);
        border: 1px solid #2a3040;
        border-left: 4px solid #4f8ef7;
        padding: 2rem 2.5rem;
        margin-bottom: 2rem;
        border-radius: 4px;
    }
    .title-block h1 { font-size: 2rem; margin: 0; color: #ffffff; letter-spacing: -0.5px; }
    .title-block p { color: #8892a4; margin: 0.5rem 0 0 0; font-size: 0.95rem; }
    .section-label {
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.7rem;
        color: #4f8ef7;
        text-transform: uppercase;
        letter-spacing: 2px;
        margin-bottom: 0.8rem;
        display: block;
    }
    .stTextInput > div > div > input,
    .stTextArea > div > div > textarea {
        background: #131720 !important;
        border: 1px solid #2a3040 !important;
        border-radius: 4px !important;
        color: #e8e8e8 !important;
        font-family: 'JetBrains Mono', monospace !important;
        font-size: 0.85rem !important;
    }
    .stTextInput > div > div > input:focus,
    .stTextArea > div > div > textarea:focus {
        border-color: #4f8ef7 !important;
        box-shadow: 0 0 0 1px #4f8ef7 !important;
    }
    label { color: #8892a4 !important; font-size: 0.82rem !important; font-family: 'Syne', sans-serif !important; }
    div[data-testid="stForm"] {
        background: #131720;
        border: 1px solid #1e2535;
        border-radius: 6px;
        padding: 2rem;
    }
    .stButton > button {
        background: #4f8ef7 !important;
        color: #fff !important;
        border: none !important;
        font-family: 'Syne', sans-serif !important;
        font-weight: 600 !important;
        font-size: 0.9rem !important;
        padding: 0.6rem 2rem !important;
        border-radius: 4px !important;
        letter-spacing: 0.5px;
        width: 100%;
    }
    .stButton > button:hover { background: #3a7be0 !important; }
    .divider { border: none; border-top: 1px solid #1e2535; margin: 1.5rem 0; }
    .parse-box {
        background: #0e1520;
        border: 1px dashed #2a3a55;
        border-radius: 6px;
        padding: 1.2rem 1.5rem;
        margin-bottom: 1.5rem;
    }
    .info-tag {
        display: inline-block;
        background: #1a2535;
        border: 1px solid #2a3a50;
        color: #4f8ef7;
        font-family: 'JetBrains Mono', monospace;
        font-size: 0.68rem;
        padding: 2px 8px;
        border-radius: 3px;
        margin-left: 6px;
    }
</style>
""", unsafe_allow_html=True)

DEFAULT_SIGNATURE = "https://firebasestorage.googleapis.com/v0/b/harold-prod-v2.appspot.com/o/signatures%2FHarold%20Signature.jpg?alt=media&token=46d16e28-acfc-4d30-adc8-116f945ebf31"
DEFAULT_PHONE = "+1-789-489-789"

# ── Address Parser ──────────────────────────────────────────────────────────
def parse_address(raw: str):
    """
    Best-effort parser for common address formats.
    Returns dict: street, city, state, zip_code, country
    """
    result = {"street": "", "city": "", "state": "", "zip_code": "", "country": ""}
    if not raw.strip():
        return result

    # Try: "Street, City, State ZIP, Country"  (US style with country at end)
    # e.g. "2382 NW 147th St, Opa-locka, FL 33054, United States"
    us_with_country = re.match(
        r"^(.+?),\s*(.+?),\s*([A-Z]{2})\s+(\d{5}(?:-\d{4})?),\s*(.+)$", raw
    )
    if us_with_country:
        result["street"]   = us_with_country.group(1).strip()
        result["city"]     = us_with_country.group(2).strip()
        result["state"]    = us_with_country.group(3).strip()
        result["zip_code"] = us_with_country.group(4).strip()
        result["country"]  = us_with_country.group(5).strip()
        return result

    # Try: "Street, City, State ZIP"  (US style without country)
    us_no_country = re.match(
        r"^(.+?),\s*(.+?),\s*([A-Z]{2})\s+(\d{5}(?:-\d{4})?)$", raw
    )
    if us_no_country:
        result["street"]   = us_no_country.group(1).strip()
        result["city"]     = us_no_country.group(2).strip()
        result["state"]    = us_no_country.group(3).strip()
        result["zip_code"] = us_no_country.group(4).strip()
        return result

    # Try: "Street, City POSTCODE, Country"  (international / Singapore style)
    # e.g. "105 Cecil St, Singapore 069534"  or  "105 Cecil St, Singapore 069534, Singapore"
    intl = re.match(r"^(.+?),\s*([A-Za-z\s]+)\s+(\d{4,10})(?:,\s*(.+))?$", raw)
    if intl:
        result["street"]   = intl.group(1).strip()
        result["city"]     = intl.group(2).strip()
        result["zip_code"] = intl.group(3).strip()
        result["country"]  = intl.group(4).strip() if intl.group(4) else ""
        return result

    # Fallback: split by commas, put first part as street, last as country, middle as city
    parts = [p.strip() for p in raw.split(",") if p.strip()]
    if len(parts) >= 3:
        result["street"]  = parts[0]
        result["city"]    = parts[1]
        result["country"] = parts[-1]
    elif len(parts) == 2:
        result["street"] = parts[0]
        result["city"]   = parts[1]
    elif len(parts) == 1:
        result["street"] = parts[0]
    return result

def auto_email(value: str) -> str:
    slug = re.sub(r"[^a-z0-9]", "", value.lower().replace(" ", ""))
    return f"{slug}@info.net" if slug else ""

# ── Header ──────────────────────────────────────────────────────────────────
st.markdown("""
<div class="title-block">
    <h1>🗄️ Billing Entity SQL Generator</h1>
    <p>Fill in the form to generate INSERT + UPDATE statements for a new billing entity.</p>
</div>
""", unsafe_allow_html=True)

# ── Session state for parsed address ────────────────────────────────────────
for k in ["parsed_street","parsed_city","parsed_state","parsed_zip","parsed_country"]:
    if k not in st.session_state:
        st.session_state[k] = ""

# ── Address Auto-parse Panel ─────────────────────────────────────────────────
st.markdown('<div class="parse-box">', unsafe_allow_html=True)
st.markdown('<span class="section-label">📍 Smart Address Parser <span class="info-tag">optional — fills fields below automatically</span></span>', unsafe_allow_html=True)

col_addr, col_btn = st.columns([4, 1])
with col_addr:
    raw_address = st.text_input(
        "Paste full address here to auto-fill",
        placeholder='e.g. 2382 NW 147th St, Opa-locka, FL 33054, United States',
        key="raw_address_input",
        label_visibility="collapsed"
    )
with col_btn:
    st.write("")
    if st.button("⚡ Parse", key="parse_btn"):
        parsed = parse_address(raw_address)
        st.session_state["parsed_street"]  = parsed["street"]
        st.session_state["parsed_city"]    = parsed["city"]
        st.session_state["parsed_state"]   = parsed["state"]
        st.session_state["parsed_zip"]     = parsed["zip_code"]
        st.session_state["parsed_country"] = parsed["country"]

st.markdown('</div>', unsafe_allow_html=True)

# ── Main Form ────────────────────────────────────────────────────────────────
with st.form("billing_entity_form"):
    st.markdown('<span class="section-label">⚙ Configuration</span>', unsafe_allow_html=True)
    schema = st.text_input("PostgreSQL Schema Name", value="anonymous_40_lotr_extr",
                           placeholder="e.g. anonymous_40_lotr_extr")

    st.markdown('<hr class="divider">', unsafe_allow_html=True)
    st.markdown('<span class="section-label">🏢 Identity</span>', unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        value      = st.text_input("Value *", placeholder="e.g. GLE Scrap")
        legal_name = st.text_input("Legal Name", placeholder="e.g. GLE Scrap LLC")
        legal_form = st.text_input("Legal Form", placeholder="e.g. Inc, LLC, Ltd")
    with col2:
        email   = st.text_input("Email", placeholder="auto-generated from Value if empty")
        phone   = st.text_input("Phone Number", value=DEFAULT_PHONE)
        fax     = st.text_input("Fax", placeholder="(optional)")
        tax_code= st.text_input("Tax Code", placeholder="(optional)")

    st.markdown('<hr class="divider">', unsafe_allow_html=True)
    st.markdown('<span class="section-label">📌 Address <span class="info-tag">pre-filled by parser above</span></span>', unsafe_allow_html=True)

    address = st.text_input("Full Address (stored as-is)", placeholder="Full address line",
                            value=raw_address if raw_address else "")

    col3, col4 = st.columns(2)
    with col3:
        custom_address  = st.text_input("Custom Address (Street)", value=st.session_state["parsed_street"])
        custom_address2 = st.text_input("Custom Address 2", placeholder="(optional)")
        city            = st.text_input("City", value=st.session_state["parsed_city"])
    with col4:
        state   = st.text_input("State", value=st.session_state["parsed_state"])
        zip_code= st.text_input("Zip Code", value=st.session_state["parsed_zip"])
        country = st.text_input("Country", value=st.session_state["parsed_country"])
        region  = st.text_input("Region", placeholder="(optional)")

    st.markdown('<hr class="divider">', unsafe_allow_html=True)
    st.markdown('<span class="section-label">🖼 Media URLs</span>', unsafe_allow_html=True)

    col5, col6 = st.columns(2)
    with col5:
        logo_url = st.text_input("Logo URL", placeholder="https://...")
    with col6:
        signature_url = st.text_input("Signature URL", value=DEFAULT_SIGNATURE)

    submitted = st.form_submit_button("⚡ Generate SQL")

# ── SQL Generation ───────────────────────────────────────────────────────────
def sql_val(v):
    if v is None or str(v).strip() == "":
        return "NULL"
    return "'" + str(v).replace("'", "''") + "'"

if submitted:
    if not value.strip():
        st.error("⚠️  **Value** is required.")
    elif not schema.strip():
        st.error("⚠️  **Schema Name** is required.")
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

        full_sql = insert_sql + "\n\n-- Update existing records\n" + update_sql

        st.markdown('<span class="section-label">📋 Generated SQL</span>', unsafe_allow_html=True)

        tab1, tab2, tab3 = st.tabs(["✅ INSERT", "🔄 UPDATE", "📄 Full Script"])
        with tab1:
            st.code(insert_sql, language="sql")
        with tab2:
            st.code(update_sql, language="sql")
        with tab3:
            st.code(full_sql, language="sql")
            st.download_button(
                label="⬇️  Download .sql file",
                data=full_sql,
                file_name=f"billing_entity_{v.replace(' ', '_').lower()}.sql",
                mime="text/plain"
            )

        st.success(f"✔ SQL generated for **{v}** | email: `{final_email}` | schema: `{s}`")
