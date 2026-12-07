import os
from sys import argv


#adding a task
def add_(task,taskList):
    taskList.append(task)
    print(f"Added task '{task}'")
   
#changing a task
def change_(index, new, taskList):
    try:
        index = int(index)
        old = taskList[index]
        taskList[index] = new
        print(f"Task '{old}' changed to '{new}'")
    except (IndexError, ValueError): print(f"Error: Invalid index '{index}'")

#deleting a task
def delete_(index, taskList):
    try:
        if index == "l":
           task = taskList.pop()
           print(f"Task '{task}' was deleted")
        elif len(taskList) >= int(index) + 1: #check if index is within bounds
            task = taskList.pop(int(index))
            print(f"Task '{task}' was deleted")
        else: print(f"Error: There is no task with the index '{index}'")
    except ValueError: print(f"Error: Invalid index '{index}'")

#listing all the tasks
def list_(taskList):
    for (i, task) in enumerate(taskList):
        print(str(i) + " - " + task)

def help_():
    print("Available options:")
    print(" a [description] - Add a new task")
    print(" c [index] [description] - Change task at index")
    print(" d [index] - Delete task at index")
    print(" d l - Delete last task")
    print(" l - List all tasks")
    print(" h - Show this help")


def options(option, taskList):
    match option:
        case "a": #takes task description as second argument
            if len(argv) >= 3: add_(argv[2], taskList)
            else: print(f"Error: Missing task description")
        case "c": #takes task index and task description as second and third argument
            if len(argv) >= 4: change_(argv[2], argv[3], taskList)
            else: print(f"Error: Missing index or new task description")
        case "d": #takes task index as second argument
            if len(argv) >= 3: delete_(argv[2], taskList)
            else: print(f"Error: Missing index")
        case "l":
            list_(taskList)
        case "h":
            help_()
        case _:
            print("Error: Invalid option, try 'h' to see available options")


def main():
    #define taskList.txt file location
    dir = os.path.dirname(__file__)
    fileloc = os.path.join(dir, "taskList.txt")

    #read data from file
    taskList = []
    try:
        infile = open(fileloc, "r")
        line = infile.readline()
        while line:
            taskList.append( line.rstrip("\n") )
            line = infile.readline()
        infile.close()

    #message in case taskList.txt doesn't exist
    except FileNotFoundError:
        print(f"Error: 'taskList.txt' could not be located. A new file with this name will be created at '{fileloc}'")
    
    #options when running
    if len(argv) > 1:
        options(argv[1], taskList)
    else: list_(taskList) #default to listing tasks

    #write data to file
    outfile = open(fileloc, "w")
    for task in taskList:
        task = "".join(task)
        outfile.write(task + "\n")
    outfile.close()

if __name__ == "__main__": main()
