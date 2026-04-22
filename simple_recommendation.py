#defining functions 
def python_recommend(level):

    if level == "beginner":
        print("\nRecommended Videos:")
        print("1. Python Basics Tutorial")
        print("2. Functions Explained")
        print("3. Beginner Python Projects")

    elif level == "advanced":
        print("\nRecommended Videos:")
        print("1. Object Oriented Programming")
        print("2. Decorators in Python")
        print("3. Advanced Python Projects")

    else:
        print("Invalid level entered.")

def ml_recommend(level):

    if level == "beginner":
        print("\nRecommended Videos:")
        print("1. Intro to Machine Learning")
        print("2. Supervised vs Unsupervised Learning")
        print("3. Classification Basics")

    elif level == "advanced":
        print("\nRecommended Videos:")
        print("1. Neural Networks Explained")
        print("2. Decision Trees and Random Forest")
        print("3. Deep Learning Projects")

    else:
        print("Invalid level entered.")

def web_recommend(level):

    if level == "beginner":
        print("\nRecommended Videos:")
        print("1. HTML and CSS Basics")
        print("2. JavaScript for Beginners")
        print("3. Build Your First Website")

    elif level == "advanced":
        print("\nRecommended Videos:")
        print("1. React Crash Course")
        print("2. Backend with Node.js")
        print("3. Full Stack Web Projects")
    
    else:
        print("Invalid level entered.")

choice = "yes"

while choice == "yes":
#calling of functions accordingly
    interest = input("Enter your interest (Python/ML/Web Dev): ").lower()

    if interest == "python":
        level = input("Beginner or Advanced? ").lower()
        python_recommend(level)

    elif interest == "ml":
        level = input("Beginner or Advanced? ").lower()
        ml_recommend(level)

    elif interest == "web dev":
        level = input("Beginner or Advanced? ").lower()
        web_recommend(level)

    else:
        print("Out of scope.")

    choice = input("\nDo you want to continue? (yes/no): ").lower()

print("Thank you for using the recommender!")


