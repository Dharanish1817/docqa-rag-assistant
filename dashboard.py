import os
import requests
import streamlit as st
st.title("Document Q&A")
base=os.getenv("DOCQA_URL","http://localhost:8000").rstrip("/")
files=st.file_uploader("Upload UTF-8 text documents",accept_multiple_files=True,type=["txt","md"])
def call(path,payload):
    r=requests.post(base+path,json=payload,timeout=90)
    r.raise_for_status()
    return r.json()
if st.button("Index documents"):
    try:
        docs={f.name:f.getvalue().decode("utf-8") for f in files}
        st.success(call("/ingest",{"documents":docs}))
    except (ValueError,requests.RequestException) as e: st.error(str(e))
q=st.text_input("Question")
if st.button("Ask") and q.strip():
    try:
        result=call("/ask",{"question":q})
        st.write(result["answer"])
        for source in result["sources"]:
            with st.expander(str(source["id"])+" — "+source["source"]): st.text(source["excerpt"])
    except requests.RequestException as e: st.error(str(e))
st.caption("Local single-user prototype. Uploaded text is sent to the configured embedding provider.")
