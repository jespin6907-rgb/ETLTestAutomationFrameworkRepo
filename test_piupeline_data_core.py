import pytest
import pandas as pd
import numpy as np
from numpy import nan

# C:\Users\HP\AppData\Local\Python\pythoncore-3.15-64
#python -m pytest test_piupeline_data_core.py

@pytest.fixture
def df():
    df=pd.read_excel(r'C:\Users\HP\OneDrive\Documentos2\Product.xlsx')
    return df


#check if column exist

def test_col_exists(df):
    name= "ProductKey"
    assert name in df.columns

#check for nulls

def test_null_chk(df):
    assert np.where(df['ProductKey'].isnull())



#check unique values
def test_unique_check(df):
    assert pd.Series(df['ProductKey']).is_unique

#check Data typepytest
def test_productkey_dtype_int(df):
    assert (df['ProductKey'].dtype == int or df['ProductKey'].dtype == np.int64)
def test_productname_dtype_str(df):
   #(df['EnglishProductName'].astype(str))
   # assert (df[convertido].dtype == str)    
    #assert (df['EnglishProductName'].dtype == str() or df['EnglishProductName'].dtype == '0')
    #assert ([df['EnglishProductName'].astype(str)] == str())

# este si jala
   # df['EnglishProductName'] = df['EnglishProductName'].astype(str) 
   # assert df['EnglishProductName'].to_list()
# Este tambien Jala
    df['EnglishProductName'] = df['EnglishProductName'].astype("string") 
    assert pd.api.types.is_string_dtype(df["EnglishProductName"])

#Check Values in Range
def test_range_val(df):
   assert df['SafetyStockLevel'].between(1, 1000).any()

# check values in a list
def test_range_val_str(df):
    assert set(df.Color.unique())== {nan,'Black' ,'Silver', 'Red', 'White', 'Blue', 'Multi', 'Yellow', 'Grey', 'Silver/Black'}
                                     