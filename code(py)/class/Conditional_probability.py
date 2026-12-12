



print("Check any probability of any event occuring. First enter your choices:")
print("Is the student a freshman? \n1. Yes \n2. No")
a = int(input("Enter your choice (1 or 2): "))
print("Is the student eating in a dining hall? \n1. Yes \n2. No")
b = int(input("Enter your choice (1 or 2): "))

def a_and_b(a,b):
    if a == 1:
        prob_student = 0.3
        if b == 1:
            prob_dining = 0.75
        else: 
            prob_dining = 0.25
        print("The probability of a given b: ", prob_dining)

    if a == 2:
            prob_student = 0.7
            if b == 1:
                prob_dining = 0.6
            else:
                prob_dining = 0.4
            print("The probability of a given b: ", prob_dining)

    prob_a_and_b = prob_student * prob_dining
    print("Probability of both events occurring:", round(prob_a_and_b, 2))

a_and_b(a,b)