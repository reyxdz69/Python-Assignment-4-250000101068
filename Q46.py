# Assignment 4, Question 46
# Import a module using an alias

import statistics as stats

queue_times = [4, 6, 7, 12, 18]
print(f"Average pickup wait: {stats.mean(queue_times):.1f} min")
print(f"Median pickup wait: {stats.median(queue_times)} min")
