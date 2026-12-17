
def remove_duplicates_slow(records):
    """
    Remove duplicate student records using a nested loop.
    Keeps the first occurrence of each student ID.
    """

    unique_records = []

    for record in records:
        duplicate_found = False

        # Check the current record against existing records
        for existing_record in unique_records:

            if existing_record["student_id"] == record["student_id"]:
                duplicate_found = True
                break

        # Add the record only if it is not a duplicate
        if not duplicate_found:
            unique_records.append(record)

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

    result = remove_duplicates_slow(students)

    print("Original Student Records:")
    print(students)

    print("\nRecords After Removing Duplicates:")
    print(result)
