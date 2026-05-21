import os
import streamlit as st
from dotenv import load_dotenv

load_dotenv()

from analysis import analyze_sales_data
from coze_api import call_coze_ai


st.set_page_config(
    page_title="AI数字员工协同教学系统",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ============================================================
# Session State：用于保存 AI 报告和本次发送给 Coze 的 Prompt
# ============================================================
if "ai_report" not in st.session_state:
    st.session_state["ai_report"] = ""

if "last_prompt" not in st.session_state:
    st.session_state["last_prompt"] = ""


# =========================
# 页面样式：
# =========================
st.markdown("""
<style>
    :root {
        --cream: #fbf6ef;
        --paper: #fffdf9;
        --paper-2: #fff8f2;
        --line: #eaded3;
        --line-2: #efc9ba;
        --text: #253234;
        --muted: #7c8582;
        --sage: #5f7f6e;
        --sage-light: #dfe9df;
        --teal: #6f9690;
        --coral: #d47b63;
        --peach: #f1c4b2;
        --terracotta: #c56f55;
        --shadow: 0 10px 28px rgba(85, 67, 52, 0.10);
    }

    html, body, [data-testid="stAppViewContainer"] {
        background: var(--cream);
        color: var(--text);
        font-family: "Inter", "PingFang SC", "Microsoft YaHei", sans-serif;
    }

    .block-container {
        padding-top: 1.2rem !important;
        padding-left: 2.0rem !important;
        padding-right: 2.0rem !important;
        max-width: 1320px;
    }

    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}

    [data-testid="stSidebar"] {
        background: linear-gradient(180deg, #fff8f2 0%, #f8efe6 100%);
        border-right: 1px solid #eaded3;
    }

    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p,
    [data-testid="stSidebar"] label,
    [data-testid="stSidebar"] span {
        color: var(--text);
    }

    .sidebar-title {
        padding: 22px 12px 12px 12px;
        text-align: center;
    }

    .sidebar-logo {
        width: 54px;
        height: 54px;
        border-radius: 20px;
        margin: 0 auto 10px auto;
        background:
            radial-gradient(circle at 64% 26%, #efc1af 0 22%, transparent 23%),
            linear-gradient(135deg, #e7efe8, #f9e7db);
        position: relative;
    }

    .sidebar-logo:before {
        content: "🌿";
        position: absolute;
        left: 9px;
        top: 8px;
        font-size: 34px;
    }

    .sidebar-title h2 {
        font-size: 18px;
        line-height: 1.25;
        color: var(--text);
        margin: 0;
        font-weight: 800;
        letter-spacing: .2px;
    }

    .sidebar-title p {
        margin: 8px 0 0 0;
        color: var(--muted);
        font-size: 13px;
    }

    .nav-label {
        margin: 12px 4px 10px 4px;
        color: var(--muted);
        font-size: 14px;
        font-weight: 700;
    }

    div[role="radiogroup"] > label {
        border-radius: 14px;
        padding: 12px 12px !important;
        margin: 5px 0 !important;
        transition: .2s ease;
    }

    div[role="radiogroup"] > label:hover {
        background: rgba(212, 123, 99, .08);
    }

    .sidebar-illo {
        margin: 34px auto 4px auto;
        width: 180px;
        height: 145px;
        position: relative;
        opacity: .92;
    }

    .sidebar-illo .cat {
        position: absolute;
        left: 40px;
        bottom: 9px;
        font-size: 58px;
        filter: grayscale(1) brightness(.45);
        transform: scaleX(-1);
    }

    .sidebar-illo .plant-a {
        position: absolute;
        left: 10px;
        bottom: 25px;
        font-size: 78px;
        color: var(--sage);
    }

    .sidebar-illo .plant-b {
        position: absolute;
        right: 12px;
        bottom: 25px;
        font-size: 62px;
    }

    .version {
        color: #98a09e;
        font-size: 12px;
        padding-left: 8px;
        margin-top: 20px;
    }

    .topbar {
        height: 58px;
        background: rgba(255, 253, 249, .88);
        border: 1px solid var(--line);
        border-radius: 22px;
        box-shadow: 0 8px 22px rgba(85, 67, 52, .06);
        padding: 0 22px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        margin-bottom: 22px;
    }

    .brand {
        display: flex;
        align-items: center;
        gap: 14px;
    }

    .hamburger {
        font-size: 23px;
        color: var(--text);
        margin-right: 2px;
    }

    .brand-logo {
        width: 42px;
        height: 42px;
        border-radius: 16px;
        background: radial-gradient(circle at 70% 28%, #efb2a3 0 20%, transparent 21%),
                    linear-gradient(135deg, #e5eee5, #fff0e5);
        display: flex;
        align-items: center;
        justify-content: center;
        color: var(--sage);
        font-size: 25px;
    }

    .brand-title {
        font-size: 24px;
        font-weight: 850;
        letter-spacing: .2px;
        color: var(--text);
    }

    .brand-subtitle {
        font-size: 15px;
        color: #56605d;
        margin-left: 14px;
        padding-left: 16px;
        border-left: 1px solid var(--line);
    }

    .user-pill {
        display: flex;
        align-items: center;
        gap: 10px;
        color: #47524f;
        font-size: 14px;
        white-space: nowrap;
    }

    .user-avatar {
        width: 32px;
        height: 32px;
        border-radius: 999px;
        background: var(--terracotta);
        color: white;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
    }

    .step-bar {
        height: 52px;
        background: rgba(255, 253, 249, .92);
        border: 1px solid var(--line);
        border-radius: 18px;
        box-shadow: 0 6px 16px rgba(85, 67, 52, .05);
        padding: 0 18px;
        display: flex;
        align-items: center;
        gap: 12px;
        margin-bottom: 20px;
    }

    .step-dot {
        width: 30px;
        height: 30px;
        border-radius: 999px;
        color: white;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-size: 15px;
        font-weight: 850;
        box-shadow: inset 0 -2px 0 rgba(0,0,0,.08);
        flex: 0 0 30px;
    }

    .dot-coral {background: var(--coral);}
    .dot-sage {background: var(--sage);}
    .dot-terra {background: var(--terracotta);}
    .dot-teal {background: var(--teal);}

    .step-title {
        font-size: 19px;
        font-weight: 850;
        color: var(--text);
        letter-spacing: .2px;
    }

    .upload-hero {
        border: 1.6px dashed var(--line-2);
        background:
            radial-gradient(circle at 12% 28%, rgba(242, 196, 178, .44) 0 0, transparent 12%),
            linear-gradient(90deg, #fff4ed 0%, #fffaf6 62%, #fff1e8 100%);
        border-radius: 18px;
        min-height: 122px;
        padding: 26px 30px;
        display: grid;
        grid-template-columns: 180px 1fr;
        align-items: center;
        gap: 20px;
        margin-bottom: 16px;
    }

    .plant-hero {
        position: relative;
        width: 160px;
        height: 92px;
        top: 11px;
    }

    .plant-hero .sun {
        position: absolute;
        left: 29px;
        top: -30px;
        width: 42px;
        height: 42px;
        background: #f0c4b4;
        border-radius: 999px;
    }

    .plant-hero .pot {
        position: absolute;
        left: 55px;
        top: 55px;
        width: 46px;
        height: 38px;
        background: #c8755b;
        border-radius: 0 0 7px 7px;
    }

    .plant-hero .leaf {
        position: absolute;
        left: 55px;
        top: -35px;
        font-size: 70px;
        color: var(--sage);
    }

    .plant-hero .cloud-ground {
        position: absolute;
        left: 14px;
        top: 70px;
        width: 125px;
        height: 34px;
        background: #f8dfd3;
        border-radius: 40px 40px 8px 8px;
        opacity: .72;
    }

    .upload-center {
        text-align: center;
        color: var(--text);
    }

    .upload-icon {
        font-size: 46px;
        line-height: 1;
        color: var(--sage);
        margin-bottom: 6px;
    }

    .upload-copy {
        font-size: 16px;
        margin: 0 0 8px 0;
    }

    .upload-types {
        color: var(--muted);
        font-size: 13px;
        margin-top: 6px;
    }

    div[data-testid="stFileUploader"] {
        background: rgba(255, 253, 249, .78);
        border: 1px solid #eaded3;
        border-radius: 16px;
        padding: 8px 12px 2px 12px;
        margin-top: -6px;
        margin-bottom: 10px;
    }

    div[data-testid="stFileUploader"] section {
        border: none !important;
        padding: 5px !important;
        background: transparent !important;
        display: flex !important;
        justify-content: center !important;
        align-items: center !important;
        gap: 20px !important;
    }

    div[data-testid="stFileUploader"] button {
        background: var(--coral) !important;
        color: #fff !important;
        border: none !important;
        border-radius: 12px !important;
        font-weight: 750 !important;
        padding: 9px 18px !important;
    }

    .file-row {
        border: 1px solid var(--line);
        background: #fffdf9;
        border-radius: 14px;
        padding: 12px 16px;
        display: flex;
        align-items: center;
        justify-content: space-between;
        color: #4b5552;
        font-size: 14px;
        margin-top: 10px;
    }

    .check {
        width: 26px;
        height: 26px;
        border-radius: 50%;
        background: var(--sage);
        color: white;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 800;
    }

    .result-card {
        min-height: 118px;
        border: 1px solid var(--line);
        border-radius: 18px;
        background: linear-gradient(135deg, #fffaf6, #fffdf9);
        padding: 18px 18px;
        box-shadow: 0 6px 18px rgba(85, 67, 52, .045);
    }

    .result-icon {
        width: 48px;
        height: 48px;
        border-radius: 999px;
        background: #f8ded2;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        color: var(--terracotta);
        font-size: 24px;
        margin-right: 12px;
        float: left;
    }

    .result-icon.sage {
        background: var(--sage-light);
        color: var(--sage);
    }

    .result-title {
        font-size: 16px;
        font-weight: 850;
        color: var(--text);
        margin: 2px 0 7px 0;
    }

    .result-text {
        color: #56605d;
        font-size: 13.5px;
        line-height: 1.65;
        margin: 0;
    }

    .summary-strip {
        margin-top: 18px;
        min-height: 78px;
        border: 1px solid var(--line);
        border-radius: 16px;
        background:
            radial-gradient(circle at 93% 38%, rgba(242, 196, 178, .30), transparent 13%),
            linear-gradient(90deg, #fffdf9 0%, #fff1e8 100%);
        padding: 16px 20px;
        position: relative;
        overflow: hidden;
    }

    .desert {
        position: absolute;
        right: 0;
        bottom: 0;
        width: 300px;
        height: 76px;
        opacity: .92;
        pointer-events: none;
    }

    .desert:before {
        content: "";
        position: absolute;
        right: 20px;
        bottom: 0;
        width: 230px;
        height: 54px;
        background: linear-gradient(135deg, #eeb2a3, #f5d8ce);
        clip-path: polygon(0 100%, 20% 45%, 35% 62%, 50% 24%, 70% 64%, 100% 40%, 100% 100%);
        border-radius: 14px;
    }

    .desert:after {
        content: "🌵";
        position: absolute;
        right: 22px;
        bottom: 4px;
        font-size: 50px;
        filter: saturate(.75);
    }

    .question-title {
        font-size: 13.5px;
        font-weight: 750;
        color: var(--text);
        margin-bottom: 7px;
        height: 40px;
        display: flex;
        align-items: flex-start;
    }

    textarea {
        border-radius: 14px !important;
        border: 1.5px solid #e2d7cc !important;
        background: #fffdf9 !important;
        min-height: 108px !important;
        height: 108px !important;
        color: var(--text) !important;
    }

    textarea:focus {
        border-color: var(--sage) !important;
        box-shadow: 0 0 0 3px rgba(95, 127, 110, .12) !important;
    }

    div.stButton > button {
        background: var(--sage) !important;
        color: white !important;
        border: none !important;
        border-radius: 12px !important;
        padding: 10px 26px !important;
        font-size: 15px !important;
        font-weight: 850 !important;
        box-shadow: 0 8px 18px rgba(95, 127, 110, .22);
        transition: all .18s ease;
    }

    div.stButton > button:hover {
        background: #506f60 !important;
        transform: translateY(-1px);
    }

    .counter {
        color: #9aa09e;
        font-size: 12px;
        margin: -6px 0 0 2px;
        height: 20px;
    }

    .tip-strip {
        border: 1px solid #efc9ba;
        background: linear-gradient(90deg, #fff4ed 0%, #fffaf6 72%, #fff1e8 100%);
        border-radius: 16px;
        padding: 16px 20px;
        margin: 0 0 22px 0;
        display: flex;
        align-items: center;
        gap: 14px;
        color: #56605d;
        position: relative;
        overflow: hidden;
    }

    .tip-i {
        width: 30px;
        height: 30px;
        border-radius: 999px;
        background: var(--sage);
        color: white;
        display: inline-flex;
        align-items: center;
        justify-content: center;
        font-weight: 900;
        flex: 0 0 30px;
    }

    .teacher-report {
        border: 1px solid var(--line);
        background: #fffdf9;
        border-radius: 18px;
        padding: 20px 24px;
        margin-top: 18px;
    }

    @media (max-width: 980px) {
        .upload-hero {grid-template-columns: 1fr; text-align: center;}
        .plant-hero {display:none;}
        .brand-title {font-size: 20px;}
        .brand-subtitle {display:none;}
        .user-pill {display:none;}
    }
</style>
""", unsafe_allow_html=True)


# =========================
# 工具函数
# =========================
def format_money(value):
    try:
        return f"¥{float(value):,.2f}"
    except Exception:
        return str(value)


def render_step_head(num, title, color_class):
    st.markdown(
        f"""
        <div class="step-bar">
            <div class="step-dot {color_class}">{num}</div>
            <div class="step-title">{title}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


def build_prompt(analysis_result, student_discovery, student_reason, student_suggestion):
    return f"""
你是《AI数字员工协同教学系统》中的核心数字员工——AI数据分析员。

当前课程：《电子商务数据分析》
当前任务：电商销售数据分析与运营建议生成

请注意：
你不是替学生直接完成作业，而是根据系统数据分析结果和学生填写内容，对学生进行反馈、补充和引导。
请保留学生自己的观点，并在此基础上优化。

【系统客观数据分析结果】

总销售额：{analysis_result['总销售额']}元
总销量：{analysis_result['总销量']}件
平均客单价：{analysis_result['平均客单价']}元
销售额最高商品：{analysis_result['销售额最高商品']}
销售额最高品类：{analysis_result['销售额最高品类']}
销售表现最低地区：{analysis_result['销售表现最低地区']}

商品销售额TOP5：
{analysis_result['商品销售额TOP5']}

地区销售额：
{analysis_result['地区销售额']}

商品类别销售额：
{analysis_result['商品类别销售额']}

系统初步提示：
{analysis_result['初步提示']}

【学生填写内容】

1. 学生的数据发现：
{student_discovery}

2. 学生的原因判断：
{student_reason}

3. 学生的运营建议：
{student_suggestion}

【请你完成以下任务】

一、评价学生的数据发现是否有数据依据；
二、评价学生的原因判断是否合理；
三、评价学生的运营建议是否可执行；
四、补充学生可能忽略的数据现象；
五、生成一份人机协同版《电商销售数据分析报告》草稿；
六、提醒学生AI生成内容需要进一步核对和修改。

【输出格式要求】

请严格按照以下五个部分输出：
一、学生分析反馈
二、数据分析补充
三、运营优化建议
四、人机协同分析报告草稿
五、AI生成内容使用提醒
""".strip()


# =========================
# Session State
# =========================
if "ai_report" not in st.session_state:
    st.session_state["ai_report"] = ""

if "last_prompt" not in st.session_state:
    st.session_state["last_prompt"] = ""


# =========================
# 侧边栏
# =========================
with st.sidebar:
    st.markdown("""
    <div class="sidebar-title">
        <div class="sidebar-logo"></div>
        <h2>AI数字员工协同教学系统</h2>
        <p>学生互动分析页</p>
    </div>
    <div class="nav-label">导航</div>
    """, unsafe_allow_html=True)

    # 四个步骤的导航选项
    has_report = bool(st.session_state.get("ai_report", "").strip())
    
    # 自定义导航按钮样式
    st.markdown("""
    <style>
        a.nav-link {
            text-decoration: none !important;
        }
        a.nav-link > div {
            padding: 12px 16px;
            margin: 6px 0;
            border-radius: 14px;
            background: rgba(255, 253, 249, 0.9);
            border: 1px solid var(--line);
            cursor: pointer;
            transition: 0.2s ease;
        }
        a.nav-link > div:hover {
            background: rgba(212, 123, 99, 0.1);
            border-color: var(--coral);
        }
    </style>
    """, unsafe_allow_html=True)
    
    # 导航按钮
    nav_options = [
        ("1️⃣ 步骤一：上传学习文件", "step1"),
        ("2️⃣ 步骤二：获取数据分析结果", "step2"),
        ("3️⃣ 步骤三：回答问题", "step3"),
        ("4️⃣ 步骤四：生成数据分析报告" , "step4")
    ]
    
    for label, anchor in nav_options:
        num_part = label.split(' ')[0]
        text_part = ' '.join(label.split(' ')[1:])
        
        st.markdown(f"""
        <a href="#{anchor}" class="nav-link">
            <div>
                <div style="display: flex; align-items: center; gap: 10px;">
                    <span style="font-weight: 850; font-size: 15px; color: var(--coral);">{num_part}</span>
                    <span style="font-size: 13.5px; color: var(--text);">{text_part}</span>
                </div>
            </div>
        </a>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="sidebar-illo">
        <div class="plant-a">🌿</div>
        <div class="cat">🐈‍⬛</div>
        <div class="plant-b">🪴</div>
    </div>
    <div class="version">版本 1.0.0</div>
    """, unsafe_allow_html=True)


# =========================
# 顶部栏
# =========================
st.markdown("""
<div class="topbar">
    <div class="brand">
        <div class="hamburger">☰</div>
        <div class="brand-logo">🌿</div>
        <div>
            <span class="brand-title">AI数字员工协同教学系统</span>
            <span class="brand-subtitle">学生互动分析页</span>
        </div>
    </div>
    <div class="user-pill">
        <span class="user-avatar"></span>
        <b>学生端</b>
        <span style="color:#c9b8aa;">|</span>
        <span>当前用户：韩沁霖</span>
    </div>
</div>
""", unsafe_allow_html=True)


# =========================
# 数据分析逻辑
# =========================
analysis_result = None
chart_paths = None

# =========================
# 锚点跳转函数
# =========================
def jump_to_anchor(anchor_name):
    st.markdown(f"""
    <script>
        window.location.href = '#{anchor_name}';
    </script>
    """, unsafe_allow_html=True)


# =========================
# 步骤 1：上传学习文件
# =========================
st.markdown('<a id="step1"></a>', unsafe_allow_html=True)
render_step_head("1", "步骤 1：上传原始数据文件", "dot-coral")

# 文件上传组件
uploaded_file = st.file_uploader(
    "上传学习文件",
    type=["xlsx", "xls"],
    label_visibility="collapsed",
    help="请上传电商销售数据 Excel 文件。"
)

st.markdown("""
<div class="upload-hero">
    <div class="plant-hero">
        <div class="cloud-ground"></div>
        <div class="sun"></div>
        <div class="leaf">🌿</div>
        <div class="pot"></div>
    </div>
    <div class="upload-center">
        <div class="upload-icon">☁︎ ↑</div>
        <p class="upload-copy">将文件拖拽到此处，或点击上方按钮上传文件</p>
        <div class="upload-types">支持 XLSX / XLS；字段建议包含：日期、商品名称、商品类别、地区、销量、销售额、客单价</div>
    </div>
</div>
""", unsafe_allow_html=True)

if uploaded_file:
    st.markdown(
        f"""
        <div class="file-row">
            <span>▣&nbsp;&nbsp;已上传：{uploaded_file.name}</span>
            <span class="check">✓</span>
        </div>
        """,
        unsafe_allow_html=True,
    )
else:
    st.markdown("""
    <div class="file-row">
        <span>▣&nbsp;&nbsp;等待上传：电商销售数据表.xlsx</span>
        <span style="color:#aeb4b2;">未开始</span>
    </div>
    """, unsafe_allow_html=True)

# 处理上传的文件
if uploaded_file is not None:
    try:
        analysis_result, chart_paths = analyze_sales_data(uploaded_file)
    except ValueError as ve:
        st.error(f"数据处理错误：{str(ve)}")
    except Exception as e:
        st.error(f"发生未知错误：{str(e)}")

# 准备分析结果的变量（供步骤2使用）
if analysis_result:
    total_sales = format_money(analysis_result.get("总销售额", 0))
    total_volume = f"{analysis_result.get('总销量', 0):,} 件" if isinstance(analysis_result.get('总销量', 0), (int, float)) else str(analysis_result.get('总销量', '-'))
    avg_order = format_money(analysis_result.get("平均客单价", 0))
    top_product = analysis_result.get("销售额最高商品", "暂未识别")
    top_category = analysis_result.get("销售额最高品类", "暂未识别")
    low_region = analysis_result.get("销售表现最低地区", "暂未识别")
    summary_text = f"系统已完成上传材料解析：销售额最高商品为 {top_product}，优势品类为 {top_category}，需重点关注 {low_region} 的销售表现。"
else:
    total_sales = "待生成"
    total_volume = "待生成"
    avg_order = "待生成"
    top_product = "上传文件后自动识别"
    top_category = "上传文件后自动识别"
    low_region = "上传文件后自动识别"
    summary_text = "上传数据后，系统将自动完成内容解析，并生成数据发现与学习反馈。"


# =========================
# 步骤 2：Python 数据分析结果
# =========================
st.markdown('<a id="step2"></a>', unsafe_allow_html=True)
render_step_head("2", "步骤 2：Python 数据分析结果", "dot-sage")

st.markdown(f"""
<div class="summary-strip">
    <div style="display:flex; gap:12px; align-items:flex-start; max-width:72%;">
        <div class="result-icon sage" style="width:42px;height:42px;font-size:20px;float:none;flex:0 0 42px;">≡</div>
        <div>
            <div class="result-title">分析摘要</div>
            <p class="result-text">{summary_text}</p>
        </div>
    </div>
    <div class="desert"></div>
</div>
""", unsafe_allow_html=True)

if analysis_result:
    st.markdown("")
    m1, m2, m3 = st.columns(3)

    with m1:
        st.markdown(f"""
        <div class="result-card" style="min-height: 90px; padding: 16px 18px;">
            <p style="font-size: 14px; color: #666; margin: 0 0 8px 0;">💰 总销售额</p>
            <p style="font-size: 28px; font-weight: bold; color: #333; margin: 0;">{total_sales}</p>
        </div>
        """, unsafe_allow_html=True)

    with m2:
        st.markdown(f"""
        <div class="result-card" style="min-height: 90px; padding: 16px 18px;">
            <p style="font-size: 14px; color: #666; margin: 0 0 8px 0;">📦 总销量</p>
            <p style="font-size: 28px; font-weight: bold; color: #333; margin: 0;">{total_volume}</p>
        </div>
        """, unsafe_allow_html=True)

    with m3:
        st.markdown(f"""
        <div class="result-card" style="min-height: 90px; padding: 16px 18px;">
            <p style="font-size: 14px; color: #666; margin: 0 0 8px 0;">💴 平均客单价</p>
            <p style="font-size: 28px; font-weight: bold; color: #333; margin: 0;">{avg_order}</p>
        </div>
        """, unsafe_allow_html=True)

    with st.expander("查看详细数据表与图表", expanded=False):
        table_col1, table_col2, table_col3 = st.columns(3)

        with table_col1:
            st.write("**商品销售额 TOP5**")
            st.dataframe(analysis_result["商品销售额TOP5"], use_container_width=True)

        with table_col2:
            st.write("**地区销售额**")
            st.dataframe(analysis_result["地区销售额"], use_container_width=True)

        with table_col3:
            st.write("**商品类别销售额**")
            st.dataframe(analysis_result["商品类别销售额"], use_container_width=True)

        if chart_paths:
            st.write("**数据分析图表**")
            chart_cols = st.columns(2)
            for i, chart_path in enumerate(chart_paths):
                with chart_cols[i % 2]:
                    if os.path.exists(chart_path):
                        st.image(chart_path, use_container_width=True)


# =========================
# 步骤 3：学生回答问题
# =========================
st.markdown('<a id="step3"></a>', unsafe_allow_html=True)
render_step_head("3", "步骤 3：根据分析结果回答相关问题", "dot-terra")

q1, q2, q3 = st.columns(3)

with q1:
    st.markdown('<div class="question-title">问题1：你认为该数据分析结果最需要关注的数据现象是什么？</div>', unsafe_allow_html=True)
    student_discovery = st.text_area(
        "问题1",
        placeholder="请输入你的回答...",
        height=120,
        max_chars=1000,
        label_visibility="collapsed",
        key="discovery",
    )
    st.markdown(f'<div class="counter">{len(student_discovery)} / 1000</div>', unsafe_allow_html=True)

with q2:
    st.markdown('<div class="question-title">问题2：这一现象可能反映了哪些问题？</div>', unsafe_allow_html=True)
    student_reason = st.text_area(
        "问题2",
        placeholder="请输入你的回答...",
        height=120,
        max_chars=1000,
        label_visibility="collapsed",
        key="reason",
    )
    st.markdown(f'<div class="counter">{len(student_reason)} / 1000</div>', unsafe_allow_html=True)

with q3:
    st.markdown('<div class="question-title">问题3：针对以上问题，你有什么优化建议？</div>', unsafe_allow_html=True)
    student_suggestion = st.text_area(
        "问题3",
        placeholder="请输入你的回答...",
        height=120,
        max_chars=1000,
        label_visibility="collapsed",
        key="suggestion",
    )
    st.markdown(f'<div class="counter">{len(student_suggestion)} / 1000</div>', unsafe_allow_html=True)

button_cols = st.columns([1, 1, 1, 0.65])

with button_cols[-1]:
    submitted = st.button("✈ 提交回答", type="primary", use_container_width=True)


# =========================
# 提交逻辑：构建 Prompt → 调用 Coze → 保存并展示
# =========================
if submitted:
    if uploaded_file is None or not analysis_result:
        st.error("请先上传并完成数据分析，再提交回答。")

    elif not student_discovery.strip() or not student_reason.strip() or not student_suggestion.strip():
        st.error("请先完成三个问题，再提交。")

    else:
        prompt = build_prompt(
            analysis_result,
            student_discovery,
            student_reason,
            student_suggestion
        )

        st.session_state["last_prompt"] = prompt

        with st.spinner("AI数据分析员正在分析你的答案并生成初版报告..."):
            ai_report = call_coze_ai(prompt)

        st.session_state["ai_report"] = ai_report


# =========================
# 确认学生回答是否真的传给 Coze
# =========================
if st.session_state["last_prompt"]:
    with st.expander("查看本次发送给 Coze 的 Prompt", expanded=False):
        st.code(st.session_state["last_prompt"], language="text")


# =========================
# 步骤 4：电商销售数据分析报告
# =========================
st.markdown('<a id="step4"></a>', unsafe_allow_html=True)
if st.session_state["ai_report"]:
    render_step_head("4", "步骤 4：生成电商销售数据分析报告", "dot-teal")
    
    st.markdown('<div class="teacher-report">', unsafe_allow_html=True)
    st.markdown('<div style="display:flex; align-items:center; gap:12px; margin-bottom:16px;">', unsafe_allow_html=True)
    st.markdown('<div style="font-size:26px;">✨</div>', unsafe_allow_html=True)
    st.markdown('<h3 style="margin:0; color:var(--text);">AI数据分析员反馈与报告草稿</h3>', unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown(st.session_state["ai_report"])

    st.markdown('</div>', unsafe_allow_html=True)

    st.markdown('<div style="height: 14px;"></div>', unsafe_allow_html=True)
    dl1, dl2, dl3 = st.columns([1, 1, 1])

    with dl2:
        st.download_button(
            label="📥 下载AI数据分析员给你的反馈与初版报告",
            data=st.session_state["ai_report"],
            file_name="AI数据分析员反馈与报告草稿.txt",
            mime="text/plain",
            use_container_width=True,
        )
else:
    render_step_head("4", "步骤 4：电商销售数据分析报告", "dot-teal")
    st.info("📝 请先完成前面的步骤并提交回答，报告生成后即可在此查看！")


# =========================
# 底部提示
# =========================
st.markdown("""
<div class="tip-strip">
    <div class="tip-i">i</div>
    <div>提交后，AI数据分析员将根据你的回答内容进行反馈哦~。同时请注意，数据分析员生成内容仅作为辅助，完整报告仍需自己结合原始数据和课堂要求修改完善~</div>
    <div class="desert" style="transform:scale(.62); transform-origin:right bottom; right:12px;"></div>
</div>
""", unsafe_allow_html=True)