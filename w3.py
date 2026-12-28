
from collections import Counter
from math import sqrt
import re


# Convert text into lowercase word-frequency vectors
def vector(text):
    return Counter(re.findall(r"[a-z0-9]+", text.lower()))


# Calculate cosine similarity safely
def cosine(a, b):
    dot = sum(value * b.get(key, 0) for key, value in a.items())

    norm_a = sqrt(sum(x * x for x in a.values()))
    norm_b = sqrt(sum(x * x for x in b.values()))

    if norm_a == 0 or norm_b == 0:
        return 0.0

    return dot / (norm_a * norm_b)


# Local document search index
class LocalIndex:

    def __init__(self):
        self.records = {}

    # Add a new record or update an existing record
    def upsert(self, record_id, title, category, date, description):

        # Include record ID so course-code searches work
        searchable_text = (
            record_id + " " + title + " " + category + " " + description
        )

        self.records[record_id] = {
            "title": title,
            "category": category,
            "date": date,
            "description": description,
            "vector": vector(searchable_text)
        }

    # Delete a record
    def delete(self, record_id):
        self.records.pop(record_id, None)

    # Search and return the top results
    def search(self, query, k=3):

        query_vector = vector(query)

        if not query_vector:
            return []

        results = []

        for record_id, record in self.records.items():

            score = cosine(query_vector, record["vector"])

            if score > 0:
                results.append((score, record_id, record))

        results.sort(key=lambda item: (-item[0], item[1]))

        return results[:k]


# Add eight fictional workshops
def add_workshops(index):

    workshops = [
        ("W01", "Python Basics", "Programming", "2027-01-10",
         "Learn Python programming variables loops and functions."),

        ("W02", "Data Science Introduction", "Analytics", "2027-01-15",
         "Learn data analysis statistics and data visualization."),

        ("W03", "Machine Learning Fundamentals", "AI", "2027-01-20",
         "Introduction to machine learning algorithms and prediction."),

        ("W04", "Web Development", "Technology", "2027-01-25",
         "Learn HTML CSS JavaScript and website development."),

        ("W05", "Cloud Computing", "Cloud", "2027-02-01",
         "Learn cloud infrastructure storage and deployment."),

        ("W06", "Cyber Security", "Security", "2027-02-05",
         "Learn network security passwords and cyber threat protection."),

        ("W07", "Generative AI Workshop", "AI", "2027-02-10",
         "Explore large language models prompt engineering and AI assistants."),

        ("W08", "SQL Database Course", "Database", "2027-02-15",
         "Learn SQL queries tables database design and data retrieval.")
    ]

    for workshop in workshops:
        index.upsert(*workshop)


# Display search results
def display_results(index, query):

    print("\nQuery:", query)
    print("-" * 65)

    results = index.search(query, k=3)

    if not results:
        print("No relevant results found.")
        return

    for score, record_id, record in results:

        print(
            f"ID: {record_id} | "
            f"Score: {score:.4f} | "
            f"Title: {record['title']}"
        )


# Main program
if __name__ == "__main__":

    index = LocalIndex()

    print("SEMANTIC DOCUMENT SEARCH ENGINE")
    print("=" * 65)

    add_workshops(index)

    print("\nTotal workshops:", len(index.records))

    # Six required search tests
    queries = [
        "Python programming loops",
        "Python coding basics",
        "machne learning algorithms",
        "completely unrelated football topic",
        "W08",
        "cloud infrastructure storage"
    ]

    print("\nINITIAL SEARCH TESTS")

    for query in queries:
        display_results(index, query)

    # Update test
    print("\nUPDATE TEST")
    index.upsert(
        "W01",
        "Advanced Python",
        "Programming",
        "2027-03-01",
        "Advanced Python coding functions classes and projects."
    )

    print("Updated W01:", index.records["W01"]["title"])
    display_results(index, "Advanced Python")

    # Delete test
    print("\nDELETE TEST")

    index.delete("W08")

    print("Records after deletion:", len(index.records))

    deleted_results = index.search("W08", k=8)

    found = any(
        record_id == "W08"
        for _, record_id, _ in deleted_results
    )

    print("W08 still exists:", found)

    assert not found

    # Zero-vector test
    print("\nZERO VECTOR TEST")

    empty_score = cosine(vector(""), vector("Python"))

    print("Empty query score:", empty_score)

    assert empty_score == 0.0

    print("\nALL BASELINE TESTS COMPLETED")
