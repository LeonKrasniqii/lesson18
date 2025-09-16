import pandas as pd
import streamlit as st
import plotly.express as px
# df = pd.DataFrame ({
#     'Name':['Qamil','Jon','And'],
#     'Age':[18,17,15],
#     'City':['Prishtina','Gjakova','Podujeva']
# })

# st.write(df)
books_df = pd.read_csv('file.csv')
st.title("This is a csv file title")
st.write("This has world books stored in .")
st.subheader("50 Books")
total_books = books_df.shape[0]
uniqe_title = books_df['Name'].unique()
average_rating = books_df['Rating'].mean()
average_price = books_df['Price'].mean()

col1,col2,col3,col4 = st.columns(4)
col1.metric('Total book 1',total_books)
col2.metric('Name',uniqe_title)
col3.metric('Total book',average_rating)
col4.metric('Total book 4',average_price)

