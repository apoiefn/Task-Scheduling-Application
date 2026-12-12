# Task-Scheduling-Application
CISC 121 - Final Project - Task Scheduling Simulator

**Queen's University**

## 🎬 Demo Video

https://github.com/user-attachments/assets/f9c90e2a-dd7a-423d-995d-73b64ed8a62e

## Project Description

The Task Scheduling Simulator is a Python application that allows users to add the tasks that they need to complete, with a description, an importance level and a due date. The simulator then orders these tasks by urgency determined by the due date. Once a task is done, the user can mark it, which changes the progress bar to reflect the percentage of the tasks that are completed. This application is intended for students and workers of any kind, to help them stay organized and to visualize the tasks they need to do.

## Screenshots

*Figure 1: Main application interface.*
<img width="350" height="487" alt="image" src="https://github.com/user-attachments/assets/ff31f149-ec89-4f5a-81ba-d8b65dcab56e" />

*Figure 2: Adding a task.*
<img width="350" height="487" alt="Capture d’écran 2026-12-12 173649" src="https://github.com/user-attachments/assets/2b60ae40-ea9f-476e-b7cc-4b76904b2db9" />

*Figure 3: Example of tasks list with completion level.*
<img width="350" height="480" alt="Capture d’écran 2026-12-12 173949" src="https://github.com/user-attachments/assets/8752e84f-bc23-4da3-81e2-9139264d3637" />

## Features

- Add a new task
- Add a title for the task
- Add a description for the task
- Add a due date for the task
- Add an importance level for the task
- Mark the task as done
- View the progression of the completed tasks with the progress bar
- Reset the list of tasks, delete all the tasks

## Technologies Used

- Python
- Tkinter
- Tkcalendar

## Installation and Running the Application

### Prerequisites

- Python 3
- Tkinter
- Tkcalendar

### Step 1: Clone the repository

`git clone https://github.com/apoiefn/Task-Scheduling-Application.git`

### Step 2: Install dependencies

`pip install tkcalendar`

### Step 3: Run the application

`python Todolist.py`

## Lessons Learned

In the process of developing this application, I learned how to use Tkinter and Python to build a graphical user interface. I discovered how to have multiple popup windows and to set their dimensions. I also learned the different ways to position items and buttons in the application. Additionally, I realized that I needed to place each function in a specific spot for the code to work properly. I also had to make sure that each task was displayed properly, and that all the entries were filled.

During testing, I discovered that adding a task without a title was still permitted, so I added an if clause to force the user to fill out all the entries, such as the title, the description, the importance level and the due date. I also discovered that the tasks were not being ordered, so I added a sort command to sort them by due date. In addition, I realized that if the user was able to make the application full screen or to change the dimensions of the application, it would displace the buttons, the progress bar and the tasks. I resolved this issue by making it impossible for the user to change the dimensions of the application.

I tested my application by adding multiple different tasks, all with differing due dates, importance levels, titles, and descriptions. Some of them had missing elements and some had the same due dates as others. I then observed all the mistakes that happened and resolved them to stop them from happening again. My code permitted items to have missing elements such as no title, and I fixed that my redirecting the user to the entry box that they left empty when they tried to save the task.

My biggest challenge while building my application was the fact that I had no previous experience with Tkinter. Because of that I had to spend a lot of time watching videos and reading articles on how to build an application using Tkinter and the different commands that Tkinter offered. If I were to do this project again, I would start earlier so that I could do some more research on the commands, which would give me more inspiration on the different functions that I could add to my application. Additionally, I would take more time to properly think of all the different attributes that I wanted my application to have before starting to write the code. I would probably also draw out a sketch of where I would want all the different buttons and titles to be placed, so that I could more easily position them while I'm writing the code.

### Test Cases

| Test Case | Expected Result | Initial Result | Final Status |
|---|---|---|---|
| Add a task | Task appears | Successful | Pass |
| Add task without a title | Task doesn't appear | Fail, task appeared | Fixed |
| Add multiple tasks with different due dates | Sorted by due date | Not sorted | Fixed |
| Reset tasks | All tasks are deleted | Successful | Pass |

## Opportunities

In the future, I would like to extend this application by:

- 
- Supporting additional image formats.
- Improving the user interface.
- Adding an undo and redo feature.

*Instructions: Discuss possible future improvements, additional features, and opportunities to extend your application. These do not need to be implemented for your current submission.*

## Wins

I am particularly proud of successfully connecting the brightness slider to the image preview. I enjoyed experimenting with image processing and was surprised by how a few Python functions could create an interactive application.

Finding and fixing unexpected bugs also helped me become more confident in my programming and problem-solving abilities.

*Instructions: Celebrate your achievements and reflect on your personal experience.*

- What are you most proud of achieving?
- What did you particularly enjoy?
- What surprised you during development?
- Did you accomplish something you initially thought would be difficult?
- How has this project helped you grow as a programmer?

## About the Developer (Optional)

**Your Name**

CISC-121 | Queen's University


*Instructions: Replace the placeholders with your own information if you wish. Your photograph and personal profile links are entirely optional.*

## Acknowledgements (If Applicable)

*Provide appropriate credit to external resources, tutorials, libraries, assets, and tools used during the development of your application.*
