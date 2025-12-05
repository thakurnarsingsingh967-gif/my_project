def generate_fibonacci(limit):
   """Generate Fibonacci sequence up to a limit."""
   sequence = [0, 1]
   while sequence[-1] + sequence[-2] <= limit:
       sequence.append(sequence[-1] + sequence[-2])
   return sequence