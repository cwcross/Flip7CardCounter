from CardCounter import CardCounter
import streamlit as st

if "counter" not in st.session_state:
    st.session_state.counter = CardCounter()
counter = st.session_state.counter
def app_cycle():
    st.title("Flip7 Probability Tracker")
    st.write("Track the probabilities of drawing each card in Flip7.")
    st.button("Shuffle Deck", on_click=counter.shuffle)
    st.button("Undo", on_click=counter.undo)
    st.write("Current Probabilities:")
    col1, col2, col3 = st.columns(3)
    for i, (card, prob) in enumerate(counter.probs.items()):
        with col1 if i % 3 == 0 else col2 if i % 3 == 1 else col3:
            st.button(f"{card}: {prob*100:.1f}%", on_click=counter.play_card, args=(card,))
app_cycle()