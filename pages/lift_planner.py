import streamlit as st

def lift_planner():
    st.title("Split")
    st.write("This will be the place to log your split, and track number of sets per week each muscle is getting")

    exercise_options = ["Incline DB Press", "Standard Curl", "Pullups", "Leg Press"]

    if "exercises" not in st.session_state:
        st.session_state.exercises = []

    exercise = st.selectbox(
        "Exercise",
        exercise_options
    )

    sets = st.number_input(
        "Sets",
        min_value=1,
        max_value=10,
        value=3
    )

    if st.button("Add Exercise"):
        st.session_state.exercises.append({"exercise": exercise, "sets": sets, "editing": False})

    st.subheader("Current Split")
    for i, item in enumerate(st.session_state.exercises):

        if item["editing"] == True:
            current_index = exercise_options.index(item["exercise"])
            new_exercise = st.selectbox(
                "Exercise",
                exercise_options,
                index=current_index,
                key=f"exercise_edit{i}"
            )

            new_sets = st.number_input(
                "Sets",
                min_value=1,
                max_value=10,
                value=item["sets"],
                key=f"sets_edit_{i}"
            )

            new_sets = st.number_input(
                "Sets",
                min_value=1,
                max_value=10,
                value=item["sets"],
                key=f"sets_edit_{i}"
            )

        else:
            col1, col2, col3 = st.columns([4, 1, 1])
            with col1:
                st.write(f"{item['exercise']} - {item['sets']} sets")
            with col2:
                if st.button("Edit", key=f"edit_{i}"):
                    item["editing"] = True
                    st.rerun()
            with col3:
                if st.button("Delete", key=f"delete_{i}"):
                    st.session_state.exercises.pop(i)
                    st.rerun()