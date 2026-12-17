
def remove_duplicates_fast(records):
    """
    Remove duplicate student records using a set.
    Keeps the first occurrence of each student ID.
    """

    unique_records = []
    seen_ids = set()

    for record in records:

        student_id = record["student_id"]

        # Check whether the ID has already been seen
        if student_id not in seen_ids:

            unique_records.append(record)
            seen_ids.add(student_id)

    return unique_records


# Sample student records
if __name__ == "__main__":

    students = [
        {"student_id": 101, "name": "Rahul"},
        {"student_id": 102, "name": "Priya"},
        {"student_id": 101, "name": "Rahul"},
        {"student_id": 103, "name": "Amit"},
        {"student_id": 102, "name": "Priya"}
    ]

    result = remove_duplicates_fast(students)

    print("Original Student Records:")
    print(students)

    print("\nRecords After Removing Duplicates:")
    print(result)
