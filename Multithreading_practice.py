
import threading

def print_numbers():
    for i in range(1, 6):
        print("Number:", i)

def print_letters():
    for letter in "ABCDE":
        print("Letter:", letter)

# Creating threads
t1 = threading.Thread(target=print_numbers)
t2 = threading.Thread(target=print_letters)

# Starting threads
t1.start()
t2.start()

# Waiting for threads to finish
t1.join()
t2.join()

print("Both threads completed")
