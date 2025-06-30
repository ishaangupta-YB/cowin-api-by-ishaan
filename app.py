import datetime
import streamlit as st
from copy import deepcopy
from fake_useragent import UserAgent
import pandas as pd

from cowinapi_by_ishaan import FetchData
cowin = FetchData()

st.set_page_config(layout='wide', initial_sidebar_state='collapsed',page_icon="https://www.cowin.gov.in/favicon.ico", page_title="Cowin Vaccination Availability")

@st.cache(allow_output_mutation=True, suppress_st_warning=True)
def load_mapping():
    df = pd.read_csv("file1.csv")
    return df

def filter_column(df, col, value):
    df_temp = deepcopy(df.loc[df[col] == value, :])
    return df_temp

def filter_capacity(df, col, value):
    df_temp = deepcopy(df.loc[df[col] > value, :])
    return df_temp

mapping_df = load_mapping()
mapping_dict = pd.Series(mapping_df["District Id"].values, index = mapping_df["District Name"].values).to_dict()

final_mapping = {
    'date':'Date',
    'min_age_limit':'Minimum Age Limit',
    'available_capacity':'Available Capacity',
    'vaccine':'Vaccine',
    'pincode':'Pincode',
    'name':'Hospital Name',
    'state_name':'State',
    'district_name':'District',
    'block_name':'Block Name',
    'fee_type':'Fees'
}

st.title('Cowin Vaccination Slot Availability')
st.warning('The Cowin APIs sometimes may not return response, hence you may not see an output. Please try after sometime')
st.info("Book Slot From Here [link](https://selfregistration.cowin.gov.in/)")

unique_districts = list(mapping_df["District Name"].unique())

left_column_1, right_column_1 = st.columns(2)
with left_column_1:
    numdays = st.slider('Select Date Range', 0, 20, 7)

with right_column_1:
    district_input = st.selectbox('Select District',[""]+unique_districts,index=1)

district_id = mapping_dict[district_input]
base = datetime.datetime.today()
date_list = [base + datetime.timedelta(days=x) for x in range(numdays)]
date_str = [x.strftime("%d-%m-%Y") for x in date_list]

temp_user_agent = UserAgent()
browser_header = {'User-Agent': temp_user_agent.random}

ans_df = cowin.get_centers_by_districtId(district_id,numdays=numdays)[["date", "available_capacity", "vaccine", "min_age_limit", "pincode", "name", "state_name", "district_name", "block_name", "fee_type"]]

if (ans_df is not None) and (len(ans_df)):
    ans_df.drop_duplicates(inplace=True)
    ans_df.rename(columns=final_mapping, inplace=True)

    left_column_2, center_column_2, right_column_2, right_column_2a,  right_column_2b = st.columns(5)
    with left_column_2:
        final_pin = list(set(list(ans_df["Pincode"].values)))
        pin_input = st.selectbox('Select Pincode', ["All"] + final_pin)
        if pin_input != "All":
            ans_df = filter_column(ans_df, "Pincode", pin_input)    

    with center_column_2:
        valid_age = [18, 45]
        age_inp = st.selectbox('Select Minimum Age', ["All"] + valid_age)
        if age_inp != "All":
            ans_df = filter_column(ans_df, "Minimum Age Limit", age_inp)

    with right_column_2:      
        valid_capacity = ["Available"]
        cap_inp = st.selectbox('Select Availablilty', ["All"] + valid_capacity)
        if cap_inp != "All":
            ans_df = filter_capacity(ans_df, "Available Capacity", 0)

    with right_column_2a:
        valid_payments = ["Free", "Paid"]
        pay_inp = st.selectbox('Select Free or Paid', ["All"] + valid_payments)
        if pay_inp != "All":
            ans_df = filter_column(ans_df, "Fees", pay_inp)

    with right_column_2b:
        valid_vaccines = ["COVISHIELD", "COVAXIN","SPUTNIK V"]
        vaccine_inp = st.selectbox('Select Vaccine', ["All"] + valid_vaccines)
        if vaccine_inp != "All":
            ans_df = filter_column(ans_df, "Vaccine", vaccine_inp) 

    table = deepcopy(ans_df)
    table.reset_index(inplace=True, drop=True)
    st.table(table)
else:
    st.error("Unable to fetch data. Please try after sometime")

footer="""
    <style>footer{visibility: hidden;}</style>
    <div class='footer'>
        <p style="text-align:center;"><em>Developed By Ishaan Gupta</em></p>
    </div>"""
st.markdown(footer, unsafe_allow_html=True)