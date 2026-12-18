import unicodedata
from pathlib import Path
import numpy as np
import pandas as pd
import streamlit as st

st.set_page_config(
    page_title="Invest in your marketing | 마케팅 예산 배분",
    page_icon="📊",
    layout="wide",
)

# ============================================================
# 디자인 시스템 (Warm Cream & Pastel Bento Dashboard Style)
# ============================================================
CSS = """
<style>
@import url('https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css');
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@500;600;700;800&display=swap');

html, body, .stApp, .stMarkdown, .stButton button, .stTextInput input,
.stNumberInput input, [data-baseweb="tab"] {
    font-family: 'Plus Jakarta Sans', 'Pretendard', -apple-system, BlinkMacSystemFont, sans-serif !important;
    color: #1A1918;
}

.stApp {
    background-color: #FAF6F0;
}
#MainMenu, footer, header { visibility: hidden; }

.block-container {
    max-width: 1280px;
    padding-top: 2.2rem;
    padding-bottom: 4rem;
}

.hero-wrap {
    margin-bottom: 1.2rem;
}
.hero-eyebrow {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: #EFE9E0;
    color: #5C5752;
    font-size: 12.5px;
    font-weight: 700;
    padding: 6px 14px;
    border-radius: 999px;
    letter-spacing: 0.02em;
}
.hero-title {
    font-size: 46px;
    font-weight: 800;
    line-height: 1.12;
    letter-spacing: -0.03em;
    color: #1A1918;
    margin: 12px 0 8px 0;
}
.hero-sub {
    font-size: 15px;
    color: #6F6A64;
    margin: 0;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 10px;
    background: transparent;
    border-bottom: none !important;
    padding-bottom: 8px;
}
.stTabs [data-baseweb="tab-highlight"],
.stTabs [data-baseweb="tab-border"] {
    display: none !important;
}
.stTabs [data-baseweb="tab"] {
    height: auto !important;
    border-radius: 999px !important;
    background-color: #EFE9E0 !important;
    color: #4A4642 !important;
    padding: 10px 20px !important;
    font-size: 14px !important;
    font-weight: 700 !important;
    border: 1px solid transparent !important;
    transition: all 0.18s ease;
}
.stTabs [data-baseweb="tab"]:hover {
    background-color: #E5DDD2 !important;
    color: #1A1918 !important;
}
.stTabs [aria-selected="true"] {
    background-color: #181818 !important;
    color: #FFFFFF !important;
    box-shadow: 0 8px 20px -8px rgba(24, 24, 24, 0.45);
}
.stTabs [aria-selected="true"] p {
    color: #FFFFFF !important;
}

.sec-heading {
    font-size: 17px;
    font-weight: 800;
    color: #1A1918;
    margin: 18px 0 12px 0;
    letter-spacing: -0.01em;
}

.pastel-grid {
    display: grid;
    grid-template-columns: repeat(2, 1fr);
    gap: 16px;
    margin-bottom: 18px;
}
.p-card {
    border-radius: 26px;
    padding: 22px 24px;
    position: relative;
    transition: transform 0.18s ease, box-shadow 0.18s ease;
    min-height: 172px;
    display: flex;
    flex-direction: column;
    justify-content: space-between;
}
.p-card:hover {
    transform: translateY(-3px);
    box-shadow: 0 16px 32px -16px rgba(26, 25, 24, 0.18);
}
.p-pink   { background: linear-gradient(135deg, #F6C6C7 0%, #F9D7D6 100%); }
.p-peach  { background: linear-gradient(135deg, #FAD7B0 0%, #FCE3C6 100%); }
.p-purple { background: linear-gradient(135deg, #DAD3F8 0%, #E7E2FC 100%); }
.p-mint   { background: linear-gradient(135deg, #BFEFD9 0%, #D5F6E7 100%); }

.p-top {
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 8px;
}
.p-cat {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    font-size: 13px;
    font-weight: 700;
    color: #2B2927;
}
.p-icon {
    width: 32px;
    height: 32px;
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.72);
    display: inline-flex;
    align-items: center;
    justify-content: center;
    font-size: 16px;
}
.pill-group {
    display: inline-flex;
    gap: 6px;
    align-items: center;
}
.white-pill {
    background: #FFFFFF;
    color: #1A1918;
    border-radius: 999px;
    padding: 4px 11px;
    font-size: 12px;
    font-weight: 800;
    box-shadow: 0 2px 8px rgba(0, 0, 0, 0.05);
}
.p-title {
    font-size: 21px;
    font-weight: 800;
    color: #181818;
    line-height: 1.3;
    margin: 16px 0 12px 0;
    letter-spacing: -0.02em;
}
.p-foot {
    display: flex;
    justify-content: space-between;
    align-items: center;
    font-size: 12.5px;
    font-weight: 600;
    color: #3E3B38;
}

.side-panel {
    background: #F3ECE4;
    border-radius: 30px;
    padding: 24px 22px;
    border: 1px solid #EAE0D5;
}
.white-card {
    background: #FFFFFF;
    border-radius: 24px;
    padding: 20px 22px;
    border: 1px solid #EFE8DF;
    box-shadow: 0 8px 24px -16px rgba(26, 25, 24, 0.12);
    margin-bottom: 16px;
}
.stat-pill-bar {
    background: #FFFFFF;
    border-radius: 999px;
    padding: 12px 18px;
    display: flex;
    align-items: center;
    justify-content: space-between;
    font-size: 13.5px;
    font-weight: 700;
    margin: 14px 0;
    box-shadow: 0 4px 14px -8px rgba(0,0,0,0.08);
}

.act-head {
    display: flex;
    align-items: baseline;
    gap: 10px;
    margin-bottom: 14px;
}
.act-big {
    font-size: 28px;
    font-weight: 800;
    color: #181818;
}
.act-tag {
    background: #FDF1DF;
    color: #8F5B14;
    font-size: 12px;
    font-weight: 700;
    padding: 4px 10px;
    border-radius: 999px;
}
.bars-wrap {
    display: flex;
    align-items: flex-end;
    justify-content: space-between;
    gap: 8px;
    height: 138px;
    padding-top: 12px;
}
.bar-col {
    flex: 1;
    display: flex;
    flex-direction: column;
    align-items: center;
    gap: 6px;
}
.bar-box {
    width: 100%;
    border-radius: 12px;
    padding: 4px;
    display: flex;
    flex-direction: column;
    justify-content: flex-end;
    gap: 2px;
    background: #F6F2EC;
}
.bar-box.active {
    border: 1.5px solid #181818;
    background: #FFFFFF;
}
.seg {
    width: 100%;
    border-radius: 6px;
}
.bar-lbl {
    font-size: 11px;
    font-weight: 700;
    color: #7A746E;
}
.bar-lbl.active {
    background: #181818;
    color: #FFFFFF;
    padding: 2px 8px;
    border-radius: 999px;
}

.kpi-row {
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 14px;
    margin-bottom: 16px;
}
.kpi-box {
    background: #FFFFFF;
    border: 1px solid #EFE8DF;
    border-radius: 22px;
    padding: 18px 20px;
}
.kpi-lbl {
    font-size: 12.5px;
    font-weight: 700;
    color: #7A746E;
}
.kpi-val {
    font-size: 24px;
    font-weight: 800;
    color: #181818;
    margin-top: 4px;
}

.stButton > button, [data-testid="stFormSubmitButton"] > button {
    border-radius: 999px !important;
    background: #181818 !important;
    color: #FFFFFF !important;
    font-weight: 700 !important;
    border: none !important;
    padding: 0.65rem 1.4rem !important;
    width: 100%;
}
.stButton > button p, [data-testid="stFormSubmitButton"] > button p {
    color: #FFFFFF !important;
}
.stButton > button:hover, [data-testid="stFormSubmitButton"] > button:hover {
    background: #33312E !important;
}
.stTextInput input, .stNumberInput input {
    border-radius: 16px !important;
    background: #FFFFFF !important;
    border: 1.5px solid #E6DDD2 !important;
}

.login-shell {
    max-width: 480px;
    margin: 50px auto 24px auto;
    background: #F3ECE4;
    border: 1px solid #E6DDD2;
    border-radius: 32px;
    padding: 38px 34px 30px 34px;
    text-align: center;
}

@media (max-width: 820px) {
    .pastel-grid, .kpi-row { grid-template-columns: 1fr; }
    .hero-title { font-size: 34px; }
}
</style>
"""
st.markdown(CSS, unsafe_allow_html=True)

CAT_KO = {
    "influencer": "인플루언서",
    "media": "미디어(배너)",
    "search": "검색",
    "social": "소셜",
}
CAT_META = {
    "influencer": {"cls": "p-pink", "icon": "✨", "en": "Influencer Marketing"},
    "media": {"cls": "p-peach", "icon": "🖼️", "en": "Media & Banner"},
    "search": {"cls": "p-purple", "icon": "🔍", "en": "Search Engine"},
    "social": {"cls": "p-mint", "icon": "💬", "en": "Paid Social"},
}
RENAME = {
    "category": "채널",
    "campaign": "캠페인",
    "tier": "도시등급",
    "spend": "지출",
    "revenue": "매출",
}
SUM_COLS = ["impressions", "spend", "clicks", "leads", "orders", "revenue"]
CUTOFF = pd.Timestamp("2021-02-22")


def html(content: str):
    st.markdown(content, unsafe_allow_html=True)


# ---------- 1. 비밀번호 인증 ----------
def get_expected_password() -> str:
    try:
        return str(st.secrets["APP_PASSWORD"])
    except Exception:
        return "kmis"


def check_password() -> bool:
    if st.session_state.get("authed"):
        return True

    _, center_col, _ = st.columns([1, 1.3, 1])
    with center_col:
        html(
            '<div class="login-shell">'
            '<span class="hero-eyebrow">📊 AI BUSINESS CHALLENGE 2027</span>'
            '<h1 style="font-size:34px;font-weight:800;margin:16px 0 8px;letter-spacing:-0.03em;">'
            "Invest in your<br>marketing</h1>"
            '<p style="color:#6F6A64;font-size:14px;margin-bottom:8px;">'
            "스타트업을 위한 채널 성과 진단 및 예산 배분 시뮬레이터</p>"
            '<div style="display:flex;justify-content:center;gap:8px;margin-top:14px;flex-wrap:wrap;">'
            '<span class="white-pill">✨ 인플루언서</span>'
            '<span class="white-pill">🖼️ 미디어</span>'
            '<span class="white-pill">🔍 검색</span>'
            '<span class="white-pill">💬 소셜</span>'
            "</div></div>"
        )
        with st.form("login_form"):
            pw = st.text_input(
                "접속 비밀번호",
                type="password",
                placeholder="비밀번호를 입력하세요",
            )
            submitted = st.form_submit_button("대시보드 입장하기  →")
            if submitted:
                if pw.strip() == get_expected_password():
                    st.session_state["authed"] = True
                    st.rerun()
                else:
                    st.error("비밀번호가 올바르지 않습니다.")
    return False


if not check_password():
    st.stop()


# ---------- 2. 데이터 로드 ----------
def resolve_data_file(candidates: list[str]):
    norm_targets = {unicodedata.normalize("NFC", c).lower() for c in candidates}
    script_dir = Path(__file__).resolve().parent
    cwd = Path.cwd().resolve()

    direct_dirs = [
        script_dir,
        cwd,
        script_dir / "데이터",
        script_dir / "data",
        cwd / "데이터",
        cwd / "data",
        script_dir.parent,
        script_dir.parent / "데이터",
        script_dir.parent / "data",
    ]

    for d in direct_dirs:
        if not d.exists():
            continue
        for name in candidates:
            p = d / name
            if p.is_file() and p.stat().st_size > 0:
                return str(p.resolve())

    search_roots = []
    for r in [script_dir, cwd, script_dir.parent]:
        if r.exists() and r not in search_roots:
            search_roots.append(r)

    skip_parts = {".git", ".github", ".devcontainer", ".venv", "venv", "node_modules", "__pycache__"}
    ignore_files = {
        "streamlit_app.py",
        "readme.md",
        "pyproject.toml",
        "uv.lock",
        "license",
        ".gitignore",
        ".python-version",
    }

    for root in search_roots:
        try:
            for p in root.rglob("*"):
                if not p.is_file() or any(part in skip_parts for part in p.parts):
                    continue
                pname = unicodedata.normalize("NFC", p.name).lower()
                pstem = unicodedata.normalize("NFC", p.stem).lower()
                if pname in ignore_files:
                    continue
                if (pname in norm_targets or pstem in norm_targets) and p.stat().st_size > 0:
                    return str(p.resolve())
        except Exception:
            continue
    return None


def smart_read_table(source) -> pd.DataFrame:
    try:
        df = pd.read_csv(source)
        if df.shape[1] <= 1:
            if hasattr(source, "seek"):
                source.seek(0)
            df = pd.read_csv(source, sep=None, engine="python")
        return df
    except Exception:
        if hasattr(source, "seek"):
            source.seek(0)
        return pd.read_csv(source, sep=None, engine="python")


def prep_marketing_df(raw_df: pd.DataFrame) -> pd.DataFrame:
    df = raw_df.copy()
    df.columns = [str(c).strip() for c in df.columns]
    df["c_date"] = pd.to_datetime(df["c_date"])
    df["campaign"] = df["campaign_name"].astype(str).str.lower().str.strip()
    df["tier"] = np.where(
        df["campaign"].str.contains("tier1"),
        "tier1",
        np.where(df["campaign"].str.contains("tier2"), "tier2", "해당없음"),
    )
    if "mark_spent" in df.columns:
        df = df.rename(columns={"mark_spent": "spend"})
    for col in SUM_COLS:
        df[col] = pd.to_numeric(df[col], errors="coerce").fillna(0)
    return df


@st.cache_data
def read_marketing_cached(resolved_path: str, mtime: float) -> pd.DataFrame:
    return prep_marketing_df(smart_read_table(resolved_path))


@st.cache_data
def read_influencer_cached(resolved_path: str, mtime: float) -> pd.DataFrame:
    df = smart_read_table(resolved_path)
    df.columns = [str(c).strip() for c in df.columns]
    return df


# ---------- 3. 지표 계산 ----------
def add_metrics(g: pd.DataFrame) -> pd.DataFrame:
    g = g.copy()
    spend = g["spend"].replace(0, np.nan)
    imps = g["impressions"].replace(0, np.nan)
    clicks = g["clicks"].replace(0, np.nan)
    leads = g["leads"].replace(0, np.nan)
    orders = g["orders"].replace(0, np.nan)

    g["ROMI(%)"] = (g["revenue"] - g["spend"]) / spend * 100
    g["CTR(%)"] = g["clicks"] / imps * 100
    g["CPC"] = g["spend"] / clicks
    g["CPL"] = g["spend"] / leads
    g["Conv1(%)"] = g["leads"] / clicks * 100
    g["Conv2(%)"] = g["orders"] / leads * 100
    g["CAC"] = g["spend"] / orders
    g["AOV"] = g["revenue"] / orders
    g["Gross profit"] = g["revenue"] - g["spend"]
    return g


def summarize(df: pd.DataFrame, by) -> pd.DataFrame:
    g = df.groupby(by)[SUM_COLS].sum().reset_index()
    return add_metrics(g)


def bootstrap_romi(daily: pd.DataFrame, n: int = 1000, seed: int = 42):
    rng = np.random.default_rng(seed)
    result = {}
    for cat, sub in daily.groupby("category"):
        sp = sub["spend"].to_numpy()
        rv = sub["revenue"].to_numpy()
        k = len(sub)
        idx = rng.integers(0, k, size=(n, k))
        s = sp[idx].sum(axis=1)
        r = rv[idx].sum(axis=1)
        romi = (r - s) / s * 100
        result[cat] = (float(np.percentile(romi, 5)), float(np.percentile(romi, 95)))
    return result


# ---------- 4. 수확체감 모형 ----------
def fit_power(d: pd.DataFrame):
    d = d[(d["spend"] > 0) & (d["revenue"] > 0)]
    x = np.log(d["spend"].to_numpy())
    y = np.log(d["revenue"].to_numpy())
    b, a = np.polyfit(x, y, 1)
    smear = float(np.mean(np.exp(y - (a + b * x))))
    return {
        "a": float(a),
        "b": float(b),
        "smear": smear,
        "min": float(d["spend"].min()),
        "max": float(d["spend"].max()),
        "n": int(len(d)),
    }


def daily_revenue(m: dict, daily_spend: float) -> float:
    if daily_spend <= 0:
        return 0.0
    return float(np.exp(m["a"]) * m["smear"] * (daily_spend ** m["b"]))


def period_revenue(m: dict, total_spend: float, days: int) -> float:
    return days * daily_revenue(m, total_spend / days)


def allocate(
    models: dict,
    budget: float,
    days: int,
    cap_to_max: bool = False,
    steps: int = 200,
) -> dict:
    alloc = {c: 0.0 for c in models}
    if budget <= 0:
        return alloc
    step = budget / steps
    for _ in range(steps):
        best_c, best_gain = None, -np.inf
        for c, m in models.items():
            if cap_to_max and ((alloc[c] + step) / days) > m["max"]:
                continue
            gain = period_revenue(m, alloc[c] + step, days) - period_revenue(
                m, alloc[c], days
            )
            if gain > best_gain:
                best_c, best_gain = c, gain
        if best_c is None:
            break
        alloc[best_c] += step
    return alloc


def evaluate(models: dict, alloc: dict, days: int) -> pd.DataFrame:
    rows = []
    for c, m in models.items():
        spend = alloc[c]
        rev = period_revenue(m, spend, days)
        romi = (rev - spend) / spend * 100 if spend > 0 else np.nan
        note = (
            "관측 최대치 초과(추정 신뢰 낮음)"
            if (spend / days) > (m["max"] * 1.001)
            else "관측 범위 내"
        )
        rows.append(
            {
                "key": c,
                "채널": CAT_KO.get(c, c),
                "배정 예산(INR)": round(spend),
                "예상 매출(INR)": round(rev),
                "예상 ROMI(%)": round(romi, 1) if spend > 0 else np.nan,
                "신뢰도 참고": note,
            }
        )
    return pd.DataFrame(rows)


def holdout_check(daily: pd.DataFrame, cutoff: pd.Timestamp) -> pd.DataFrame:
    rows = []
    for c, sub in daily.groupby("category"):
        tr = sub[sub["c_date"] < cutoff]
        te = sub[sub["c_date"] >= cutoff]
        if len(tr) < 5 or len(te) == 0:
            continue
        m = fit_power(tr)
        pred = np.exp(m["a"]) * m["smear"] * (te["spend"].to_numpy() ** m["b"])
        actual = te["revenue"].to_numpy()
        base = np.full(len(te), tr["revenue"].mean())
        rows.append(
            {
                "채널": CAT_KO.get(c, c),
                "검증 일수": len(te),
                "모형 MAE(INR)": float(np.mean(np.abs(pred - actual))),
                "기준선 MAE(INR)": float(np.mean(np.abs(base - actual))),
            }
        )
    return pd.DataFrame(rows)


def render_weekly_pastel_bars(mkt_df: pd.DataFrame) -> str:
    tmp = mkt_df.copy()
    tmp["week"] = ((tmp["c_date"].dt.day - 1) // 7) + 1
    piv = tmp.groupby(["week", "category"])["revenue"].sum().unstack(fill_value=0)
    totals = piv.sum(axis=1)
    max_tot = float(totals.max()) if len(totals) > 0 else 1.0
    best_wk = int(totals.idxmax()) if len(totals) > 0 else 1

    colors = {
        "influencer": "#F5B8B9",
        "media": "#F9CE9E",
        "search": "#CFC6F6",
        "social": "#B0E9CE",
    }
    cols_html = ""
    for wk in piv.index:
        tot = float(totals.loc[wk])
        box_h = max(36, int(round((tot / max_tot) * 104)))
        segs = ""
        for cat_key in ["influencer", "media", "search", "social"]:
            val = float(piv.loc[wk, cat_key]) if cat_key in piv.columns else 0.0
            seg_h = max(4, int(round((val / tot) * (box_h - 14)))) if tot > 0 else 4
            segs += f'<div class="seg" style="height:{seg_h}px;background:{colors[cat_key]};"></div>'
        act_cls = "active" if wk == best_wk else ""
        cols_html += (
            '<div class="bar-col">'
            f'<div class="bar-box {act_cls}" style="height:{box_h}px;">{segs}</div>'
            f'<span class="bar-lbl {act_cls}">W{wk}</span>'
            "</div>"
        )
    return f'<div class="bars-wrap">{cols_html}</div>'


# ---------- 5. 데이터 준비 ----------
MKT_CANDIDATES = [
    "marketing",
    "Marketing",
    "Marketing.csv",
    "marketing.csv",
    "marketing.txt",
    "마케팅",
    "마케팅.csv",
]
INF_CANDIDATES = [
    "inflencer",
    "influencer",
    "inflencer.csv",
    "influencer.csv",
    "influencer_marketing_roi_dataset.csv",
    "influencer_marketing_roi_dataset",
    "인플렌서",
    "인플루언서",
    "인플렌서.csv",
    "인플루언서.csv",
]

mkt_path = resolve_data_file(MKT_CANDIDATES)
inf_path = resolve_data_file(INF_CANDIDATES)

mkt = None
if mkt_path is not None:
    try:
        mkt = read_marketing_cached(mkt_path, Path(mkt_path).stat().st_mtime)
    except Exception as e:
        st.error(f"`{Path(mkt_path).name}` 파일을 읽는 중 형식 오류가 발생했습니다: {e}")

if mkt is None:
    script_dir = Path(__file__).resolve().parent
    existing_files = [p.name for p in script_dir.iterdir() if p.is_file()]
    st.warning(
        f"폴더에서 마케팅 데이터를 읽지 못했습니다. "
        f"(현재 폴더 내 파일 목록: `{existing_files}`)"
    )
    up_mkt = st.file_uploader(
        "여기에 Marketing.csv(또는 marketing) 파일을 직접 올려서 바로 실행할 수 있습니다",
        type=None,
    )
    if up_mkt is None:
        st.stop()
    mkt = prep_marketing_df(smart_read_table(up_mkt))

inf = None
if inf_path is not None:
    try:
        inf = read_influencer_cached(inf_path, Path(inf_path).stat().st_mtime)
    except Exception:
        inf = None

daily = mkt.groupby(["category", "c_date"])[["spend", "revenue"]].sum().reset_index()
models = {c: fit_power(sub) for c, sub in daily.groupby("category")}
cats = list(models.keys())

ch_raw = summarize(mkt, "category").sort_values("ROMI(%)", ascending=False)
total_spend_feb = float(mkt["spend"].sum())
total_rev_feb = float(mkt["revenue"].sum())
total_romi_feb = (total_rev_feb - total_spend_feb) / total_spend_feb * 100
total_orders_feb = int(mkt["orders"].sum())

main_col, side_col = st.columns([2.35, 1.0], gap="large")

with side_col:
    best_camp = (
        summarize(mkt, ["category", "campaign"])
        .sort_values("ROMI(%)", ascending=False)
        .iloc[0]
    )
    bars_html = render_weekly_pastel_bars(mkt)
    best_cat_ko = CAT_KO.get(best_camp["category"], "")
    best_romi_val = f'{best_camp["ROMI(%)"]:.0f}%'
    best_camp_name = best_camp["campaign"]
    best_orders_val = f'{int(best_camp["orders"]):,}건'
    best_cac_val = f'{best_camp["CAC"]:,.0f} INR'

    side_html = (
        '<div class="side-panel">'
        '<div style="text-align:center;padding-bottom:6px;">'
        '<div style="width:58px;height:58px;border-radius:50%;background:#DDD6F7;'
        'display:inline-flex;align-items:center;justify-content:center;font-size:26px;">🚀</div>'
        '<div style="font-size:18px;font-weight:800;margin-top:10px;">Startup Growth Lab</div>'
        '<div style="font-size:12.5px;color:#7A746E;">2021.02 캠페인 퍼널 리포트</div>'
        "</div>"
        '<div class="stat-pill-bar">'
        f'<span>🛒 총 전환 주문 <b>{total_orders_feb:,}건</b></span>'
        '<span style="color:#7A746E;">11 캠페인 ›</span>'
        "</div>"
        '<div class="white-card">'
        '<div style="display:flex;justify-content:space-between;font-size:12.5px;font-weight:700;color:#7A746E;">'
        "<span>Weekly Revenue Mix</span><span>Feb ▾</span></div>"
        '<div class="act-head" style="margin-top:6px;">'
        f'<span class="act-big">+{total_romi_feb:.1f}%</span>'
        '<span class="act-tag">👍 전체 평균 ROMI</span>'
        "</div>"
        f"{bars_html}"
        "</div>"
        '<div class="sec-heading" style="margin-top:18px;">Top Performing Campaign</div>'
        '<div class="p-card p-pink" style="min-height:140px;padding:18px 20px;">'
        '<div class="p-top">'
        f'<span class="p-cat"><span class="p-icon">🏆</span>{best_cat_ko}</span>'
        f'<span class="white-pill">★ {best_romi_val}</span>'
        "</div>"
        f'<div class="p-title" style="font-size:18px;margin:12px 0 8px;">{best_camp_name}</div>'
        f'<div class="p-foot"><span>주문 {best_orders_val}</span>'
        f'<span>CAC {best_cac_val}</span></div>'
        "</div>"
        '<div class="p-card p-peach" style="min-height:110px;padding:16px 20px;margin-top:12px;">'
        '<div class="p-top">'
        '<span class="p-cat"><span class="p-icon">💡</span>핵심 인사이트</span>'
        '<span class="white-pill">Top 1</span>'
        "</div>"
        '<div style="font-size:13.5px;font-weight:700;color:#2B2927;margin-top:10px;line-height:1.45;">'
        "인플루언서 채널이 소셜 유료광고 대비 약 2.1배 높은 리드→구매 전환율(17.8%)을 기록했습니다."
        "</div></div>"
        "</div>"
    )
    html(side_html)

with main_col:
    html(
        '<div class="hero-wrap">'
        '<span class="hero-eyebrow">🧭 MARKETING BUDGET ALLOCATOR</span>'
        '<h1 class="hero-title">Invest in your<br>marketing</h1>'
        '<p class="hero-sub">2021년 2월 채널·캠페인 데이터 기반의 참고용 의사결정 도구입니다. '
        "인과관계와 미래 성과를 단정하지 않습니다.</p>"
        "</div>"
    )

    tab2, tab3, tab1, tab4 = st.tabs(
        [
            "⊞  채널·캠페인 성과",
            "⚡  예산 배분 시뮬레이터",
            "🔎  데이터 품질 진단",
            "🛡️  모형 검증과 한계",
        ]
    )

    # ----- 탭 A: 채널·캠페인 성과 -----
    with tab2:
        html('<div class="sec-heading">Most Effective Channels (채널별 핵심 성과)</div>')
        cards_html = ""
        for rank_idx, (_, r) in enumerate(ch_raw.iterrows(), start=1):
            ckey = r["category"]
            meta = CAT_META.get(ckey, {"cls": "p-peach", "icon": "📊", "en": ckey})
            top_badge = '<span class="white-pill">🏅 Best ROI</span>' if rank_idx == 1 else ""
            romi_sign = "+" if r["ROMI(%)"] >= 0 else ""
            cards_html += (
                f'<div class="p-card {meta["cls"]}">'
                '<div class="p-top">'
                f'<span class="p-cat"><span class="p-icon">{meta["icon"]}</span>{meta["en"]}</span>'
                f'<span class="pill-group"><span class="white-pill">★ {romi_sign}{r["ROMI(%)"]:.1f}%</span>{top_badge}</span>'
                "</div>"
                f'<div class="p-title">{CAT_KO.get(ckey, ckey)} 채널<br>'
                f'<span style="font-size:15px;font-weight:700;opacity:0.82;">매출 INR {r["revenue"]:,.0f}</span></div>'
                '<div class="p-foot">'
                f'<span>주문 {int(r["orders"]):,}건 · 전환율 {r["Conv2(%)"]:.1f}%</span>'
                f'<span>CAC {r["CAC"]:,.0f}</span>'
                "</div></div>"
            )
        html(f'<div class="pastel-grid">{cards_html}</div>')

        html('<div class="sec-heading">채널별 상세 퍼널 지표 (2021년 2월 합계)</div>')
        ch = ch_raw.copy()
        ch["category"] = ch["category"].map(CAT_KO)
        ch = ch.rename(columns=RENAME)
        show_cols = [
            "채널",
            "지출",
            "매출",
            "ROMI(%)",
            "CTR(%)",
            "CPC",
            "CPL",
            "Conv1(%)",
            "Conv2(%)",
            "CAC",
            "AOV",
            "Gross profit",
        ]
        st.dataframe(ch[show_cols].round(2), hide_index=True)

        c_left, c_right = st.columns(2)
        with c_left:
            html('<div class="sec-heading">ROMI 90% 신뢰구간 (부트스트랩 1,000회)</div>')
            ci = bootstrap_romi(daily)
            ci_df = pd.DataFrame(
                [
                    {
                        "채널": CAT_KO.get(c, c),
                        "ROMI 하한(%)": round(lo, 1),
                        "ROMI 상한(%)": round(hi, 1),
                    }
                    for c, (lo, hi) in ci.items()
                ]
            )
            st.dataframe(ci_df, hide_index=True)
            st.caption("구간이 0%를 가로지르면 일별 변동에 따라 수익성이 흔들릴 수 있음을 뜻합니다.")

        with c_right:
            html('<div class="sec-heading">도시 등급 및 요일별 비교</div>')
            tier = summarize(mkt[mkt["tier"] != "해당없음"], "tier").rename(columns=RENAME)
            st.dataframe(tier[["도시등급", "지출", "매출", "ROMI(%)", "CAC"]].round(1), hide_index=True)

            day_tot = mkt.groupby("c_date")[["spend", "revenue"]].sum().reset_index()
            day_tot["구분"] = np.where(day_tot["c_date"].dt.dayofweek >= 5, "주말", "평일")
            wk = day_tot.groupby("구분")[["spend", "revenue"]].mean().round(0)
            wk["ROMI(%)"] = ((wk["revenue"] - wk["spend"]) / wk["spend"] * 100).round(1)
            st.dataframe(wk.rename(columns={"spend": "일 평균 지출", "revenue": "일 평균 매출"}))

        html('<div class="sec-heading">11개 세부 캠페인 성과 순위</div>')
        camp = summarize(mkt, ["category", "campaign"]).sort_values("ROMI(%)", ascending=False)
        camp["category"] = camp["category"].map(CAT_KO)
        camp = camp.rename(columns=RENAME)
        st.dataframe(camp[["채널", "캠페인", "지출", "매출", "ROMI(%)", "CAC", "AOV"]].round(2), hide_index=True)

    # ----- 탭 B: 예산 배분 시뮬레이터 -----
    with tab3:
        html('<div class="sec-heading">예산 배분 시뮬레이터 (로그-로그 수확체감 모형)</div>')
        st.caption("채널별 일별 지출과 매출의 비선형 관계를 추정해 한계 매출이 가장 큰 채널부터 예산을 배정합니다.")

        c1, c2, c3 = st.columns([1.2, 0.9, 1.1])
        total = c1.number_input("총 마케팅 예산 (INR)", min_value=1000, value=18_000_000, step=500_000)
        days = int(c2.number_input("집행 기간 (일)", min_value=1, max_value=365, value=28))
        cap_opt = c3.checkbox("채널별 과거 일 최대 지출 상한 적용 (권장)", value=True)

        st.markdown("**직접 배분 비율 설정** *(슬라이더 합계가 100%가 되도록 자동 환산됩니다)*")
        slider_cols = st.columns(len(cats))
        raw = {}
        for col, c in zip(slider_cols, cats):
            raw[c] = col.slider(CAT_KO.get(c, c), 0, 100, 25)
        raw_total = sum(raw.values())
        manual = {c: (total * raw[c] / raw_total if raw_total > 0 else 0.0) for c in cats}

        rec = allocate(models, float(total), days, cap_to_max=cap_opt)
        alloc_sum = sum(rec.values())
        rec_df = evaluate(models, rec, days)
        manual_df = evaluate(models, manual, days)

        rec_rev = float(rec_df["예상 매출(INR)"].sum())
        rec_romi = (rec_rev - alloc_sum) / alloc_sum * 100 if alloc_sum > 0 else 0.0
        man_rev = float(manual_df["예상 매출(INR)"].sum())
        man_romi = (man_rev - total) / total * 100 if total > 0 else 0.0

        kpi_sim_html = (
            '<div class="kpi-row">'
            '<div class="kpi-box"><div class="kpi-lbl">추천 배분 예상 매출</div>'
            f'<div class="kpi-val">INR {rec_rev:,.0f}</div></div>'
            '<div class="kpi-box"><div class="kpi-lbl">추천 배분 예상 ROMI</div>'
            f'<div class="kpi-val">+{rec_romi:.1f}%</div></div>'
            '<div class="kpi-box"><div class="kpi-lbl">직접 배분 대비 매출 증분</div>'
            f'<div class="kpi-val">{rec_rev - man_rev:+,.0f}</div></div>'
            "</div>"
        )
        html(kpi_sim_html)

        if cap_opt and alloc_sum < total * 0.999:
            st.info(
                f"과거 일 최대 지출 상한을 적용하여 총 {alloc_sum:,.0f} INR만 배정되었습니다 "
                f"(미배정 잔액: {total - alloc_sum:,.0f} INR). 무리한 외삽을 막기 위한 안전장치입니다."
            )

        html('<div class="sec-heading">AI 추천 포트폴리오 카드</div>')
        sim_cards = ""
        for _, r in rec_df.iterrows():
            ckey = r["key"]
            meta = CAT_META.get(ckey, {"cls": "p-peach", "icon": "📊", "en": ckey})
            share = (r["배정 예산(INR)"] / alloc_sum * 100) if alloc_sum > 0 else 0.0
            romi_txt = f'{r["예상 ROMI(%)"]:+.1f}%' if pd.notna(r["예상 ROMI(%)"]) else "미배정"
            sim_cards += (
                f'<div class="p-card {meta["cls"]}" style="min-height:150px;">'
                '<div class="p-top">'
                f'<span class="p-cat"><span class="p-icon">{meta["icon"]}</span>{CAT_KO.get(ckey, ckey)}</span>'
                f'<span class="pill-group"><span class="white-pill">비중 {share:.0f}%</span>'
                f'<span class="white-pill">★ {romi_txt}</span></span>'
                "</div>"
                f'<div class="p-title" style="font-size:19px;">배정: INR {r["배정 예산(INR)"]:,.0f}</div>'
                '<div class="p-foot">'
                f'<span>예상 매출 INR {r["예상 매출(INR)"]:,.0f}</span>'
                f'<span>{r["신뢰도 참고"]}</span>'
                "</div></div>"
            )
        html(f'<div class="pastel-grid">{sim_cards}</div>')

        t_col1, t_col2 = st.columns(2)
        with t_col1:
            html('<div class="sec-heading">추천 배분 상세표</div>')
            st.dataframe(rec_df.drop(columns=["key"]), hide_index=True)
        with t_col2:
            html('<div class="sec-heading">직접 배분 상세표 (균등/수동 비교)</div>')
            st.dataframe(manual_df.drop(columns=["key"]), hide_index=True)
            st.caption(f"직접 배분 예상 ROMI: {man_romi:.1f}%")

        html('<div class="sec-heading">예산 규모별 예상 ROMI 변화 곡선</div>')
        rows = []
        for mult in [0.5, 0.75, 1.0, 1.25, 1.5, 2.0]:
            b = float(total) * mult
            a = allocate(models, b, days, cap_to_max=cap_opt)
            used = sum(a.values())
            rev = sum(period_revenue(models[c], a[c], days) for c in cats)
            rows.append(
                {
                    "총 예산(INR)": round(b),
                    "예상 ROMI(%)": (rev - used) / used * 100 if used > 0 else 0.0,
                }
            )
        curve = pd.DataFrame(rows).set_index("총 예산(INR)")
        st.line_chart(curve)

    # ----- 탭 C: 데이터 진단 -----
    with tab1:
        html('<div class="sec-heading">1. 마케팅 퍼널 데이터(Marketing) 품질 및 정제 내역</div>')
        row_cnt_str = f"{len(mkt):,}행"
        null_cnt_str = f"{int(mkt.isnull().sum().sum())}건"
        kpi_diag_html = (
            '<div class="kpi-row">'
            '<div class="kpi-box"><div class="kpi-lbl">총 관측 행 수</div>'
            f'<div class="kpi-val">{row_cnt_str}</div></div>'
            '<div class="kpi-box"><div class="kpi-lbl">수집 기간</div>'
            '<div class="kpi-val">21.02.01 ~ 02.28</div></div>'
            '<div class="kpi-box"><div class="kpi-lbl">결측치 합계</div>'
            f'<div class="kpi-val">{null_cnt_str}</div></div>'
            "</div>"
        )
        html(kpi_diag_html)

        st.write("**원본 캠페인 이름 표기 불일치 점검** (`facebOOK_tier2` → 소문자 표준화 처리)")
        camp_cnt = mkt.groupby("campaign_name").size().rename("행 수").reset_index()
        st.dataframe(camp_cnt, hide_index=True)

        html('<div class="sec-heading">2. 인플루언서 데이터(inflencer) 품질 진단 및 기각 근거</div>')
        if inf is None:
            up_inf = st.file_uploader(
                "인플루언서 데이터 파일이 비어 있거나 인식되지 않았습니다. 필요 시 여기에 직접 업로드하세요 (선택)",
                type=None,
            )
            if up_inf is not None:
                inf = smart_read_table(up_inf)
                inf.columns = [str(c).strip() for c in inf.columns]

        if inf is not None:
            num = ["engagements", "estimated_reach", "product_sales", "campaign_duration_days"]
            if all(col in inf.columns for col in num):
                d_c1, d_c2 = st.columns(2)
                d_c1.metric(
                    "비논리 이상치 (참여수 > 도달수)",
                    f"{(inf['engagements'] > inf['estimated_reach']).sum():,}건",
                )
                d_c2.metric(
                    "비논리 이상치 (판매수 > 도달수)",
                    f"{(inf['product_sales'] > inf['estimated_reach']).sum():,}건",
                )
                st.write("**수치형 변수 간 상관계수 행렬** (모든 상관계수가 0에 수렴하는 무작위 합성 데이터)")
                st.dataframe(inf[num].corr().round(4))
                if "platform" in inf.columns:
                    st.write("**플랫폼별 평균 판매량 비교**")
                    plat_mean = (
                        inf.groupby("platform")["product_sales"]
                        .mean()
                        .round(1)
                        .rename("평균 판매량")
                        .reset_index()
                    )
                    st.dataframe(plat_mean, hide_index=True)
                st.info(
                    "검증 결과 독립 난수로 생성된 합성 데이터로 확인되어, "
                    "왜곡된 추천을 막기 위해 예측 엔진에서 공식 배제했습니다."
                )
            else:
                st.warning(f"인플루언서 파일의 컬럼 구조가 예상과 다릅니다. 현재 컬럼: {list(inf.columns)}")

    # ----- 탭 D: 검증과 한계 -----
    with tab4:
        html('<div class="sec-heading">로그-로그 회귀 모형 탄력성 요약</div>')
        mdl = pd.DataFrame(
            [
                {
                    "채널": CAT_KO.get(c, c),
                    "관측 일수": m["n"],
                    "일 최대 관측 지출(INR)": round(m["max"]),
                    "탄력성 b": round(m["b"], 3),
                    "해석": (
                        "1 미만: 지출 증가 대비 매출 증가율 둔화(수확체감)"
                        if m["b"] < 1
                        else "1 이상: 관측 구간 내 선형~체증 반응(외삽 주의)"
                    ),
                }
                for c, m in models.items()
            ]
        )
        st.dataframe(mdl, hide_index=True)

        html('<div class="sec-heading">시간순 홀드아웃 검증 (2월 1~21일 학습 → 2월 22~28일 예측)</div>')
        hold = holdout_check(daily, CUTOFF)
        st.dataframe(hold.round(1), hide_index=True)
        st.caption("모형 MAE가 기준선(단순 평균) MAE보다 낮을수록 예측력이 우수함을 의미합니다.")

        html('<div class="sec-heading">분석 및 의사결정 시 한계점</div>')
        html(
            '<div class="white-card" style="line-height:1.75;font-size:14.5px;color:#3E3B38;">'
            "• <b>표본 기간 제약</b>: 2021년 2월(28일) 단일 월 데이터이므로 계절성과 장기 이월 효과를 반영하지 못합니다.<br>"
            "• <b>내생성 및 인과 한계</b>: 과거 예산이 무작위 배정되지 않았으므로 회귀식은 인과적 보장치가 아닌 관측 기반 추정치입니다.<br>"
            "• <b>시장 환경 차이</b>: 인도 루피(INR) 기준 단가이므로 국내 적용 시에는 상대적 비율(ROMI, 전환율, 예산 비중) 위주로 참고해야 합니다.<br>"
            "• <b>실무 적용 제언</b>: 시뮬레이터가 추천한 예산 비중을 초기 가이드라인으로 삼고, 소규모 A/B 테스트로 한계 효율을 재검증하세요."
            "</div>"
        )
