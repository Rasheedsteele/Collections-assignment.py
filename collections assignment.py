def letter_grade(avg):
    if avg >= 90:
        return "A"
    elif avg >= 80:
        return "B"
    elif avg >= 70:
        return "C"
    elif avg >= 60:
        return "D"
    else:
        return "F"

def fmt_avg(n):
    s = f"{n:.1f}"
    return s[:-2] if s.endswith(".0") else s

def main():
    name = input("Enter student name: ").strip()
    g1 = float(input("Enter grade 1: "))
    g2 = float(input("Enter grade 2: "))
    g3 = float(input("Enter grade 3: "))
    g4 = float(input("Enter grade 4: "))
    g5 = float(input("Enter grade 5: "))

    grades = [g1, g2, g3, g4, g5]
    avg = sum(grades) / len(grades)
    lg = letter_grade(avg)

    print(name)
    print()
    print(f"Average: {fmt_avg(avg)}")
    print()
    print(f"Letter Grade: {lg}")

if __name__ == "__main__":
    main()