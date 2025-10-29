# todo
Minimalist to-do list CLI for personal use written in python using click.

This is just a quick personal project, never intended to be used by anyone else.
In case you want to try it though, here are some instructions:

(This is what I did on my own computer, haven't tested it on another machine yet, so no guarantees it will work...)

Use `pip install --editable .` in the cloned repo to install the CLI.

`todo --help` will list all possible options.

`todo` and `todo -l` both list your current tasks.

`todo -a "task"` to add a task. (ex.: `todo -a "do the dishes"`)

`todo -d <task index>` to delete a task. (ex.: `todo -d 2`)

`todo -c <task index> "task"` to change a task. (ex.: `todo -c 2 "stop doing the dishes"`)
