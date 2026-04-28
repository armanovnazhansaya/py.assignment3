import os
import csv
import json



class FileManager:
    def __init__(self, filename):
        self.filename = filename

    def check_file(self):
        print("Checking file...")
        if os.path.exists(self.filename):
            print(f"File found: {self.filename}")
            return True
        else:
            print("Error: students.csv not found.")
            return False

    def create_output_folder(self, folder='output'):
        print("Checking output folder...")
        if not os.path.exists(folder):
            os.makedirs(folder)
            print("Output folder created:", folder)
        else:
            print("Output folder already exists:", folder)



class DataLoader:
    def __init__(self, filename):
        self.filename = filename
        self.students = []

    def load(self):
        print("Loading data...")
        try:
            with open(self.filename, encoding='utf-8') as f:
                reader = csv.DictReader(f)
                for row in reader:
                    self.students.append(row)

            print(f"Data loaded successfully: {len(self.students)} students")

        except FileNotFoundError:
            print(f"Error: File '{self.filename}' not found.")
        except Exception as e:
            print("Error loading file:", e)

        return self.students

    def preview(self, n=5):
        print("First 5 rows:")
        print("------------------------------")

        for row in self.students[:n]:
            print(f"{row['student_id']} | {row['age']} | {row['gender']} | {row['country']} | GPA: {row['GPA']}")

        print("------------------------------")



class DataAnalyser:
    def __init__(self, students):
        self.students = students
        self.result = {}

    def analyse(self):
        country_counts = {}

        for s in self.students:
            country = s['country']

            if country in country_counts:
                country_counts[country] += 1
            else:
                country_counts[country] = 1

        top_3 = sorted(country_counts.items(), key=lambda x: x[1], reverse=True)[:3]

       
        high_gpa = list(filter(lambda s: float(s['GPA']) > 3.5, self.students))
        good_attendance = list(filter(lambda s: float(s['class_attendance_percent']) > 90, self.students))

      
        gpa_values = list(map(lambda s: float(s['GPA']), self.students))

        print("\n------------------------------")
        print("Country Analysis")
        print("------------------------------")
        print("Total countries:", len(country_counts))

        print("Top 3 Countries:")
        for i, (country, count) in enumerate(top_3, start=1):
            print(f"{i}. {country} : {count}")

        print("------------------------------")
        print("Lambda / Map / Filter")
        print("------------------------------")
        print("Students with GPA > 3.5:", len(high_gpa))
        print("GPA values (first 5):", gpa_values[:5])
        print("Students attendance > 90%:", len(good_attendance))
        print("------------------------------")

        self.result = {
            "analysis": "Country Analysis",
            "total_students": len(self.students),
            "total_countries": len(country_counts),
            "top_3_countries": [
                {"country": c, "count": cnt} for c, cnt in top_3
            ],
            "all_countries": country_counts
        }

        return self.result

    def print_results(self):
        print("\n==============================")
        print("ANALYSIS RESULT")
        print("==============================")
        print("Total students:", self.result["total_students"])
        print("Total countries:", self.result["total_countries"])

        print("Top 3 Countries:")
        for i, c in enumerate(self.result["top_3_countries"], start=1):
            print(f"{i}. {c['country']} : {c['count']}")
        print("==============================")



class ResultSaver:
    def __init__(self, result, output_path):
        self.result = result
        self.output_path = output_path

    def save_json(self):
        try:
            with open(self.output_path, "w") as f:
                json.dump(self.result, f, indent=4)

            print(f"Result saved to {self.output_path}")

        except Exception as e:
            print("Error saving file:", e)


def main():
    filename = "data/students.csv"

    fm = FileManager(filename)
    if not fm.check_file():
        print("Stopping program.")
        return

    fm.create_output_folder()

    dl = DataLoader(filename)
    dl.load()
    dl.preview()

    analyser = DataAnalyser(dl.students)
    analyser.analyse()
    analyser.print_results()

    saver = ResultSaver(analyser.result, "output/result.json")
    saver.save_json()


if __name__ == "__main__":
    main()