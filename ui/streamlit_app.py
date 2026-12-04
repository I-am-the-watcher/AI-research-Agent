import requests
import streamlit as st

API = "http://localhost:8000"
st.set_page_config(page_title="Research Agent", layout="wide")
st.title("Autonomous Research Agent")

if "run_id" not in st.session_state:
    st.session_state.run_id = None
    st.session_state.final_run = None

q = st.text_area("Research question", placeholder="e.g. How effective are 4-day work weeks on productivity?")

if st.session_state.final_run is None:
    if st.button("Run research", disabled=not q.strip() or st.session_state.run_id is not None):
        run_id = requests.post(f"{API}/research", json={"question": q}).json()["run_id"]
        st.session_state.run_id = run_id
        st.rerun()

if st.session_state.run_id:
    run = requests.get(f"{API}/research/{st.session_state.run_id}").json()
    if run["status"] in ("completed", "failed"):
        st.session_state.final_run = run
        st.session_state.run_id = None
        st.rerun()
    else:
        st.status(f"Stage: {run.get('stage') or 'queued'}")
        time.sleep(3)
        st.rerun()

if st.session_state.final_run:
    run = st.session_state.final_run
    st.markdown(run["report"])
    v = run.get("verification") or {}
    with st.expander(f"Conflicts detected ({len(v.get('conflicts', []))})"):
        for c in v.get("conflicts", []):
            st.write(f"**{c['topic']}** - sources {c['source_ids']}: {c['explanation']}")
    with st.expander(f"Evidence ({len(run.get('findings') or [])} verified claims)"):
        for f in run.get("findings") or []:
            st.write(f"- {f['statement']}  \n  _\"{f['quote']}\"_ - {f['url']}")