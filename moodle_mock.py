courses = [
    {
        "id": 1,
        "name": "Application Project",
        "assignments": [
            {
                "title": "Project Submission",
                "due_date": "2026-04-20"
            }
        ],
        "announcements": [
            "Project proposal deadline is next week"
        ]
    },
    {
        "id": 2,
        "name": "Application Project 1",
        "assignments": [
            {
                "title": "Pitch Submission",
                "due_date": "2026-04-25"
            }
        ],
        "announcements": [
            "Pitch presentation schedule released"
        ]
    },
    {
        "id": 3,
        "name": "Social Media Analytics",
        "assignments": [
            {
                "title": "Data Analysis Report",
                "due_date": "2026-04-30"
            }
        ],
        "announcements": [
            "Welcome to Social Media Analytics course"
        ]
    }
]

def get_courses():
    return [{"id": c["id"], "name": c["name"]} for c in courses]

def get_assignments():
    result = []
    for course in courses:
        for assignment in course["assignments"]:
            result.append({
                "course": course["name"],
                "title": assignment["title"],
                "due_date": assignment["due_date"]
            })
    return result

def get_announcements():
    result = []
    for course in courses:
        for announcement in course["announcements"]:
            result.append({
                "course": course["name"],
                "message": announcement
            })
    return result

def main():
    print("Moodle Prototype")
    print("Commands:")
    print("- show courses")
    print("- show assignments")
    print("- show announcements")
    print("- exit")

    while True:
        command = input("\nEnter command: ").strip().lower()

        if command == "show courses":
            print("\nCourses:")
            for course in get_courses():
                print(f"- {course['id']}: {course['name']}")

        elif command == "show assignments":
            print("\nAssignments:")
            for assignment in get_assignments():
                print(f"- {assignment['course']} | {assignment['title']} | Due: {assignment['due_date']}")

        elif command == "show announcements":
            print("\nAnnouncements:")
            for ann in get_announcements():
                print(f"- {ann['course']} | {ann['message']}")

        elif command == "exit":
            print("Exiting prototype.")
            break

        else:
            print("Unknown command. Try again.")

if __name__ == "__main__":
    main()
