import click
import os

@click.command()
@click.option('-a', '--add', 'add_', type=str, multiple=True, help="Add a new task.")
@click.option('-c', '--change', 'change_', nargs=2, type=click.Tuple([int,str]), multiple=True, help="Change a task, takes index and edited task.")
@click.option('-d', '--delete', 'delete_', type=int, multiple=True, help="Deleta a task, takes index.")
@click.option('-l', '--list', 'list_', is_flag=True, show_default=True, default=False, help="List all tasks.")

def main(add_, change_, delete_, list_):

    dir = os.path.dirname(__file__)
    fileloc = os.path.join(dir, "taskList.txt")
    print(fileloc)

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
        click.echo("'taskList.txt' could not be located. A new file with this name will be created.")


    if add_:
        task = "".join(add_)
        taskList.append(task)
        click.echo("Added task '" + task + "'.")

    if delete_:
        index = delete_[0]
        if len(taskList) >= index + 1:
            click.echo("Task '" + taskList[index] + "' was deleted.")
            del taskList[index]
    
    if change_:
        index = change_[0][0] #change_ is a tuple with a tuple as element???
        new = change_[0][1]
        old = taskList[index]
        taskList[index] = new
        click.echo("Task '" + old + "' changed to '" + new + "'.")

    if list_ or not(add_ or change_ or delete_ or list_):
        for (i, task) in enumerate(taskList):
            click.echo(str(i) + " - " + task)


    #write data to file
    outfile = open(fileloc, "w")
    for task in taskList:
        task = "".join(task)
        outfile.write(task + "\n")
    outfile.close()
