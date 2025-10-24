class Survey():
    def __init__(self,questions):
        self.questions=questions
        self.responses={}

    def conduct_survey(self):
        print("Starting the survey...")
        for question in self.questions:
            response=input(question+"")
            self.responses[question]=response
        print("survey completed.")

    def display_results(self):
        print("\nSurvey Results")
        for i in self.responses.keys():
            print(f"{i}:{self.responses[i]}")
def main():
    questions=[
        "What is your name?",
        "How old are you?",
        "Which is your favourite programming language?"]
    
    survey=Survey(questions)

    while True:
        print("\n Survey Menu")
        print("1.Conduct Survey")
        print("2.Display Survey")
        print("3.Exit")

        choice=int(input("Enter your choice:"))

        if choice==1:
            survey.conduct_survey()
        elif choice==2:
            survey.display_results()
        elif choice==3:
            print("Exiting the survey")
            break
        else:
            print("Invalid choice")

if __name__=="__main__":
    main()