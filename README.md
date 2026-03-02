# pomodoro_timer

This is a simple Python script that can be used as a Pomodoro timer.

It takes two inputs from the user--namely, the amount of time that the user wishes to spend
on a task, and the amount of time that the user wishes to spend on a break.

As this script uses an old-fashioned carriage return character to emulate in-place printing,
it's best to run it in a true TTY-terminal (i.e. whatever Terminal app you have on your
system). If you run this script in a Python development environment (such as IDLE), the in-place
printing will not work properly (as the terminals in these apps are not true TTY terminals).

To run this script in a terminal, navigate to the project directory and type a variant of the 
following command at the prompt:

``` python pomodoro.py ```

I will detail installation instructions in a future version of this README. For now, if you do
not have Python installed on your system, you should follow an online tutorial appropriate to your
operating system to do so.

### Notes

The Pomodoro timer is programmed by default to cycle through the task/break procedure 30 times. If
you wish to increase or decrease this amount, change the `num_reps` variable.

You can also change the files you want to use for the reminders. To do so, choose your MP3 files and
copy them into the `wavs` directory. ***Note that you must name the break file to `tada.mp3` and the 
back-to-work file as `evil.mp3`***. Yes, these are arbitrary filenames and you can change them if you
wish by modifying the source code.

Module dependencies: `time`, `playsound`, `os`
