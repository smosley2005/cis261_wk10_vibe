class StudentRecord:
    def __init__(self, name, scores):
        self.name = name
        self.scores = scores

    def average_score(self):
        return sum(self.scores) / len(self.scores) if self.scores else 0

    def letter_grade(self):
        avg = self.average_score()
        if avg >= 90:
            return 'A'
        elif avg >= 80:
            return 'B'
        elif avg >= 70:
            return 'C'
        elif avg >= 60:
            return 'D'
        else:
            return 'F'


class StudentRecordsManager:
    def __init__(self, filename='student_grades.txt'):
        self.filename = filename
        self.records = []

    def add_record(self, name, scores):
        record = StudentRecord(name, scores)
        self.records.append(record)

    def save_records(self):
        with open(self.filename, 'w') as file:
            for record in self.records:
                file.write(f"{record.name},{','.join(map(str, record.scores))}\n")

    def load_records(self):
        try:
            with open(self.filename, 'r') as file:
                for line in file:
                    parts = line.strip().split(',')
                    name = parts[0]
                    scores = list(map(float, parts[1:]))
                    self.add_record(name, scores)
        except FileNotFoundError:
            pass

    def search_by_name(self, name):
        return [record for record in self.records if record.name.lower() == name.lower()]