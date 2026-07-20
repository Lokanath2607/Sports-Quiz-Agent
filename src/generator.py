import random
import json
import chromadb


def get_all_sports():

    data = load_sports_data()

    sports = []

    for question in data:

        if question["sport"] not in sports:

            sports.append(

                question["sport"]

            )

    return sports


def load_sports_data():

    with open(

            "data/sports_facts.json",
            "r",
            encoding="utf-8"

            ) as file:

        data = json.load(file)

    return data


def get_sport_questions(sport_name):

    data = load_sports_data()

    filtered_questions = [

        question

        for question in data

        if question["sport"].lower()
        == sport_name.lower()

    ]

    return filtered_questions


def get_difficulty_questions(

        sport_name,
        difficulty

        ):

    questions = get_sport_questions(

                    sport_name

                )

    filtered_questions = [

        question

        for question in questions

        if question["difficulty"].lower()
        == difficulty.lower()

    ]

    return filtered_questions


def generate_fill_blank(question):

    return (

        "Fill in the Blank\n\n"

        +

        question["fact"].replace(

            question["answer"],

            "________"

        )

    )


def generate_true_false(question):

    return (

        f"TRUE or FALSE\n\n"

        f"{question['fact']}"

    )


def generate_mcq(question):

    generated_question = (

        "MCQ\n\n"

        +

        question["question"]

    )

    return generated_question


def generate_question_template(question):

    templates = [

        generate_fill_blank,
        generate_true_false,
        generate_mcq

    ]

    selected_template = random.choice(

                            templates

                        )

    return selected_template(

                question

            )


def generate_options(question):

    data = load_sports_data()

    correct_answer = question["answer"]

    sport_name = question["sport"]

    sport_answers = []


    for item in data:

        if item["sport"] == sport_name:

            if item["answer"] not in sport_answers:

                sport_answers.append(

                    item["answer"]

                )


    if correct_answer not in sport_answers:

        sport_answers.append(

            correct_answer

        )


    if len(sport_answers) < 4:

        return sport_answers


    wrong_answers = [

            answer

            for answer in sport_answers

            if answer != correct_answer

        ]


    selected_wrong_answers = random.sample(

                wrong_answers,

                3

            )


    options = [

            correct_answer

        ] + selected_wrong_answers


    random.shuffle(

            options

        )


    return options


def retrieve_questions_from_chromadb(

            sport_name,

            number_of_questions=5

            ):

    client = chromadb.PersistentClient(

                path="chroma_db"

            )

    collection = client.get_or_create_collection(

                    name="sports_quiz"

                )

    results = collection.query(

                query_texts=[

                    sport_name

                ],

                n_results=number_of_questions

            )

    return results


def generate_quiz(

        sport_name,

        difficulty,

        number_of_questions=10

        ):

    questions = get_difficulty_questions(

                    sport_name,

                    difficulty

                )

    if len(questions) == 0:

        return []

    if len(questions) < number_of_questions:

        return questions

    return random.sample(

                questions,

                number_of_questions

            )


if __name__ == "__main__":

    quiz = generate_quiz(

                "Cricket",

                "Easy",

                2

            )

    for index, question in enumerate(

                quiz,

                start=1

            ):

        generated_question = (

                generate_question_template(

                    question

                )

            )

        print()

        print("=" * 60)

        print()

        print(f"Question {index}")

        print("-" * 15)

        print()

        print(generated_question)

        if "MCQ" in generated_question:

            print()

            options = generate_options(

                            question

                        )

            for option_index, option in enumerate(

                                options

                            ):

                print(

                    f"{chr(65 + option_index)}) {option}"

                )

        print()

        print("-" * 60)

        print()

        if "TRUE or FALSE" in generated_question:

            print("Correct Answer\n")

            print("TRUE")

        else:

            print("Correct Answer\n")

            print(question["answer"])

        print()

        print("-" * 60)

        print()

        print("Explanation\n")

        print(question["explanation"])

        print()

        print("=" * 60)

        print()

    print()

    print("=" * 60)

    print()

    print("Testing ChromaDB Retrieval")

    print()

    results = retrieve_questions_from_chromadb(

                "Cricket",

                2

            )

    for document in results["documents"][0]:

        print(document)

        print()

    print("=" * 60)