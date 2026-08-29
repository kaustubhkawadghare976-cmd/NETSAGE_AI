import sys
import os
from pathlib import Path

# Add project root to sys.path for Streamlit Community Cloud (Linux / Container) execution
ROOT_DIR = Path(__file__).resolve().parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

import streamlit as st
from src.ui.styles import apply_netsage_theme, render_header

from src.ui.command_center import render_command_center
from src.ui.diagnostic_workbench import render_diagnostic_workbench
from src.ui.rule_lab import render_rule_lab
from src.ui.case_intelligence import render_case_intelligence
from src.ui.evidence_vault import render_evidence_vault
from src.ui.prompt_studio import render_prompt_studio
from src.ui.human_oversight import render_human_oversight
from src.ui.analytics_hub import render_analytics_hub
from src.ui.live_telemetry import render_live_telemetry
from src.ui.knowledge_base_view import render_knowledge_base
from src.ui.responsible_ai_view import render_responsible_ai
from src.ui.live_demo import render_live_demo

# Set Page Config
st.set_page_config(
    page_title="NetSage AI | Enterprise Cisco Intelligence",
    page_icon="⚡",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Apply Custom Theme CSS
apply_netsage_theme()

def main():
    # Sidebar Navigation & Branding
    st.sidebar.markdown("""
    <div style="text-align: center; padding: 10px 0 20px 0;">
        <h2 style="color: #38bdf8; margin: 0; font-size: 1.6rem; font-weight: 800;">⚡ NetSage AI</h2>
        <div style="font-size: 0.78rem; color: #94a3b8; margin-top: 2px;">Cisco Network Intelligence Platform</div>
        <div style="margin-top: 8px;">
            <span class="badge badge-info">v2.4 Enterprise</span> &nbsp;
            <span class="badge badge-verified">HITL Active</span>
        </div>
    </div>
    """, unsafe_allow_html=True)

    modules = {
        "01 — 🌐 NOC Command Center": render_command_center,
        "02 — 🔬 Diagnostic Workbench": render_diagnostic_workbench,
        "03 — ⚙️ Deterministic Rule Lab": render_rule_lab,
        "04 — 📚 Case Intelligence (52 Cases)": render_case_intelligence,
        "05 — 📑 Evidence Vault & Parser": render_evidence_vault,
        "06 — 📝 Structured Prompt Studio": render_prompt_studio,
        "07 — 🧑‍💼 Human Oversight & Audit Trail": render_human_oversight,
        "08 — 📈 Analytics & MTTR Hub": render_analytics_hub,
        "09 — 🖥️ Live NOC Telemetry": render_live_telemetry,
        "10 — 📖 Cisco Knowledge Base": render_knowledge_base,
        "11 — 🛡️ Responsible AI & Guardrails": render_responsible_ai,
        "12 — 🎯 5-Step Live Demo Flow": render_live_demo,
    }

    selected_module = st.sidebar.radio(
        "Platform Modules:",
        list(modules.keys()),
        index=0
    )

    st.sidebar.markdown("<div class='section-divider'></div>", unsafe_allow_html=True)
    st.sidebar.markdown("""
    <div style="font-size: 0.75rem; color: #64748b; line-height: 1.4;">
        <strong>NetSage AI Engine:</strong><br>
        • 52 Benchmark Incidents<br>
        • 26 Deterministic Rules<br>
        • Multi-Factor Confidence Scorer<br>
        • Human-in-the-Loop Audit Trail<br>
        • Demo AI Offline Support
    </div>
    """, unsafe_allow_html=True)

    # Render Header Banner
    render_header()

    # Route to Selected Module
    module_func = modules[selected_module]
    module_func()

if __name__ == "__main__":
    main()
