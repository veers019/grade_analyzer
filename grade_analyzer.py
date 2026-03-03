def process_scores(students):
    averages = {}
    for name, scores in students.items():
        avg = round(sum(scores) / len(scores), 2)
        averages[name] = avg
    return averages

def classify_grades(averages):
    GRADE_A = 90
    GRADE_B = 75
    GRADE_C = 60

    classified = {}
    
    for name, avg in averages.items():
        if avg >= GRADE_A:
            grade = "A"
        elif avg >= GRADE_B:
            grade = "B"
        elif avg >= GRADE_C:
            grade = "C"
        else:
            grade = "F"
        
        classified[name] = (avg, grade)
    
    return classified

def generate_report(classified, passing_avg=70):
    print("===== Student Grade Report =====")
    
    total_students = len(classified)
    passed_count = 0
    
    for name, (avg, grade) in classified.items():
        status = "PASS" if avg >= passing_avg else "FAIL"
        
        if status == "PASS":
            passed_count += 1
        
        print(f"{name:<10} | Avg: {avg:<6} | Grade: {grade} | Status: {status}")
    
    failed_count = total_students - passed_count
    
    print("================================")
    print(f"Total Students : {total_students}")
    print(f"Passed         : {passed_count}")
    print(f"Failed         : {failed_count}")
    
    return passed_count

if __name__ == "__main__":
    
    students_data = {
        "Alice": [85, 90, 84, 86],
        "Bob": [60, 65, 63, 62],
        "Clara": [95, 98, 94, 98]
    }

    averages = process_scores(students_data)
    classified = classify_grades(averages)
    generate_report(classified)