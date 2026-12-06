# Macronutrients calculator

# Name: Ryan Horn
# Course:CS 1430, Section: 06, Designed Fall 2026

# Purpose: This program calculates how many grams of protein, carbohydrates, and fats a person should consume
# per day based on their gender, weight, and activity level. It uses the Mifflin-St Jeor equation to estimate the Basal Metabolic
# Rate (BMR) and then adjusts it based on activity level to determine daily caloric needs. 
# The program then calculates the recommended intake of macronutrients based on standard dietary guidelines.

# Input: Weight in pounds, gender (male/female), and activity level (sedentary, lightly active, moderately active, very active, extra active).

# Output: The program outputs the recommended daily intake of calories, protein, carbohydrates, and fats in grams.

##########
# CONSTANTS
##########
_ACTIVITY_LEVELS = ["sedentary", "lightly active", "moderately active", "very active", "extra active"]
_ACTIVITY_MULTIPLIERS = [1.2, 1.375, 1.55, 1.725, 1.9]  # Corresponding multipliers for activity levels
_GENDER_OPTIONS = ["male", "female"]
_GOAL_OPTIONS = ["lose weight", "maintain weight", "gain weight"]


print("Welcome to the Macronutrients Calculator!")



def gender_input():
    '''
    Asks the user for their gender and validates the input to match the valid options.
    '''
    while True:
        gender = input("Please enter your gender (male/female): ").strip().lower() #Researched the .strip() and .lower() methods to ensure that the input is case-insensitive and free of leading/trailing whitespace.
        if gender == "male" or gender == "female":
            return gender
        else:
            print("Invalid input. Please enter 'male' or 'female'.")

def weight_input():
    '''
    Asks the user for their weight in pounds, validates the input to ensure it is usable, and converts it to kilograms
    for the BMR calculation.
    '''
    while True:
        try:    #ai generated the try line to handle the case where the user enters a non-numeric value for weight.
            weight = float(input("Please enter your weight in pounds: "))
            if weight <= 0:
                print("Weight must be a positive number. Please try again.")
            else:
                return weight * 0.453592  # Convert pounds to kilograms
        except ValueError: #ai generated inline this code and the 1 line of code below to handle the case where the user enters a non-numeric value for weight.
            print("Invalid input. Please enter a numeric value for weight.")


    
    
def height_input(): 
    '''
        Asks the user for their heigh in inches, validates the input to ensure it is usable, and converts it to centimeters
        for the BMR calculation.
        '''
    while True:        
        try:
            height = float(input("Please enter your height in inches: "))
            if height <= 0:
                print("Height must be a positive number. Please try again.")
            else:
                return height * 2.54 # Convert inches to centimeters
        except ValueError:
            print("Invalid input. Please enter a numeric value for height.")

def activity_level_input():
    '''
    Asks the user for their activity level and validates the input to match the valid options.
    '''
    while True:
        activity_level = input("Please enter your activity level (sedentary, lightly active, moderately active, very active, extra active): ").strip().lower()
        if activity_level in _ACTIVITY_LEVELS:
            return activity_level
        else:
            print("Invalid input. Please enter one of the following options:")
    

def age_input():
    '''
    Asks the user for their age and validates the input to ensure it is a positive integer.
    '''
    while True:
        try:
            age = int(input("Please enter your age in years: "))
            if 10<= age <=100:
                return age
            print("Age must be an integer between 10 and 100. Please try again.")
        except ValueError:
            print("Invalid input. Please enter a numeric value for age.")
        
def goal_input():
    '''
    Asks the user for their weight goal and validates the input to match the valid options.
    '''
    while True:
        goal = input("Please enter your weight goal (lose weight, maintain weight, gain weight): ").strip().lower()
        if goal in _GOAL_OPTIONS:
            return goal
        else:
            print("Invalid input. Please enter one of the following options: lose weight, maintain weight, gain weight.")

def get_user_input():
    '''
    Collects and validates user input for gender, weight, height, and activity level.
    '''
    gender = gender_input()
    weight = weight_input()
    height = height_input()
    activity_level = activity_level_input()
    age = age_input()
    goal = goal_input()
    return age, gender, height, weight, activity_level, goal

def calculate_calories(gender, weight, height, age, activity_level, goal):
    '''
    Calculates the Basal Metabolic Rate (BMR) using the Mifflin-St Jeor equation based on gender, weight, height, and age.
    '''
    bmr = 0
    if gender == "male":
        bmr = (10 * weight) + (6.25 * height) - (5 * age) + 5
    elif gender == "female":
        bmr = (10 * weight) + (6.25 * height) - (5 * age) - 161
    for i in range(len(_ACTIVITY_LEVELS)):
        if _ACTIVITY_LEVELS[i] == activity_level:
            bmr *= _ACTIVITY_MULTIPLIERS[i]
            break
        
    if goal == "lose weight":
        bmr -= 500 # Subtract 500 calories for weight loss
    elif goal == "gain weight":
        bmr += 500 # Add 500 calories for weight gain
    elif goal == "maintain weight":
        pass # No change for weight maintenance
    return bmr

def calculate_macronutrients(calories,goal):
    '''
    Calculates the reccommended daily intake of protein, carbohydrates, adn fats in grams based on the total daily caloric needs.
    '''
    if goal == 'lose weight':
        protein_grams = (.35 * calories) / 4
        carbs_grams = (.40 * calories) / 4
        fats_grams = (.25 * calories) / 9
    elif goal == 'maintain weight':
        protein_grams = (.30 * calories) / 4
        carbs_grams = (.50 * calories) / 4
        fats_grams = (.20 * calories) / 9
    elif goal == 'gain weight':
        protein_grams = (.25 * calories) / 4
        carbs_grams = (.55 * calories) / 4
        fats_grams = (.20 * calories) / 9
    return protein_grams, carbs_grams, fats_grams
def main():
    '''
    Main function to run the macronutrients calculator program.
    '''
    age, gender, height, weight, activity_level, goal = get_user_input() #ai generated this line to story the variables returned for use in the calculations.
    calories = calculate_calories(gender, weight, height, age, activity_level, goal)
    print(f"Based on your inputs, your daily caloric needs are approximately: {calories:.2f} calories.")
    print(f"Your recommended daily intake of macronutrients is as follows:")
    protein_grams, carbs_grams, fats_grams = calculate_macronutrients(calories, goal)
    print(f"Protein: {protein_grams:.2f} grams")
    print(f"Carbohydrates: {carbs_grams:.2f} grams")
    print(f"Fats: {fats_grams:.2f} grams")

if __name__ == "__main__":
    main()