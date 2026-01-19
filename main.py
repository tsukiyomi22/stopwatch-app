import time
from typing import Optional

class Stopwatch:
    """
    A simple terminal-based stopwatch application.
    
    Attributes:
        start_time (float): The initial start time of the stopwatch.
        end_time (float): The final end time of the stopwatch.
        elapsed_time (float): The total elapsed time of the stopwatch.
    """

    def __init__(self) -> None:
        """
        Initializes a new Stopwatch instance.
        """
        self.start_time: Optional[float] = None
        self.end_time: Optional[float] = None
        self.elapsed_time: float = 0.0

    def start(self) -> None:
        """
        Starts the stopwatch.
        
        Raises:
            ValueError: If the stopwatch is already running.
        """
        if self.start_time is not None:
            raise ValueError("Stopwatch is already running.")
        self.start_time = time.time()

    def stop(self) -> None:
        """
        Stops the stopwatch and calculates the elapsed time.
        
        Raises:
            ValueError: If the stopwatch is not running.
        """
        if self.start_time is None:
            raise ValueError("Stopwatch is not running.")
        self.end_time = time.time()
        self.elapsed_time += (self.end_time - self.start_time)

    def reset(self) -> None:
        """
        Resets the stopwatch to its initial state.
        """
        self.start_time = None
        self.end_time = None
        self.elapsed_time = 0.0

    def elapsed(self) -> float:
        """
        Returns the total elapsed time of the stopwatch.
        
        Returns:
            float: The total elapsed time in seconds.
        """
        if self.start_time is not None and self.end_time is None:
            return (time.time() - self.start_time)
        return self.elapsed_time

def main() -> None:
    """
    Demonstrates how to use the Stopwatch class.
    """
    stopwatch = Stopwatch()
    
    print("Stopwatch Application")
    print("---------------------")
    
    while True:
        print("\n1. Start")
        print("2. Stop")
        print("3. Reset")
        print("4. Elapsed Time")
        print("5. Quit")
        
        choice = input("Choose an option: ")
        
        if choice == "1":
            stopwatch.start()
            print("Stopwatch started.")
        elif choice == "2":
            try:
                stopwatch.stop()
                print("Stopwatch stopped.")
            except ValueError as e:
                print(e)
        elif choice == "3":
            stopwatch.reset()
            print("Stopwatch reset.")
        elif choice == "4":
            if stopwatch.elapsed_time > 0.0:
                print(f"Elapsed Time: {stopwatch.elapsed():.2f} seconds")
            else:
                print("Stopwatch is not running.")
        elif choice == "5":
            break
        else:
            print("Invalid option.")

if __name__ == "__main__":
    main()