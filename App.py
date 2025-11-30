import streamlit as st
import pickle
import pandas as pd
import requests


# Corrected fetch_poster function
def fetch_poster(movie_id):
    # Corrected API URL formatting
    url = 'https://api.themoviedb.org/3/movie/{}?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US'.format(
        movie_id)
    response = requests.get(url)
    data = response.json()

    # Handle cases where poster_path might be missing
    if 'poster_path' in data and data['poster_path']:
        return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
    else:
        # Return a placeholder or a default image path
        return "https://via.placeholder.com/500x750.png?text=Poster+Unavailable"


# Corrected recommend function
def recommend(movie):
    # Using .index[0] is safe because 'movie' is guaranteed to be in the list
    movie_index = movies[movies['title'] == movie].index[0]
    distances = similarity[movie_index]
    # Get top 5 recommendations (excluding itself)
    movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []
    for i in movies_list:
        # FIX: Changed 'movie_id' to 'id' to resolve the KeyError
        # If 'id' still doesn't work, try 'tmdb_id'
        try:
            movie_id = movies.iloc[i[0]]['id']
        except KeyError:
            # Fallback if 'id' is not the correct column name
            try:
                movie_id = movies.iloc[i[0]]['tmdb_id']
            except KeyError:
                st.error("Fatal Error: Could not find movie ID column. Try checking your 'movie_dict.pkl' file.")
                return [], []

        recommended_movies.append(movies.iloc[i[0]].title)
        # Fetch poster from API
        recommended_movies_posters.append(fetch_poster(movie_id))

    return recommended_movies, recommended_movies_posters


# --- Streamlit Application ---

# Load data
try:
    movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
    movies = pd.DataFrame(movies_dict)
    similarity = pickle.load(open('similarity.pkl', 'rb'))
except FileNotFoundError:
    st.error(
        "Error: 'movie_dict.pkl' or 'similarity.pkl' not found. Please ensure these files are in the same directory.")
    st.stop()

st.title('🎬 Movie Recommender System')

# Updated prompt for better clarity
selected_movie_name = st.selectbox(
    'Which movie would you like recommendations for?',
    movies['title'].values)

if st.button('Recommend'):
    names, posters = recommend(selected_movie_name)

    if names:  # Only proceed if recommendations were found
        # Use st.columns instead of the deprecated st.beta_columns
        col1, col2, col3, col4, col5 = st.columns(5)

        with col1:
            st.subheader(names[0])
            st.image(posters[0])
        with col2:
            st.subheader(names[1])  # Corrected index from [2] to [1]
            st.image(posters[1])
        with col3:
            st.subheader(names[2])  # Corrected index from [3] to [2]
            st.image(posters[2])
        with col4:
            st.subheader(names[3])  # Corrected index from [4] to [3]
            st.image(posters[3])
        with col5:
            st.subheader(names[4])  # Corrected index from [5] to [4]
            st.image(posters[4])
















# import streamlit as st
# import pickle
# import pandas as pd
# import requests
#
# def fetch_poster(movie_id):
#     response = requests.get('https://api.themoviedb.org/3/movie/{}1363?api_key=8265bd1679663a7ea12ac168da84d2e8&language=en-US').format(movie_id)
#     data = response.json()
#     print(data)
#     return "https://image.tmdb.org/t/p/w500/" + data['poster_path']
#
# def recommend(movie):
#     movie_index = movies[movies['title'] == movie].index[0]
#     distances = similarity[movie_index]
#     movies_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]
#
#     recommended_movies = []
#     recommended_movies_posters = []
#     for i in movies_list:
#         movie_id = movies.iloc[i[0]].['movie_id']
#
#         recommended_movies.append(movies.iloc[i[0]].title)
#         # Fetch poster from API
#         recommended_movies_posters.append(fetch_poster(movie_id))
#     return recommended_movies, recommended_movies_posters
#
# movies_dict = pickle.load(open('movie_dict.pkl', 'rb'))
# movies = pd.DataFrame(movies_dict)
#
# similarity = pickle.load(open('similarity.pkl','rb'))
#
# st.title('Movie Recommender System')
#
# selected_movie_name = st.selectbox(
# 'How would you like to be contacted?',
# movies['title'].values)
#
# if st.button('Recommend'):
#     names, posters = recommend(selected_movie_name)
#
#     col1, col2, col3, col4, col5 = st.beta_columns(5)
#     with col1:
#         st.header(names[0])
#         st.image(posters[0])
#     with col2:
#         st.header(names[2])
#         st.image(posters[2])
#     with col3:
#         st.header(names[3])
#         st.image(posters[3])
#     with col4:
#         st.header(names[4])
#         st.image(posters[4])
#     with col5:
#         st.header(names[5])
#         st.image(posters[5])
#     # for i in recommendations:
#     #     st.write(i)


