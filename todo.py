import os
from sys import argv


#adding a task:
def add_(task,taskList):
    taskList.append(task)
    print("Added task '" + task + "'.")
   
#changing a task
def change_(index, new, taskList):
    index = int(index)
    old = taskList[index]
    taskList[index] = new
    print("Task '" + old + "' changed to '" + new + "'.")

#deleting a task
def delete_(index, taskList):
    index = int(index)
    if len(taskList) >= index + 1: #check if index is valid
        print("Task '" + taskList[index] + "' was deleted.")
        del taskList[index]
    else: print("There is no task with the index '" + str(index) + "'.")

#listing all the tasks
def list_(taskList):
    for (i, task) in enumerate(taskList):
        print(str(i) + " - " + task)

def help_():
    return


def options(option, taskList):
    match option:
        case "a":
            add_(argv[2], taskList)
        case "c":
            change_(argv[2], argv[3], taskList)
        case "d":
            delete_(argv[2], taskList)
        case "l":
            list_(taskList)
        case "h":
            help_()
        case _:
            print("Invalid option, try 'h' to see available options.")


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

    #message in case of error
    except FileNotFoundError:
        print("'taskList.txt' could not be located. A new file with this name will be created.")
    
    #options when running
    options(argv[1], taskList)

    #write data to file
    outfile = open(fileloc, "w")
    for task in taskList:
        task = "".join(task)
        outfile.write(task + "\n")
    outfile.close()

if __name__ == "__main__": main()
