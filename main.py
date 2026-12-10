#project to read a csv of marks and print name : avgmarks (lettergrade)
#storage.py loads the marks into a dictionary (input), grades.py contains the functions (processing)
#main.py uses them to produce the required output
#we are making it a function that only runs if main.py is run directly rather than used somewhere
#else, __name__ is a default variable that takes the name of the file being run
#read students.csv, then grades.py, then storage.py, then main.py
#extra files like pycache and venv, automatically created, were put in .gitignore
#README.md can be made in vscode and pushed to github or made in github and pulled to vscode 

from grades import average, letter
from storage import load_data_students

def main():
    data = load_data_students()
    for ele in data.items():
        avg = average(ele[1])
        grade = letter(avg)
        avg = round(avg, 1)
        #print(ele[0], " : ",avg, " (", grade, ")")
        print(f"{ele[0]}: {avg} ({grade})")
if __name__ == '__main__':
    main()



