import datetime
import streamlit as st
from copy import deepcopy
from fake_useragent import UserAgent
import pandas as pd

from cowinapi_by_ishaan import FetchData
cowin = FetchData()

print(cowin.get_districts_dict())