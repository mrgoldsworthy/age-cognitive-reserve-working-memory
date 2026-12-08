import subprocess
import random

tasks = [
    [r"C:\Program Files\PsychoPy2023\python.exe", r"/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment_1/set_size_2_block_1/Experiment_1_setSize2_Block1.py"],
    [r"C:\Program Files\PsychoPy2023\python.exe", r"/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment_1/set_size_2_block_2/Experiment_1_SetSize2_Block2.py"],
    [r"C:\Program Files\PsychoPy2023\python.exe", r"/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment_1/set_size_3_block_1/Experiment_1_SetSize3_Block1.py"],
    [r"C:\Program Files\PsychoPy2023\python.exe", r"/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment_1/set_size_3_block_2/Experiment_1_SetSize3_Block2.py"],
    [r"C:\Program Files\PsychoPy2023\python.exe", r"/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment_1/set_size_4_block_1/Experiment_1_SetSize4_Block1.py"],
    [r"C:\Program Files\PsychoPy2023\python.exe", r"/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment_1/set_size_4_block_2/Experiment_1_SetSize4_Block2.py"],
    [r"C:\Program Files\PsychoPy2023\python.exe", r"/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment_1/set_size_5_block_1/Experiment_1_SetSize5_Block1.py"],
    [r"C:\Program Files\PsychoPy2023\python.exe", r"/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment_1/set_size_5_block_2/Experiment_1_SetSize5_Block2.py"],
    [r"C:\Program Files\PsychoPy2023\python.exe", r"/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment_1/set_size_6_block_1/Experiment_1_SetSize6_Block1.py"],
    [r"C:\Program Files\PsychoPy2023\python.exe", r"/Volumes/NeuroPAD/projects/2026-age-cognitive-reserve-working-memory/task_files/experiment_1/set_size_6_block_2/Experiment_1_SetSize6_Block2.py"]
]

# Shuffle the list of tasks
random.shuffle(tasks)

# Run the tasks in random order
for task in tasks:
    subprocess.run(task)
    