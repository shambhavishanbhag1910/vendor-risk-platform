import streamlit as st
from src.workflows.vendor_review_workflow import run_vendor_review
st.set_page_config(page_title='Vendor Compliance Risk Agent', layout='wide')
st.title('Autonomous Vendor Compliance & Risk Assessment Agent')
vendor_id=st.selectbox('Select Vendor',['V001','V002','V003'],format_func=lambda x:{'V001':'V001 - Alpha Components','V002':'V002 - Beta Electronics','V003':'V003 - Delta Metals'}[x])
query=st.text_area('Review Query',value=f'Review vendor {vendor_id} and tell me if we should approve, reject, or escalate.')
if st.button('Run Vendor Review'):
    with st.spinner('Running compliance and risk agents...'):
        result=run_vendor_review(vendor_id,query)
    st.subheader('Final Report'); st.markdown(result['report'])
    with st.expander('Legal Findings'): st.json(result['legal_findings'])
    with st.expander('Risk Findings'): st.json(result['risk_findings'])
    with st.expander('Human Gate'): st.json(result['human_gate'])
    with st.expander('Retrieved Evidence'):
        for c in result['retrieved_chunks']:
            st.markdown(f"**{c['file_name']} | score={c['score']}**"); st.write(c['text'])
