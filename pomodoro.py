from playsound import playsound
import time
import os

num_reps = 30

def do_pomodoro(mins_on, mins_off):
    print(f"Pomodoro ({mins_on, mins_off}) starting now!")
    
    for i in range(0, num_reps):
        for i in range(60*mins_on, 0, -1):
            print(f'Time left: {int(i/60):02d}:{i%60:02d}', end='\r', flush=True)
            time.sleep(1)

        playsound('mp3s/tada.mp3')
        print("\nBreak time!\n")

        for i in range(60*mins_off, 0, -1):
            print(f'Time left: {int(i/60):02d}:{i%60:02d}', end='\r', flush=True)
            time.sleep(1)
        playsound('mp3s/evil.mp3')
        print("\nBack to work.\n")

    print("Pomodoro done. Goodbye!")

def main():
    # Make sure that the tada.mp3 and evil.mp3 files are found in the wavs folder
    files = os.listdir('./mp3s')
    if ('tada.mp3' in files) and ('evil.mp3') in files:
        print(f'File structure: {files} -> files found, starting program\n\n')
    else:
        raise Exception("\nSound files not found... please include a file named 'evil.mp3' and a file named 'tada.mp3' in the mp3s/ directory")

    l = input("Enter minutes on, minutes off separated by space: ").split(" ")
    on, off = int(l[0]), int(l[1])

    do_pomodoro(on, off)

main()
