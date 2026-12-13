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

- Adding a delete button, which deletes only the completed tasks and leaves the unfinished tasks.
- Adding a verification when the reset button is clicked to ensure that the user actually wants to reset the tasks.
- Adding colours and changing the font of the text.
- If assignments have the same due date, they could be ordered by importance level (high -> low).

## Wins

I am particularly proud of successfully adding the calendar feature so that the user may visually choose its desired due date. I am also content that I made use of the checkbox and that I connected it with the change of font which crossed out the task when it was marked as completed. I enjoyed learning more about Tkinter and how to use it. While developing my application, I was surprised by how easy it was to implement the different Tkinter features. I was pleasantly surprise by the ease of placing each button at my desired spot. I thought that this project was going to be very difficult and time consuming, yet it was not as intense as I thought it was going to be. This project has helped me to grow as a programmer as I am now more comfortable with using different functions, as well as using functions within functions. If I were to do this again, I believe that I would be able to complete it faster and with more ease.

## Acknowledgements

1. https://www.geeksforgeeks.org/python/python-grid-method-in-tkinter/

2. https://www.geeksforgeeks.org/python/progressbar-widget-in-tkinter-python/

3. https://www.geeksforgeeks.org/python/tkinter-cheat-sheet/

4. https://www.geeksforgeeks.org/python/combobox-widget-in-tkinter-python/

5. https://www.geeksforgeeks.org/python/python-tkinter-checkbutton-widget/

6. https://www.youtube.com/watch?v=fEBzetetV94

7. https://www.youtube.com/watch?v=8VoTtF-CxrM

8. https://www.youtube.com/watch?v=OKfra37r4D0

9. https://www.youtube.com/watch?v=0raITLFkZOU
