import numpy as np 
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns
import warnings
warnings.filterwarnings('ignore')

from sklearn.preprocessing import LabelEncoder
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn import metrics
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.metrics import accuracy_score, confusion_matrix

def calculate_so2_si(so2):
    si = 0
    if so2 <= 40:
        si = so2 * (50 / 40)
    elif so2 <= 80:
        si = 50 + (so2 - 40) * (50 / 40)
    elif so2 <= 380:
        si = 100 + (so2 - 80) * (100 / 300)
    elif so2 <= 800:
        si = 200 + (so2 - 380) * (100 / 420)
    elif so2 <= 1600:
        si = 300 + (so2 - 800) * (100 / 800)
    else:
        si = 400 + (so2 - 1600) * (100 / 800)
    return si

def calculate_no2_ni(no2):
    ni = 0
    if no2 <= 40:
        ni = no2 * (50 / 40)
    elif no2 <= 80:
        ni = 50 + (no2 - 40) * (50 / 40)
    elif no2 <= 180:
        ni = 100 + (no2 - 80) * (100 / 100)
    elif no2 <= 280:
        ni = 200 + (no2 - 180) * (100 / 100)
    elif no2 <= 400:
        ni = 300 + (no2 - 280) * (100 / 120)
    else:
        ni = 400 + (no2 - 400) * (100 / 120)
    return ni

def calculate_rspm_rspmi(rspm):
    rspmi = 0
    if rspm <= 30:
        rspmi = rspm * (50 / 30)
    elif rspm <= 60:
        rspmi = 50 + (rspm - 30) * (50 / 30)
    elif rspm <= 90:
        rspmi = 100 + (rspm - 60) * (100 / 30)
    elif rspm <= 120:
        rspmi = 200 + (rspm - 90) * (100 / 30)
    elif rspm <= 250:
        rspmi = 300 + (rspm - 120) * (100 / 130)
    else:
        rspmi = 400 + (rspm - 250) * (100 / 130)
    return rspmi

def calculate_spm_spmi(spm):
    spmi = 0
    if spm <= 50:
        spmi = spm * (50 / 50)
    elif spm <= 100:
        spmi = 50 + (spm - 50) * (50 /50)
    elif spm <= 250:
        spmi = 100 + (spm - 100) * (100 / 150)
    elif spm <= 350:
        spmi = 200 + (spm - 250) * (100 / 100)
    elif spm <= 430:
        spmi = 300 + (spm - 350) * (100 / 80)
    else:
        spmi = 400 + (spm - 430) * (100 / 430)
    return spmi

def calculate_aqi(si, ni, rspmi, spmi):
    aqi = 0
    if(si > ni and si > rspmi and si > spmi):
        aqi = si
    if(ni > si and ni > rspmi and ni > spmi):
        aqi = ni
    if(rspmi > si and rspmi > ni and rspmi > spmi):
        aqi = rspmi
    if(spmi > si and spmi > ni and spmi > rspmi):
        aqi = spmi
    return aqi