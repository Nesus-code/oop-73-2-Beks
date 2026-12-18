nums = [2, 7, 11, 15]
target = 9
for i in range(len(nums)):
    for j in range(i + 1, len(nums)):
        if nums[i] + nums[j] == target:
         print([i, j])

#библиотеки
from rich import print
print("[bold green]Привет![/bold green]")

import matplotlib.pyplot as plt #график
plt.plot([1, 2, 3], [2, 5, 3])
plt.show()