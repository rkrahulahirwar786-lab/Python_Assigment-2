# gradebook.py
# Author: [Your Name]
# Date: [Insert Date]
# Title: GradeBook Analyzer CLI

import csv
import statistics

def print_menu():
    print("\nWelcome to GradeBook Analyzer")
    print("1. Enter marks manually")
    print("2. Load marks from CSV")
    print("3. Exit")

def manual_input():
    marks = {}
    n = int(input("Enter number of students: "))
    for _ in range(n):
        name = input("Enter student name: ")
        score = float(input(f"Enter marks for {name}: "))
        marks[name] = score
    return marks

def load_csv(filename):
    marks = {}
    try:
        with open(filename, newline='') as csvfile:
            reader = csv.reader(csvfile)
            next(reader)  # Skip header
            for row in reader:
                name, score = row
                marks[name] = float(score)
    except Exception as e:
        print(f"Error reading file: {e}")
    return marks

def calculate_average(marks_dict):
    return sum(marks_dict.values()) / len(marks_dict)

def calculate_median(marks_dict):
    return statistics.median(marks_dict.values())

def find_max_score(marks_dict):
    return max(marks_dict.values())

def find_min_score(marks_dict):
    return min(marks_dict.values())

def assign_grades(marks_dict):
    grades = {}
    for name, score in marks_dict.items():
        if score >= 90:
            grades[name] = 'A'
        elif score >= 80:
            grades[name] = 'B'
        elif score >= 70:
            grades[name] = 'C'
        elif score >= 60:
            grades[name] = 'D'
        else:
            grades[name] = 'F'
    return grades

def grade_distribution(grades):
    dist = {'A': 0, 'B': 0, 'C': 0, 'D': 0, 'F': 0}
    for grade in grades.values():
        dist[grade] += 1
    return dist

def pass_fail_lists(marks_dict):
    passed = [name for name, score in marks_dict.items() if score >= 40]
    failed = [name for name, score in marks_dict.items() if score < 40]
    return passed, failed

def print_results_table(marks_dict, grades):
    print("\n{:<15} {:<10} {:<6}".format("Name", "Marks", "Grade"))
    print("-" * 32)
    for name in marks_dict:
        print(f"{name:<15} {marks_dict[name]:<10} {grades[name]:<6}")

def main():
    while True:
        print_menu()
        choice = input("Choose an option: ")
        if choice == '1':
            marks = manual_input()
        elif choice == '2':
            filename = input("Enter CSV filename (with .csv): ")
            marks = load_csv(filename)
        elif choice == '3':
            print("Exiting program.")
            break
        else:
            print("Invalid choice. Try again.")
            continue

        if not marks:
            print("No data to analyze.")
            continue

        avg = calculate_average(marks)
        med = calculate_median(marks)
        max_score = find_max_score(marks)
        min_score = find_min_score(marks)

        print(f"\nAverage: {avg:.2f}, Median: {med:.2f}, Max: {max_score}, Min: {min_score}")

        grades = assign_grades(marks)
        dist = grade_distribution(grades)
        print("\nGrade Distribution:")
        for grade, count in dist.items():
            print(f"{grade}: {count}")

        passed, failed = pass_fail_lists(marks)
        print(f"\nPassed ({len(passed)}): {', '.join(passed)}")
        print(f"Failed ({len(failed)}): {', '.join(failed)}")

        print_results_table(marks, grades)

if _name_ == "_main_":
    main()