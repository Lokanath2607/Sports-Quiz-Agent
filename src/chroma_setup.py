import chromadb
import json


client = chromadb.PersistentClient(

            path="chroma_db"

        )

collection = client.get_or_create_collection(
                name="sports_quiz"
            )


with open(
        "data/sports_facts.json",
        "r",
        encoding="utf-8"
        ) as file:

    sports_data = json.load(file)


for index, question in enumerate(
                    sports_data,
                    start=1
                    ):

    document = f"""

    Sport : {question["sport"]}

    Fact : {question["fact"]}

    Answer : {question["answer"]}

    Difficulty : {question["difficulty"]}

    Explanation : {question["explanation"]}

    """

    collection.add(

        documents=[document],

        ids=[f"question_{index}"]

    )


print()

print("Total Questions Stored :",
      len(sports_data))

print()

print("Successfully Stored In ChromaDB.")

print()

results = collection.query(

            query_texts=[

                "Cricket"

            ],

            n_results=2

        )


print("Retrieved Results")

print()

for document in results["documents"][0]:

    print(document)

    print()