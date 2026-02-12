import time
import os

#The method to clear the screen and timer
def clear_screan():
    os.system('cls' if os.name == 'nt' else 'clear')


def countdown_timer(minutes, seconds):
    try:
        total_seconds = minutes * 60 + seconds

        if total_seconds <= 0:
            print("Time must be more than zero!!")
            return
        
        print(f"\nCountdown {minutes}:{seconds:02d}")
        time.sleep(2)

        while total_seconds > 0:
            clear_screan()
            mins, secs =divmod(total_seconds, 60)

            
            print("=" * 30)
            print(f"  TIME REMAINING")
            print(F"   {mins:02d}:{secs:02d}")
            print("=" * 30)

            time.sleep(1)
            total_seconds -= 1
        
        clear_screan()
        # Insert here your logic code after time is up

        print("\n" *5)
        print("=" * 30)
        print(f" TIME IS UP!!!")

    except ValueError:
        print("Enter valid numbers")
if __name__ == "__main__":
    countdown_timer(1,20)
