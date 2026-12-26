import streamlit as st
import pickle

books = pickle.load(open('books.pkl','rb'))
images = pickle.load(open('image.pkl','rb'))
similarity = pickle.load(open('similarity.pkl','rb'))
books_names = books.title

st.title("Similar Books Recommender System")
book_input = st.selectbox('Pick a Book :',placeholder="Enter your Book",options=books_names)

def books_recomender(book_input):
    book_index = books[books['title'] == book_input].index[0]
    distances = similarity[book_index]
    result = sorted(list(enumerate(distances)),reverse = True ,key = lambda x:x[1])[1:11]
    
    for i in result:
        st.write(books['title'].iloc[i[0]])

if st.button(label="Submit",type='primary'):
    books_recomender(book_input)