import streamlit as st

from src.generator import generate_quiz
from src.generator import generate_question_template
from src.generator import generate_options
from src.generator import get_all_sports

if "quiz_submitted" not in st.session_state:

    st.session_state.quiz_submitted=False


if "score" not in st.session_state:

    st.session_state.score=0


if "quiz_started" not in st.session_state:

    st.session_state.quiz_started = False


if "quiz" not in st.session_state:

    st.session_state.quiz = []

if "question_templates" not in st.session_state:

    st.session_state.question_templates=[]


if "question_options" not in st.session_state:

    st.session_state.question_options=[]


st.set_page_config(

        page_title="Sports Quiz Agent",

        page_icon="🏆",

        layout="wide"

)


st.title("🏆 Sports Quiz Agent")




sport = st.selectbox(

            "Select Sport",

           get_all_sports()
        )


difficulty = st.selectbox(

                "Select Difficulty",

                [

                    "Easy",

                    "Medium",

                    "Hard"

                ]

            )


number_of_questions = st.slider(

                        "Number of Questions",

                        1,

                        5,

                        2

                    )


start_button = st.button(

                    "Start Quiz"

                )


if start_button:

    st.session_state.quiz_started = True

    st.session_state.quiz = generate_quiz(

            sport,
            difficulty,
            number_of_questions

        )

    st.session_state.question_templates = []

    st.session_state.question_options = []


    for question in st.session_state.quiz:

        generated_question = generate_question_template(

                question

            )

        st.session_state.question_templates.append(

                generated_question

            )


        if "MCQ" in generated_question:

            options = generate_options(

                    question

                )

            st.session_state.question_options.append(

                    options

                )

        else:

            st.session_state.question_options.append(

                    []

                )

if (

    st.session_state.quiz_started

    and

    len(st.session_state.quiz) > 0

    ):

    quiz = st.session_state.quiz


    for index, question in enumerate(

                quiz,

                start=1

            ):


        generated_question = (

                st.session_state.question_templates[

                        index-1

                    ]

                )


        st.subheader(

                f"Question {index}"

            )


        st.write(

                generated_question

            )


        

        if "MCQ" in generated_question:
            


            options = (

                    st.session_state.question_options[

                            index-1

                        ]

                    )


            st.radio(

                    "Choose your answer",

                    options,

                    index=None,

                    key=f"mcq_{index}"

                )


        elif "TRUE or FALSE" in generated_question:
            


            st.radio(

                    "Choose TRUE or FALSE",

                    [

                        "TRUE",
                        "FALSE"

                    ],

                    index=None,

                    key=f"tf_{index}"

                )


        else:



            st.text_input(

                    "Enter your answer",

                    key=f"blank_{index}"

                )


        st.divider()

submit_button = st.button("Submit Quiz")

if submit_button:

    score=0

    total_questions=len(

        st.session_state.quiz

    )


    for index,question in enumerate(

        st.session_state.quiz,

        start=1

        ):


        generated_question=(

                st.session_state.question_templates[

                index-1

                ]

        )


        correct_answer=(

                question["answer"]

                .strip()

                .lower()

        )


        if "MCQ" in generated_question:
                
            user_answer=(

                st.session_state.get(

                  f"mcq_{index}",

                  ""

                )

            )


            if(

                user_answer

                and

                user_answer.strip().lower()==correct_answer

                ):

                score+=1


        elif "TRUE or FALSE" in generated_question:
                
            user_answer=(

                     st.session_state.get(

                    f"tf_{index}",

                    ""

                     )

                )


            if user_answer=="TRUE":

                score+=1

        else:
                
            user_answer=(

                st.session_state.get(

                    f"blank_{index}",

                    ""

                    )

                    .strip()

                    .lower()

            )


            if user_answer==correct_answer:

                score+=1

    st.session_state.score=score

    st.session_state.quiz_submitted=True

if st.session_state.quiz_submitted:
                
    score=st.session_state.score


    total_questions=len(

        st.session_state.quiz

        )
 

    percentage=(

            score/total_questions

        )*100

    st.success(

            f"Your Score : {score}/{total_questions}"

    )


    st.info(

        f"Percentage : {percentage:.0f}%"

    )

    if percentage>=80:

        st.success(

            "Performance : Excellent Quiz Master"

            )


    elif percentage>=60:

        st.success(

                "Performance : Great Performance"

        )


    elif percentage>=40:

        st.warning(

            "Performance : Good Attempt"

        )


    else:

        st.error(

            "Performance : Keep Practicing"

        ) 
                 

        st.subheader(

                "Correct Answers"

            )


        for index,question in enumerate(

            st.session_state.quiz,

            start=1

            ):


            st.write(

                f"Question {index}"

             )


            st.write(

                f"Correct Answer : {question['answer']}"

             )


            st.write(

                f"Explanation : {question['explanation']}"

              )


            st.divider()


if st.button("Play Again"):

    st.session_state.quiz_started=False

    st.session_state.quiz=[]

    st.session_state.question_templates=[]

    st.session_state.question_options=[]

    st.session_state.quiz_submitted=False

    st.session_state.score=0

    st.rerun()