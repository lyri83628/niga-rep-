import streamlit as st

st.set_page_config(page_title='мой супер преложение')
st.title('не добро пожаловать')

tab1, tab2 = st.tabs(['про меня', 'мой инструмент'])

with tab1:
    st.header('ИФТОР')

    col1,col2 = st.columns([1,2])

with col1:
    st.image('https://images.hiwaifu.com/uploads/Api/robot_avatar/202608/dcf7cc5e62d729b1062d30935008aed2.webp',
                                            width=200)
with col2:
    st.subheader('дарова я илюзианист в доте2 прыкынь')
    st.write('я учусь в академии IT STEP SCHOOL')

    st.markdown('мои интересы')
    st.write('розраб игор |игрок на илюзионистов |програмист')

    with st.container():
        st.info('контакты')
        st.markdown('STEAM : [my profil] lyric_jet1')
        st.markdown('troha : [my profil] lyric_jet1')

with tab2:
    st.header('calllculator')
    st.write('norm ves???')

    col_input, col_result = st.columns(2)

    with col_input:
        weight = st.number_input('Enter ves:', min_value=10.0, max_value=250.0, value=50.0, step=0.5)
        height = st.number_input('Enter rost', min_value=50.0, max_value=250.0, value=150.0, step=1.0)

        with col_result:
            height_m = height/100
            bmi = weight / (height_m**2)

            st.subheader('Result:')
            st.metric(label="IMT", value=f'{bmi:.1f}')

            if bmi<18.5:
                st.warning("вася вес мало")

            elif 18.5 <= bmi <25.0:
                st.success("вася ну +-")
            else:
                st.error("жирный короч")

                st.write("у автора вспотело пузо 5/12/26 17:16")