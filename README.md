# todo
Minimalist to-do list CLI for personal use written in python.

This is just a quick personal project, never intended to be used by anyone else.
In case you want to try it though, here are some instructions:

## Usage
1. cd into the cloned repo
2. Run the script
```sh
python3 todo.py
```
It should output an error message and create a new `taskList.txt` file.

You can run the script as is to list your current tasks.
The script also takes additional arguments to know what to do. Here are some examples:

Adding a new task
```sh
python3 todo.py a "do the dishes"
```
Changing description of task 3
```sh
python3 todo.py c 3 "stop doing the dishes"
```
Deleting task 3
```sh
python3 todo.py d 3
```
Listing current tasks
```sh
python3 todo.py l
```
Displaying help message
```sh
python3 todo.py h
```

I highly recommend giving the script an alias in your `.bashrc` so you don't have to write out the entire path each time you want to run it.
