
habits = [
    {"name": "Python", "completed": True},
    {"name": "DSA", "completed": False},
    {"name": "Exercise", "completed": True},
    {"name": "Reading", "completed": False}
]

#Add habits
def add_habit(habits):
    user_input=input('Enter habit name:')
    user_input=user_input.strip()#empty value gives the False 
    if not user_input:#it convert into True
        print('Habit name cannot be empty!')
        return
    found=False
    for i in habits:
        if i['name'].lower()==user_input.lower():
            found=True
            break
    if found:
        print('Habit already exists!!')
    else:
        habits.append({'name':user_input,
                    'category':'Learning',
                    'completed':False})
        print(user_input, 'added successfully!')


#Delete habits
def delete_habit(habits, habit_name):
    for i in habits:
        if i['name'] == habit_name:
            habits.remove(i)
            print(habit_name,'removed successfully')
            return

    print('Habit not found')


#Completed habits
def complete_habit(habits,habit_name):
    for i in habits:
        if i['name']==habit_name:
            i['completed']=True
            print(habit_name,' marked as completed!')
            return
    print('Habit not found')
    
#Count Completed Habits
def count_completed_habits(habits):
    count=0
    in_count=0
    for i in habits:
        if i['completed']==True:
            count+=1
        else:
            in_count+=1
    print('total incompleted habits:',in_count)
    print('total completed habits:',count)


#Display habits
def display_habits(habits):
    print('-------MY HABITS------')
    for i in habits:
        habit_name=i['name']
        if i['completed']:
            status='Completed'
        else:
            status='Pending'
            
        print(habit_name,'-',status)


#Habit Tracker
def show_menu():
    print('===== HABIT TRACKER =====')
    print('1. Add Habit')
    print('2. Delete Habit')
    print('3. Complete Habit')
    print('4. Count Completed Habits')
    print('5. Display Habits')
    print('6. Exit')


def get_choice():
    user=int(input('Enter your choice: '))
    return user

while True:
    show_menu()
    choice = get_choice()
    
    if choice==1:
        add_habit(habits)
    
    elif choice==2:
        habit_name=input('Enter the habit to delete:')
        delete_habit(habits,habit_name)
        
    elif choice==3:
        habit_name=input('Enter habit which completed:')
        complete_habit(habits,habit_name)
    
    elif choice==4:
        count_completed_habits(habits)
        
    elif choice==5:
        display_habits(habits)
        
    elif choice==6:
        print('Thank you for using Habit Tracker!')
        break
    else:
        print('Invalid choice! Please select 1-6.')